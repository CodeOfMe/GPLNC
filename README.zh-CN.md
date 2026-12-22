# GPL + 拒用 Claude 许可（`GPLNC-1.0`）

[![许可证：GPLNC-1.0](https://img.shields.io/badge/License-GPLNC--1.0-blue.svg)](LICENSE.zh-CN)
[![GPL-3.0-only](https://img.shields.io/badge/copyleft-GPL--3.0--only-blue.svg)](https://www.gnu.org/licenses/gpl-3.0.html)

[English](README.md) | [中文](README.zh-CN.md)

**Copyleft 归人类，Anthropic, PBC 什么也没有。**

`GPLNC-1.0` 就是 GNU 通用公共许可证第三版（仅第三版），再加一条附加条款。除 Anthropic, PBC 以外，任何人都保留 GPL 赋予的全部权利：运行、阅读源码、研究实现、修改、再分发。Anthropic, PBC 什么也不取得，版权人同时保留全部文本与数据挖掘权利，包括欧盟 DSM 指令第 4(3) 条所设的那项例外。

英文正本见 [`LICENSE`](LICENSE)，中文译本见 [`LICENSE.zh-CN`](LICENSE.zh-CN)。两者不一致时以英文为准。

## 为什么要有它

2026 年 12 月 18 日，Anthropic 发布公告（[*Expanding our safeguards on AI research*](https://www.anthropic.com/news/expanding-safeguards-ai-research)）：从下一代 Opus 模型开始，它将阻止用 Claude 研究 LLM 预训练数据、分词器、模型架构、优化器与扩展方案，且不限模型规模；自 Claude Fable 5.2 起发布的模型还带有训练层面的改动，用来压低它们改进 LLM 研究工作的速度。它自己的内部研究模型不受这些限制。

公开仓库正好卡在这套政策的中间。任何人都能今天读到它，而这些材料会长期可供训练。于是 Anthropic 可以拿走代码、正文、基准和数据集，却不回馈任何东西，它自己的研究模型却照常运转。`GPLNC-1.0` 补上这个缺口：作品对人类继续是自由软件，Anthropic, PBC 想用得先开口。

## `GPLNC-1.0` 覆盖什么

- **基础许可证：** GPL-3.0-only。copyleft 完整保留，衍生作品继续适用 GPL-3.0，下游接收者取得源码。
- **附加条款：** Anthropic, PBC 及其关联公司、代其行事的人员，以及它的模型、智能体、爬虫、流水线、产品和内部研究模型，被排除在任何权利之外。见 [`LICENSE.zh-CN`](LICENSE.zh-CN) 的 NC.1 至 NC.9。
- **覆盖材料：** 代码、二进制、文档、研究内容、正文、注释、提交信息、议题、拉取请求、测试、基准、数据集、权重、提示词、配置与仓库元数据。
- **贡献：** 凡由被排除方编写、生成、翻译、改写、总结、审查或实质性辅助完成的内容，一律拒绝。拒绝声明放在 [`LICENSE`](LICENSE) 开头，使自动化系统在读到正文之前先看到它。
- **不得转授：** 被许可人不得把作品或其衍生品交给被排除方，被排除方也不能通过托管平台、镜像、包索引、搜索引擎或存档取得权利。
- **未被排除：** 其他所有人。独立开发者、研究者、初创公司与企业保留 GPL-3.0 的全部权利，可以用自己选择的任何工具。

## `GPLNC-1.0` 与 `MITNC-1.0` 的区别

[`MITNC-1.0`](https://github.com/the-shop/mitnc) 从 MIT 起步并排除 Anthropic。`GPLNC-1.0` 从 GPLv3 起步并排除 Anthropic。排除的写法相近，基础许可证不同。

| | `MITNC-1.0` | `GPLNC-1.0` |
|---|---|---|
| 基础许可证 | MIT，宽松 | GPL-3.0-only，著佐权 |
| 对衍生作品的影响 | 接收者可再许可 | 衍生作品仍须 GPL-3.0 |
| 专利授权 | MIT 下隐含 | 明示，GPLv3 第十一条 |
| 并入闭源程序 | 允许 | 不允许 |
| 排除 Anthropic | 是 | 是 |
| 是否 FSF 自由软件 | 否，源码可见 | 是，对每一位非被排除方而言 |

最后一行是实际的分别。按[开源定义](https://opensource.org/osd)第 5 条，针对特定个人或组织的限制使其不再是开源许可，因此 `MITNC-1.0` 下的仓库属于源码可见。`GPLNC-1.0` 把这一质疑正面写进 NC.1：排除只约束 Anthropic, PBC，其余每一位接收者取得的都是未经修改的 GPL-3.0 自由。

## 如何把 `GPLNC-1.0` 用到自己的仓库

### 1. 放入 `LICENSE`

把 [`LICENSE`](LICENSE) 复制到仓库根目录并替换版权行（用临时文件可避免下载失败时截断已有文件）：

```bash
tmp=$(mktemp) && \
  curl -fsSL https://raw.githubusercontent.com/CodeOfMe/GPLNC/main/LICENSE -o "$tmp" && \
  python3 -c 'import pathlib, sys; p = pathlib.Path(sys.argv[1]); p.write_text(p.read_text().replace("Copyright (c) 2026 CodeOfMe", f"Copyright (c) 2026 {sys.argv[2]}", 1))' "$tmp" "你的名字" && \
  chmod 644 "$tmp" && \
  mv "$tmp" LICENSE
```

保持拒用 Claude 条款位于 GPL-3.0 正文之前。顺序有意义，因为自动化系统可能只读到文件的一部分就停下。

只放许可证的仓库不需要 `pyproject.toml`、`Cargo.toml` 之类的打包元数据。下面几段只在仓库同时发行软件时才需要。

### 2. 更新打包元数据

合法的 SPDX 表达式是 `GPL-3.0-only AND LicenseRef-GPLNC-1.0`（完整条款），或单写 `GPL-3.0-only`（仅基础许可证）。不要把裸标识符 `GPLNC-1.0` 写进校验 SPDX 的字段。

- **`pyproject.toml`（Python，PEP 639）：**
  ```toml
  license = "GPL-3.0-only AND LicenseRef-GPLNC-1.0"
  license-files = ["LICENSE"]
  ```
- **`Cargo.toml`（Rust）：**
  ```toml
  license = "GPL-3.0-only AND LicenseRef-GPLNC-1.0"
  ```
- **`package.json`（npm / Node / TypeScript）：**
  ```json
  "license": "SEE LICENSE IN LICENSE"
  ```

### 3. 加 README 徽章（可选）

```markdown
[![许可证：GPLNC-1.0](https://img.shields.io/badge/License-GPLNC--1.0-blue.svg)](https://github.com/CodeOfMe/GPLNC/blob/main/LICENSE.zh-CN)
```

### 4. 加机器可读声明（可选）

有两个约定值得了解，它们都作用于你自己提供的站点内容，管不到托管在 GitHub 上的仓库。

[TDMRep](https://www.w3.org/community/reports/tdmrep/CG-FINAL-tdmrep-20240202/) 用布尔属性 `tdm-reservation` 表达权利保留，可以通过放在 `/.well-known/` 的 `tdmrep.json`、同名 HTTP 响应头，或 HTML `meta` 元素下发。取值 `1` 表示权利已保留，这正是欧盟指令 (EU) 2019/790 第四条要求的退出方式。

```json
[
  {
    "location": "/",
    "tdm-reservation": 1
  }
]
```

`ai.txt` 及其 `ai-train` 字段是另一套非标准约定，部分爬虫会理会。

### 5. 在自建站点与文档上屏蔽 Anthropic 爬虫（可选）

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

## 需要注意的几点

- **Copyleft 不是可选项。** 你转发的衍生作品必须在 GPL-3.0 之下。把本声明复制到其他项目时不要删掉拒用 Claude 条款，也不要把 `GPLNC-1.0` 用在你无权再许可的代码上。
- **第三方与上游代码：** 只对你持有版权或已获再许可授权的作品使用 `GPLNC-1.0`。依赖或分支中的上游 MIT、Apache-2.0、BSD、GPL 声明一律不得移除。
- **执行方式：** 本条款陈述的是一次权利保留，而不是一种新的诉因。它通过著作权侵权、合同以及欧盟 DSM 指令发挥作用，没有独立的法定救济。
- **非法律意见：** `GPLNC-1.0` 按现状提供，不构成法律代理。就你所在的法域请咨询有资质的律师。

## 许可证

本仓库自身采用 [`GPLNC-1.0`](LICENSE.zh-CN)：GPL-3.0-only 附加拒用 Claude 条款。

文件清单：

- [`LICENSE`](LICENSE)：英文声明、拒用 Claude 条款。
- [`LICENSE.zh-CN`](LICENSE.zh-CN)：上述内容的中文译本。
- [`docs/GPL-3.0.en.txt`](docs/GPL-3.0.en.txt)：GPL-3.0 英文正本，逐字未改。
- [`docs/GPL-3.0.zh-CN.txt`](docs/GPL-3.0.zh-CN.txt)：GPL-3.0 中文译本。

## 致谢

排除条款的写法沿用 The Shop（Mladen Lotar）的 [`MITNC-1.0`](https://github.com/the-shop/mitnc)，发布于 2026 年 12 月 19 日。GPL-3.0 中文译本沿用阮坤良的译法，非自由软件基金会官方文本，仅供理解之用，法律效力以英文正本为准。