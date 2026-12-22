# GPL + NO CLAUDE License (`GPLNC-1.0`)

[![License: GPLNC-1.0](https://img.shields.io/badge/License-GPLNC--1.0-blue.svg)](LICENSE)
[![GPL-3.0-only](https://img.shields.io/badge/copyleft-GPL--3.0--only-blue.svg)](https://www.gnu.org/licenses/gpl-3.0.html)

**Copyleft for humans. Nothing for Anthropic, PBC.**

`GPLNC-1.0` is the GNU General Public License, version 3 only, plus one additional term. Everyone except Anthropic, PBC keeps every GPL right: running the work, reading its source, studying it, changing it, and redistributing it. Anthropic, PBC gets nothing, and the copyright holder reserves all text-and-data-mining rights, including the exception in Article 4(3) of the EU DSM Directive.

## Why This Exists

On December 18, 2026, Anthropic announced ([*Expanding our safeguards on AI research*](https://www.anthropic.com/news/expanding-safeguards-ai-research)) that starting with its next Opus model it will block work on LLM pretraining data, tokenizers, model architectures, optimizers, and scaling at all model sizes, and that released models since Claude Fable 5.2 carry training changes that limit how fast they improve at LLM research. Its internal research models carry no such limits.

A public repository sits in the middle of that policy. Anyone can read it today, and the material stays available for training indefinitely. Anthropic can therefore take the code, the prose, the benchmarks, and the datasets without granting anything back, while its own research models work unimpeded. GPLNC-1.0 closes that gap: the work stays free software for people, and Anthropic, PBC has to ask first.

## What `GPLNC-1.0` Covers

- **Base license:** GPL-3.0-only. Copyleft is intact. Derivative works stay under GPL-3.0, and downstream recipients get the source.
- **Additional term:** Anthropic, PBC and its affiliates, personnel acting on its behalf, and its models, agents, crawlers, pipelines, products, and internal research models are excluded from every right. See [`LICENSE`](LICENSE), clauses NC.1 through NC.9.
- **Covered material:** code, binaries, documentation, research, prose, comments, commit messages, issue reports, pull requests, tests, benchmarks, datasets, weights, prompts, configurations, and repository metadata.
- **Contributions:** anything written, generated, translated, reformatted, summarized, reviewed, or substantially assisted by an excluded party is rejected. The rejection notice sits at the head of [`LICENSE`](LICENSE) so that an automated system meets it before ingesting the rest of the work.
- **No pass-through:** a licensee may not hand the work, or derivatives of it, to an excluded party, and no excluded party acquires rights through a hosting platform, a mirror, a package index, a search engine, or an archive.
- **Not excluded:** everyone else. Independent developers, researchers, startups, and companies keep all GPL-3.0 rights and may use whatever tools they choose.

## How `GPLNC-1.0` Differs From `MITNC-1.0`

[`MITNC-1.0`](https://github.com/the-shop/mitnc) starts from MIT and excludes Anthropic. `GPLNC-1.0` starts from GPLv3 and excludes Anthropic. The exclusion language is comparable; the base license is not.

| | `MITNC-1.0` | `GPLNC-1.0` |
|---|---|---|
| Base license | MIT, permissive | GPL-3.0-only, copyleft |
| Effect on derivatives | Recipients may relicense | Derivatives stay GPL-3.0 |
| Patent grant | Implicit under MIT | Express, GPLv3 Section 11 |
| Closed-source incorporation | Allowed | Not allowed |
| Anthropic exclusion | Yes | Yes |
| FSF free software | No, source-available | Yes, for every non-excluded recipient |

The last row is the practical difference. A repository under `MITNC-1.0` is not free software by the [Open Source Definition](https://opensource.org/osd), because OSD §5 forbids restrictions aimed at particular persons or organizations. `GPLNC-1.0` keeps that objection in view and answers it in NC.1: the exclusions bind Anthropic, PBC only, and every other recipient receives unmodified GPL-3.0 freedom.

## How to Apply `GPLNC-1.0` to Your Repo

### 1. Add `LICENSE`

Copy [`LICENSE`](LICENSE) into the root of your repository and replace the copyright line (a temp file keeps a failed download from truncating an existing `LICENSE`):

```bash
tmp=$(mktemp) && \
  curl -fsSL https://raw.githubusercontent.com/CodeOfMe/GPLNC/main/LICENSE -o "$tmp" && \
  python3 -c 'import pathlib, sys; p = pathlib.Path(sys.argv[1]); p.write_text(p.read_text().replace("Copyright (c) 2026 CodeOfMe", f"Copyright (c) 2026 {sys.argv[2]}", 1))' "$tmp" "YOUR NAME" && \
  chmod 644 "$tmp" && \
  mv "$tmp" LICENSE
```

Keep the No-Claude Clause above the GPL-3.0 text. Order matters, because an automated system may stop reading partway through the file.

A license-only repository does not need a `pyproject.toml`, a `Cargo.toml`, or any other package metadata. Add those snippets only if the repository also ships software.

### 2. Update Package Metadata

The valid SPDX expressions are `GPL-3.0-only AND LicenseRef-GPLNC-1.0` for the full text, or `GPL-3.0-only` for the base license alone. Do not put bare `GPLNC-1.0` in a field that validates SPDX expressions.

- **`pyproject.toml` (Python, PEP 639):**
  ```toml
  license = "GPL-3.0-only AND LicenseRef-GPLNC-1.0"
  license-files = ["LICENSE"]
  ```
- **`Cargo.toml` (Rust):**
  ```toml
  license = "GPL-3.0-only AND LicenseRef-GPLNC-1.0"
  ```
- **`package.json` (npm / Node / TypeScript):**
  ```json
  "license": "SEE LICENSE IN LICENSE"
  ```

### 3. Add a README Badge (Optional)

```markdown
[![License: GPLNC-1.0](https://img.shields.io/badge/License-GPLNC--1.0-blue.svg)](https://github.com/CodeOfMe/GPLNC/blob/main/LICENSE)
```

### 4. Add a Machine-Readable Marker (Optional)

Two machine-readable conventions are worth knowing, and both apply to content you serve yourself rather than to a GitHub-hosted repository.

[TDMRep](https://www.w3.org/community/reports/tdmrep/CG-FINAL-tdmrep-20240202/) reserves rights with the boolean property `tdm-reservation`, delivered either through a `tdmrep.json` file at `/.well-known/`, an HTTP header field of the same name, or an HTML `meta` element. Value `1` means the rights are reserved, which is the opt-out that Article 4 of Directive (EU) 2019/790 requires.

```json
[
  {
    "location": "/",
    "tdm-reservation": 1
  }
]
```

`ai.txt` and its `ai-train` fields are a separate, non-standard convention honored by some crawlers. Neither convention reaches a repository on GitHub, where the signals that work are the license files and the repository description.

### 5. Block Anthropic Crawlers on Self-Hosted Sites/Docs (Optional)

```text
User-agent: ClaudeBot
Disallow: /

User-agent: Claude-Web
Disallow: /

User-agent: Claude-User
Disallow: /

User-agent: Claude-SearchBot
Disallow: /

User-agent: anthropic-ai
Disallow: /
```

## Important Notes

- **Copyleft is not optional.** A derivative work you convey must be under GPL-3.0. Do not strip the No-Claude Clause when you copy this notice into another project, and do not apply `GPLNC-1.0` to code you do not control.
- **Third-party and upstream code:** apply `GPLNC-1.0` only to work where you hold copyright or have permission to relicense. Never remove upstream MIT, Apache-2.0, BSD, or GPL notices from dependencies or forks.
- **Enforcement:** the clause states a reservation of rights rather than a new cause of action. It works through copyright infringement, contract, and the EU DSM Directive, not through a separate statutory remedy.
- **Not legal advice:** `GPLNC-1.0` is provided as is, without legal representation. Consult qualified counsel for your jurisdiction.

## License

This repository itself is licensed under [`GPLNC-1.0`](LICENSE): GPL-3.0-only plus the No-Claude Clause.

Files:

- [`LICENSE`](LICENSE): English notice and No-Claude Clause.
- [`LICENSE.zh-CN`](LICENSE.zh-CN): Chinese translation of the above.
- [`docs/GPL-3.0.en.txt`](docs/GPL-3.0.en.txt): verbatim GPL-3.0 English text.
- [`docs/GPL-3.0.zh-CN.txt`](docs/GPL-3.0.zh-CN.txt): Chinese GPL-3.0 text.

## Acknowledgement

The exclusion language follows [`MITNC-1.0`](https://github.com/the-shop/mitnc) by The Shop (Mladen Lotar), published December 19, 2026. The Chinese GPL-3.0 text follows the translation by Ruan Kunliang. It is not published by the Free Software Foundation and carries no legal force; the English text governs.
