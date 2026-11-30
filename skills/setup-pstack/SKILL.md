---
name: setup-pstack
description: Check the local pstack for Antigravity installation, optional Bun/Node/TLC tools, and Antigravity model settings. Use when the user asks to set up pstack, choose a budget, or a bundled script fails.
---

Antigravity runtime: Read `../../references/agy-runtime.md` before following tool or agent steps. Host and user instructions take precedence.

# Set up pstack for Antigravity

1. Confirm that `pstack-agy` is installed and enabled in the current environment (`agy plugin list` in the CLI, or **Customizations > Installed** in the Antigravity App). On Windows + WSL setups, note that WSL (`~/.gemini/config/plugins/pstack-agy`) and Windows App (`C:\Users\<user>\.gemini\config\plugins\pstack-agy`) are separate installs. A new conversation may be needed after installation for all skills and custom agents (`poteto-agent`, `comment-sicko`) to appear.
2. Check `bun --version` only if the requested workflow calls `skills/poteto-mode/scripts/`. Check `node --version`, `java -version`, and `TLA2TOOLS` only if the user plans to run `/statechart`. Do not install tools silently.
3. **Detect models and configure role defaults:**
   - Run `agy models` to discover the exact model slugs available in this Antigravity account (for example `gemini-4-neon-xhigh`, `claude-opus-5-5-high`, `claude-sonnet-5-5-high`, `gpt-oss-120b-medium`). Optionally check for user-installed external agent CLIs if the user wants an external seat in their panel.
   - Code-writing delegates (`poteto-agent`, `feature`, `refactoring`, `bug-fix`, `perf-issue`, `hillclimb`) and routine `pstack-swarm` slice workers default to `inherit` (the active Antigravity session model via `invoke_subagent`), and `/recall` uses `flash` / `flash_lite`.
   - Multi-model panels and cross-vendor judges (`interrogate reviewers`, `arena runners`, `arena cross-judge pool`, `show-me-your-work` trail reviewer) use distinct models from `agy models` via `agy -p --model <slug>` (or `swarm` inside `/swarm`, or a configured external CLI).
   - If the user wants to customize budgets (`large` / `medium` / `small`) or per-role models, confirm their choices with `ask_question` and write `~/.gemini/config/pstack-models.md` with the validated slugs:

     ```markdown
     # pstack-agy model overrides
     # budget: large
     code delegates: inherit
     recall workers: flash
     swarm workers: inherit
     interrogate reviewers: claude-opus-5-5-high, gemini-4-neon-xhigh, claude-sonnet-5-5-high
     arena runners: claude-opus-5-5-high, gemini-4-neon-xhigh, claude-sonnet-5-5-high
     arena cross-judge pool: claude-opus-5-5-high, gemini-4-neon-xhigh
     trail reviewer pool: claude-opus-5-5-high, gemini-4-neon-xhigh
     ```

   - Only write slugs confirmed by `agy models` (or user-approved local CLIs). Do not overwrite global `AGENTS.md`.
4. Do not enable any Slack integration or background automation. The Benny pack is excluded.

If a bundled script fails, run only its targeted test and report the exact failure. Do not run the full suite merely for setup.
