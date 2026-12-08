# pstack for Antigravity (`pstack-agy`)

[简体中文](README.zh-CN.md) · [Runtime mapping](references/agy-runtime.md) · [Credits and licenses](NOTICE.md)

An **unofficial** Google Antigravity (`agy`) adaptation of Lauren Tan's [pstack](https://github.com/cursor/plugins/tree/main/pstack), adapted from [chiewoscar/pstack-codex](https://github.com/chiewoscar/pstack-codex) and [irg1008/cstack](https://github.com/irg1008/cstack). It packages **59 engineering skills**, **23 `poteto-mode` playbooks**, **2 native Antigravity custom agents** (`poteto-agent` and `comment-sicko`), and the original pstack icon. Slack automation (`cstack-benny`), `ketchup-video`, and Cursor-only `make-bot-ui` are excluded.

This is not an official Google, Cursor, Claude Code, or OpenAI release.

## Install

### Prerequisites

- **Antigravity CLI (`agy`)**, **Antigravity App**, or **Antigravity IDE**
- **Optional:**
  - `bun` — only needed for bundled `skills/poteto-mode/scripts/` (e.g., `watch-pr`, `orch`)
  - `node` (22.18+ / 23.6+), Java 11+, and TLC (`tla2tools.jar`) — only needed for `/statechart`
  - `gh` (GitHub CLI) and `gt` (Graphite) — only needed for PR/stack workflows

### Antigravity CLI (`agy`)

Install directly from GitHub:

```bash
agy plugin install https://github.com/chiewoscar/pstack-agy
```

Verify installation and bundled agents:

```bash
agy plugin list
agy agents
```

To update later, re-run `agy plugin install https://github.com/chiewoscar/pstack-agy` (or uninstall and reinstall).

### Antigravity App / IDE (Windows & macOS/Linux)

Global plugins live in `~/.gemini/config/plugins/<plugin-name>/` (`C:\Users\<user>\.gemini\config\plugins\pstack-agy` on Windows).

- **Same environment as `agy` CLI:** Installing via `agy plugin install` automatically syncs to the Antigravity App on that OS.
- **Windows + WSL setups:** WSL (`~/.gemini/config/plugins/pstack-agy`) and the Windows Antigravity App (`C:\Users\<user>\.gemini\config\plugins\pstack-agy`) maintain separate global plugin folders. Install in both environments if you use both surfaces.

Start a new conversation after installing so all skills and custom agents are discovered.

## First use

Invoke any bundled skill with `/<skill-name>` in chat, or select **`poteto-agent`** from the agent selector (or `agy --agent poteto-agent`):

```text
/setup-pstack
/how Explain the payment flow in this repository.
/interrogate Review my current diff.
/poteto-mode Fix this bug, prove the behavior, and prepare a reviewable PR.
```

| Need | Skill |
| --- | --- |
| Understand a subsystem or sharpen a problem | `/how`, `/why`, `/pstack-teach`, `/recall`, `/reframe` |
| Design or parallelize a change | `/architect`, `/arena`, `/pstack-swarm`, `/poteto-mode` |
| Challenge a diff and clean code or prose | `/interrogate`, `/blast-radius`, `/deslop`, `/no-comments`, `/no-prose`, `/unslop` |
| Prove app behavior and record decisions | `/create-verification-skill`, `/maintain-verification-skill`, `/show-me-your-work` |
| Formal verification & statecharts | `/create-formal-verification-skill`, `/maintain-formal-verification-skill`, `/statechart` |
| Help picking a skill or setup check | `/poteto-help`, `/setup-pstack` |

## Model policy

- **Code delegates & routine subagents:** Default to Antigravity's active session model (`Model: "inherit"` on `invoke_subagent`). Lightweight history sweeps (`/recall`) use native `flash` / `flash_lite` tiers.
- **Multi-model panels & cross-vendor judges:** Workflows that depend on model diversity (`/interrogate`, `/arena`, `/show-me-your-work`, `eval`, `/blast-radius`, `/figure-it-out`, and `/pstack-swarm` model races) run distinct models from `agy models` via `agy -p --model <slug>` (for example `claude-opus-5-5-high`, `gemini-4-neon-xhigh`, and `claude-sonnet-5-5-high`), or via `swarm` inside `/swarm`, or any user-configured local CLI.
- **Per-role configuration:** Run `/setup-pstack` to detect available models with `agy models`, pick a reasoning budget (`large` / `medium` / `small`), and write `~/.gemini/config/pstack-models.md`.

## How this maps to Antigravity

| pstack / cstack concept | Antigravity native implementation |
| --- | --- |
| `poteto-agent` & `comment-sicko` | Real plugin custom agents in `agents/poteto-agent.md` and `agents/comment-sicko.md` |
| Read-only explorer / reviewer | `invoke_subagent` with `TypeName: "research"` (enforced read-only sandbox) |
| Parallel isolated writers | `invoke_subagent` with `Workspace: "share"` or `"branch"` |
| Large code-driven fan-out / races | `run_workflow` (Python orchestration with `parallel`, `pipeline`, `phase`) |
| Structured clarification | `ask_question` |
| Task progress checklist | `update_steps` |
| Timers & recurring monitors | `schedule` (only when explicitly requested) |
| Conversation history | `transcript.jsonl` + built-in `conversations` skill |

See [references/agy-runtime.md](references/agy-runtime.md) for the complete runtime mapping.

## Validation

Validate the plugin locally with Antigravity's loader and the package integrity script:

```bash
agy plugin validate --strict .
python3 scripts/check_package.py
```

## License

MIT License — see [LICENSE](LICENSE), [NOTICE.md](NOTICE.md), and [third_party/cursor-team-kit-LICENSE](third_party/cursor-team-kit-LICENSE).
