#!/usr/bin/env python3
"""Apply GPLNC-1.0 to very large repositories through the GitHub API.

A repository of several gigabytes cannot be cloned in reasonable time, so this
path builds a commit from the existing tree: read the base commit, add or
replace the license files, and POST a new tree plus commit. No blobs are
downloaded except the license files themselves.

Usage:
  apply_large.py cycleuser/Daily cycleuser/Working
"""

from __future__ import annotations

import base64
import json
import pathlib
import subprocess
import sys
import time

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from apply_gplnc import (  # noqa: E402
    GPLNC_MARKER,
    RIDER_EN,
    RIDER_ZH,
    build_bundle,
    update_badges_text,
)

GPLNC_REPO = pathlib.Path(__file__).resolve().parent


def api(method: str, path: str, body: dict | None = None, retries: int = 8) -> dict:
    cmd = ["gh", "api", path, "-X", method]
    if body is not None:
        cmd += ["--input", "-"]
    payload = json.dumps(body) if body is not None else None
    last = ""
    for i in range(max(1, retries)):
        p = subprocess.run(cmd, capture_output=True, text=True, input=payload)
        if p.returncode == 0:
            return json.loads(p.stdout) if p.stdout.strip() else {}
        last = p.stderr.strip()[:200]
        low = last.lower()
        transient = any(k in low for k in (
            "eof", "tls", "curl", "timed out", "could not resolve",
            "connection reset", "unexpected", "502", "503", "504",
        ))
        if not transient or i == retries - 1:
            break
        time.sleep(4 * (i + 1))
    raise RuntimeError(f"{method} {path}: {last}")


def get_file_b64(repo: str, path: str, ref: str) -> tuple[str, str] | None:
    """Return (sha, content_b64) or None when the file is absent."""
    p = subprocess.run(
        ["gh", "api", f"repos/{repo}/contents/{path}?ref={ref}", "--jq", '"\\(.sha) \\(.content)"'],
        capture_output=True, text=True,
    )
    if p.returncode != 0:
        return None
    out = p.stdout.strip()
    if not out or out.startswith("null"):
        return None
    sha, _, content = out.partition(" ")
    return sha, "".join(content.split())


def apply_to_repo(name: str, gpl_en: str, gpl_zh: str) -> str:
    info = api("GET", f"repos/{name}")
    branch = info["default_branch"]
    ref = api("GET", f"repos/{name}/git/ref/heads/{branch}")
    base_sha = ref["object"]["sha"]
    holder = "CodeOfMe" if name.split("/")[0] == "CodeOfMe" else name.split("/")[0]

    lic_existing = get_file_b64(name, "LICENSE", branch)
    has_gplnc = False
    if lic_existing:
        raw = base64.b64decode(lic_existing[1]).decode("utf-8", "ignore")
        has_gplnc = GPLNC_MARKER in raw

    lic, lic_zh, (docs_en, docs_zh) = build_bundle(holder, gpl_en, gpl_zh)

    actions: list[tuple[str, str, str]] = []  # (path, content, mode)
    if has_gplnc:
        # refresh badges only
        readme = get_file_b64(name, "README.md", branch)
        if readme:
            raw = base64.b64decode(readme[1]).decode("utf-8", "ignore")
            new = update_badges_text(raw)
            if new != raw:
                actions.append(("README.md", new, "100644"))
    else:
        actions.append(("LICENSE", lic, "100644"))
        actions.append(("LICENSE.zh-CN", lic_zh, "100644"))
        actions.append(("docs/GPL-3.0.en.txt", docs_en, "100644"))
        actions.append(("docs/GPL-3.0.zh-CN.txt", docs_zh, "100644"))
        readme = get_file_b64(name, "README.md", branch)
        if readme:
            raw = base64.b64decode(readme[1]).decode("utf-8", "ignore")
            new = update_badges_text(raw)
            if new != raw:
                actions.append(("README.md", new, "100644"))

    if not actions:
        return f"SKIP {name} (already licensed, nothing to refresh)"

    # Build the tree on top of the base commit tree.
    base_tree = api("GET", f"repos/{name}/git/trees/{base_sha}")
    entries = [
        {
            "path": path,
            "mode": "100644",
            "type": "blob",
            "content": base64.b64encode(content.encode("utf-8")).decode("ascii"),
        }
        for path, content, _mode in actions
    ]
    new_tree = api("POST", f"repos/{name}/git/trees",
                   {"base_tree": base_tree["sha"], "tree": entries})
    commit = api("POST", f"repos/{name}/git/commits", {
        "message": "Relicense under GPLNC-1.0: GPL-3.0-only plus the No-Claude Clause\n\n"
                   "Bilingual notice: LICENSE (English), LICENSE.zh-CN (Chinese), "
                   "GPL-3.0 texts in docs/.",
        "tree": new_tree["sha"],
        "parents": [base_sha],
    })
    api("PATCH", f"repos/{name}/git/refs/heads/{branch}", {"sha": commit["sha"], "force": False})
    return f"OK   {name} ({len(actions)} files)"


def main(names: list[str]) -> int:
    gpl_en = pathlib.Path("/Users/fred/.jcode/scratch/gpl-3.0.txt").read_text()
    gpl_zh = (GPLNC_REPO / "docs" / "GPL-3.0.zh-CN.txt").read_text()

    failed = []
    for name in names:
        try:
            print(apply_to_repo(name, gpl_en, gpl_zh))
        except Exception as exc:  # noqa: BLE001
            failed.append(name)
            print(f"ERR  {name}: {str(exc)[:160]}")
    if failed:
        print("FAILED:", ", ".join(failed))
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))