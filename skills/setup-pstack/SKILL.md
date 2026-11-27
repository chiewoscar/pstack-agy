---
name: setup-pstack
description: Check the local pstack for Antigravity installation, optional Bun/Node/TLC tools, and Antigravity model settings. Use when the user asks to set up pstack, choose a budget, or a bundled script fails.
---

Antigravity runtime: Read `../../references/agy-runtime.md` before following tool or agent steps. Host and user instructions take precedence.

# Set up pstack for Antigravity

1. Confirm that `pstack-agy` is installed and enabled in the current environment (`agy plugin list` in the CLI, or **Customizations > Installed** in the Antigravity App). On Windows + WSL setups, note that WSL (`~/.gemini/config/plugins/pstack-agy`) and Windows App (`C:\Users\<user>\.gemini\config\plugins\pstack-agy`) are separate installs. A new conversation may be needed after installation for all skills and custom agents (`poteto-agent`, `comment-sicko`) to appear.
2. Check `bun --version` only if the requested workflow calls `skills/poteto-mode/scripts/`. Check `node --version`, `java -version`, and `TLA2TOOLS` only if the user plans to run `/statechart`. Do not install tools silently.
3. **Model policy:** Default to Antigravity's own configured model (`model: inherit`) across all skills and subagents. Do not write global `AGENTS.md` or copy external model slugs (`opus`, `sonnet`, `gpt-*`, etc.). If the user explicitly asks for subagent budgeting, use Antigravity's native subagent model tiers (`inherit`, `pro`, `flash`, `flash_lite`). External models are only permitted in adversarial review workflows (such as `/interrogate`) when the user explicitly opts in and an authorized external CLI is available. Only if the user explicitly asks to persist role preferences, write `~/.gemini/config/pstack-models.md` with validated Antigravity tiers (plus any user-approved review-only external tool), and re-read it before use.
4. Do not enable any Slack integration or background automation. The Benny pack is excluded.

If a bundled script fails, run only its targeted test and report the exact failure. Do not run the full suite merely for setup.
