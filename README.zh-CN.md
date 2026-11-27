# pstack for Antigravity (`pstack-agy`)

[English](README.md) · [运行时映射](references/agy-runtime.md) · [致谢与许可](NOTICE.md)

基于 Lauren Tan 的 [pstack](https://github.com/cursor/plugins/tree/main/pstack)、[irg1008/cstack](https://github.com/irg1008/cstack) 以及 [chiewoscar/pstack-codex](https://github.com/chiewoscar/pstack-codex) 打造的**非官方** Google Antigravity (`agy`) 插件适配版。完整打包了 **57 个工程技能（Skills）**、**23 份 `poteto-mode` 作战手册（Playbooks）**、**2 个 Antigravity 原生自定义智能体（`poteto-agent` 与 `comment-sicko`）** 以及原版图标。不包含 Slack 自动化（`cstack-benny`）、`ketchup-video` 及仅限 Cursor 的 `make-bot-ui`。

本项目为独立社区适配，并非 Google、Cursor、Anthropic 或 OpenAI 官方发布。

## 安装

### 前置条件

- **Antigravity CLI (`agy`)**、**Antigravity App** 或 **Antigravity IDE**
- **可选依赖：**
  - `bun` — 仅在运行 `skills/poteto-mode/scripts/`（如 `watch-pr`、`orch`）时需要
  - `node` (22.18+ / 23.6+)、Java 11+ 与 TLC（`tla2tools.jar`）— 仅在使用 `/statechart` 时需要
  - `gh`（GitHub CLI）与 `gt`（Graphite）— 仅在 PR/栈管理流程中需要

### Antigravity CLI (`agy`)

直接从 GitHub 安装：

```bash
agy plugin install https://github.com/chiewoscar/pstack-agy
```

验证插件和自定义智能体：

```bash
agy plugin list
agy agents
```

### Windows 与 WSL 双环境说明

WSL（`~/.gemini/config/plugins/pstack-agy`）与 Windows 桌面端 Antigravity App（`C:\Users\<用户名>\.gemini\config\plugins\pstack-agy`）分别维护独立的全局插件目录。如果你同时使用 WSL CLI 和 Windows App，需要在两个环境中分别安装并开启新对话以加载全部技能。

## 快速上手

在对话中直接使用 `/<技能名>` 调用，或在智能体选择器中切换到 **`poteto-agent`**（CLI 可用 `agy --agent poteto-agent`）：

```text
/setup-pstack
/how 解释一下这个仓库里的支付流程。
/interrogate 审查我当前的改动。
/poteto-mode 修复这个 bug，验证生效并准备一个可审查的 PR。
```

| 场景 | 技能 |
| --- | --- |
| 理解子系统与历史背景 | `/how`、`/why`、`/pstack-teach`、`/recall` |
| 架构设计与并行探索 | `/architect`、`/arena`、`/pstack-swarm`、`/poteto-mode` |
| 对抗审查与代码/文案清理 | `/interrogate`、`/blast-radius`、`/deslop`、`/no-comments`、`/unslop` |
| 实证验证与决策日志 | `/create-verification-skill`、`/maintain-verification-skill`、`/show-me-your-work` |
| 形式化验证与状态图 | `/create-formal-verification-skill`、`/maintain-formal-verification-skill`、`/statechart` |
| 帮助选技能与环境自检 | `/poteto-help`、`/setup-pstack` |

## 模型策略

`pstack-agy` 默认全程使用 **Antigravity 当前配置的自有模型（`model: inherit`）**，不硬编码也不强制依赖 `opus`、`sonnet`、`gpt-*` 等外部模型。

- **原生分级预算：** 需要子智能体成本分级时，使用 Antigravity 原生档位（`inherit`、`pro`、`flash`、`flash_lite`）。
- **审查例外：** 仅在对抗性审查流程（如 `/interrogate`）中，且用户明确要求启用外部模型并已授权相应 CLI 工具时，才允许使用外部模型；否则保持使用 Antigravity 自有模型配合独立审查视角和可执行复现证据。

## 校验

```bash
agy plugin validate --strict .
python3 scripts/check_package.py
```

## 许可协议

MIT License，详见 [LICENSE](LICENSE)、[NOTICE.md](NOTICE.md) 与 [third_party/cursor-team-kit-LICENSE](third_party/cursor-team-kit-LICENSE)。
