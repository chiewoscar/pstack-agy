# Antigravity runtime mapping for pstack

This file applies to every skill in `pstack-agy`. Treat any upstream Cursor or Claude Code syntax in supporting references as an intent description, not a literal Antigravity tool call. System, developer, `AGENTS.md` / `GEMINI.md`, and explicit user instructions always take precedence over this plugin. Never spawn parallel subagents just because a template mentions them; use them only when the task genuinely benefits from independent work.

## Skills, steps, and questions

- Invoke bundled skills with `/<skill-name>` (for example, `/how`, `/interrogate`, `/poteto-mode`) or by reading the skill's `SKILL.md` in this plugin.
- For structured multi-choice questions or design forks, use `ask_question`. For trivial yes/no or open questions, ask in plain text. Never invent an unavailable `AskQuestion` or `request_user_input_async` tool.
- For multi-step task checklists ("open a todolist"), use `update_steps`.
- Discover available MCP servers and tools from the active session's tool list. Do not assume a `mcps/` directory or a specific connector is installed; use only enabled integrations.
- Project-local skills belong under `.agents/skills/` (or the repository's established convention).
- When authoring or revising skills, consult Antigravity's built-in `agy-customizations` skill (`docs/skills.md`) and `writing-for-agents` (if installed) instead of Codex's `$skill-creator`.

## Model policy

- **Code delegates and routine subagents:** Default to Antigravity's active session model (`Model: "inherit"` on `invoke_subagent`). Use native subagent tiers (`pro`, `flash`, `flash_lite`) when a skill calls for a fast/cheap worker (such as `/recall`) or when the user asks for a smaller budget.
- **Multi-model panels, cross-vendor judges, and model races:** `invoke_subagent` only accepts tier names (`inherit`, `pro`, `flash`, `flash_lite`), not explicit model slugs. For workflows whose value depends on **different model families or another vendor's model** (`/interrogate`, `/arena`, `/show-me-your-work`, `eval`, `/blast-radius`, `/figure-it-out`, and `/pstack-swarm` model races):
  1. Read `~/.gemini/config/pstack-models.md` if it exists; otherwise inspect available Antigravity models with `agy models`.
  2. Spawn each distinct-model seat with `agy --sandbox --disable-slash-commands --print-timeout 0 --model <slug> -p="$(cat prompt.txt)"` (keep `--sandbox` BEFORE `-p=...` because `-p` consumes its argument; pass `--print-timeout 0` for `high`/`xhigh` seats because `agy` buffers stdout until completion and mid-turn timeouts discard all reasoning and output), or use `swarm` with `model: "<slug>"` when already inside an active `/swarm` session. If the user has configured an installed external agent CLI in `pstack-models.md` (for example `claude -p` or another local CLI), that seat may run through it as well.
  3. **Default multi-model panel (when present in `agy models`):** `claude-opus-5-5-high`, `gemini-4-neon-xhigh`, and a third distinct seat (`claude-sonnet-5-5-high` or `gpt-oss-120b-medium`, or a user-configured external CLI). **Default cross-vendor judge:** pick a model from a different vendor than the parent session (for example `claude-opus-5-5-high` when the parent runs Gemini, or `gemini-4-neon-xhigh` when the parent runs Claude).
  4. **Honest fallback:** If a requested slug is rejected or `agy --sandbox -p=...` is unavailable in the current sandbox, fall back to the nearest valid slug from `agy models`, or drop to same-model `invoke_subagent` lenses and explicitly state that cross-model diversity did not run. Never claim multi-model diversity from same-model workers.

## Worker execution modes

Choose the Antigravity primitive from the required effect, not from a copied Cursor or Claude parameter name. Keep pstack's role prompts, independent review lenses, decision log, and verification gates in every mode.

| Original pstack / cstack intent | Antigravity execution | Notes & limits |
| --- | --- | --- |
| Cursor `Task`, Claude `Agent`, Codex `spawn_agent` | `invoke_subagent` (or `run_workflow` for code-orchestrated fan-out / pipelines) | Subagents run asynchronously and notify the parent on completion; do not poll in a loop. |
| `subagent_type: poteto-agent` / `comment-sicko` | Bundled custom agents under `agents/poteto-agent.md` and `agents/comment-sicko.md` | Registered natively by this plugin (`agy agents`). |
| `subagent_type: Explore` / `readonly: true` | `invoke_subagent` with `TypeName: "research"` | Built-in read-only sandbox with no network access. |
| `subagent_type: general-purpose` | `invoke_subagent` with `TypeName: "self"` (or `define_subagent` for a specialized role) | Inherits parent tools; keep `Model: "inherit"` by default. |
| `run_in_background: true` | `invoke_subagent` (always runs asynchronously in the background) | Stop calling tools or continue independent work; reactive wakeup delivers the reply. |
| Worktree / writer isolation | `invoke_subagent` with `Workspace: "share"` (git-worktree-like shared repo copy) or `Workspace: "branch"` (isolated clone) | Prefer `Workspace: "share"` for parallel writers editing the same repo. |
| Large multi-unit fan-out / race / pipeline | `run_workflow` (read the built-in `run-workflow` skill first) | Uses Python orchestration (`agent`, `parallel`, `pipeline`, `phase`). |
| Built-in Antigravity `/swarm` board | Only call the `swarm` tool when already inside an active `/swarm` session or when the user explicitly invoked `/swarm` | Outside `/swarm`, use `invoke_subagent` or `run_workflow` for pstack's `pstack-swarm` skill fan-out. |
| Independent headless / cross-model run | `agy --sandbox --disable-slash-commands --print-timeout 0 --model <slug> -p="$(cat prompt.txt)"` | Native Antigravity multi-model runner for `/interrogate`, `/arena`, cross-vendor judges, and model races. |
| Remote / cloud isolation | `agy --remote-agent` (only when configured and explicitly authorized by the user) | Never assume remote environments exist or carry uncommitted local files. |
| Per-role `model` | `Model: "inherit"` (or `pro` / `flash` / `flash_lite`) for `invoke_subagent`; `agy -p --model <slug>` or `~/.gemini/config/pstack-models.md` for multi-model panels & cross-vendor judges | See Model policy above; check `agy models` for valid slugs. |

### Same-workspace vs isolated writers

- Read-only research and code reviews should use `TypeName: "research"` (or a read-only `define_subagent` with `EnableWriteTools: false`) so write isolation is enforced.
- Parallel writers must not edit the same files in `Workspace: "inherit"`. Use `Workspace: "share"` (or `Workspace: "branch"`), or assign disjoint file scopes / explicit Git worktrees, and inspect every returned diff before combining.
- Continue an existing subagent's work with `send_message` rather than spawning a duplicate sibling unless a fresh context is intentionally needed.

## Transcripts, conversations, and scheduling

- **Current conversation transcript:** Read `<appDataDir>/brain/<conversation-id>/.system_generated/logs/transcript.jsonl` (start with compact `transcript.jsonl`; consult `transcript_full.jsonl` only for specific lines marked with `truncated_fields`).
- **Prior conversations:** Use Antigravity's built-in `conversations` skill (local conversation API) or user-provided conversation IDs/exports, scoped strictly to the active project. Never mine unrelated projects without permission.
- **Scheduling / heartbeats:** Never use shell `sleep` as a timer. Use `schedule` (`DurationSeconds` for one-shot waits, `CronExpression` for recurring jobs) only when genuinely needed or requested. Never create a recurring cron just because a playbook mentions `/loop` unless the user explicitly asked for recurring monitoring.
- **Approval boundaries:** Respect host and user approval boundaries for commits, pushes, merges, deployments, publication, credentials, and destructive cleanup. A skill or playbook never overrides those gates.

## Scripts and cross-platform notes

- `skills/poteto-mode/scripts/` uses **Bun**. Run only when `bun` is installed and the requested playbook needs a script.
- On both WSL/Linux and native Windows, run the PR watcher with `bun <plugin-root>/skills/poteto-mode/scripts/watch-pr/watch-pr <options>`.
- `statechart` runs directly with `node --disable-warning=ExperimentalWarning <plugin-root>/skills/statechart/scripts/statechart.ts <spec> <options>` on Node 22.18+ / 23.6+. Set native `TLA2TOOLS` and `JAVA` paths for an existing TLC JAR and Java 11+. A locally provisioned JAR may live in `~/.gemini/antigravity/plugin_data/pstack-agy/tools/tla2tools.jar` (or the CLI data directory); check that location before relying on mise. Do not assume Windows paths work inside WSL.
- `worktree-audit.sh` is a Bash helper for Unix/WSL. On native Windows, perform a targeted PowerShell / Git audit instead.
- WSL (`~/.gemini/config/plugins/pstack-agy`) and Windows Antigravity App (`C:\Users\<user>\.gemini\config\plugins\pstack-agy`) maintain separate global plugin directories. Update both environments when upgrading.
