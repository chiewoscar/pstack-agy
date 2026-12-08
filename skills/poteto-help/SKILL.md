---
name: poteto-help
description: Help users set up pstack for Antigravity and choose a skill, playbook, or principle. Use for pstack help and skill selection questions.
---

Antigravity runtime: Read `../../references/agy-runtime.md` before following tool or agent steps. Host and user instructions take precedence.

# Poteto help

Answer a help question without starting the workflow it asks about. If the user asks for work, invoke the relevant skill and do the work. Read the linked skill before explaining its behavior. The installed port owns the answer when upstream differs.

## Setup and use

Install this plugin in Antigravity CLI with:

```bash
agy plugin install https://github.com/chiewoscar/pstack-agy
```

For Windows Antigravity App alongside WSL, install into both `~/.gemini/config/plugins/pstack-agy` (WSL) and `C:\Users\<user>\.gemini\config\plugins\pstack-agy` (Windows). Start a new conversation so Antigravity discovers all 59 skills and 2 custom agents (`poteto-agent` and `comment-sicko`).

Use `/setup-pstack` to inspect available models (`agy models`), check prerequisites, and optionally write `~/.gemini/config/pstack-models.md`. Code delegates default to Antigravity's active session model (`inherit`), `/recall` uses `flash` / `flash_lite`, and multi-model panels / cross-vendor judges (`/interrogate`, `/arena`, `/show-me-your-work`, `eval`, `/blast-radius`) run distinct models via `agy -p --model <slug>` (or configured external CLIs). Do not describe Cursor Custom Modes or `/loop` as Antigravity features.

For a substantial task, use `/poteto-mode` (or select the bundled `poteto-agent` custom agent) with the goal and an observable completion condition. Playbooks live inside `skills/poteto-mode/playbooks/` and are not separate slash commands. A request to babysit a PR stops at merge-ready; a request to ship authorizes the shipping workflow within the user's stated scope. A plan request produces a plan and does not authorize its execution.

## Pick a skill

| Skill | When it helps |
| --- | --- |
| [`/architect`](../architect/SKILL.md) | Sketch types, signatures, and module structure before code, then stay in the loop while implementation fills in. Use for `/architect`, "architect this", "design this", or non-trivial work where jumping to code would lock in the wrong shape. |
| [`/arena`](../arena/SKILL.md) | Spawn N parallel candidates at the same task, pick a base, graft the strongest parts of the losers into it. Use for `/arena`, "arena this", "throw it in the arena", or when one attempt at a non-trivial artifact would lock in the wrong shape. |
| [`/automate-me`](../automate-me/SKILL.md) | Draft or revise a personal `-mode` skill from your working conventions and recent conversation history. |
| [`/benchmark-checklist`](../benchmark-checklist/SKILL.md) | Vet a perf measurement (limiter, tuning, limits, errors, repeatability, relevance, and whether the work happened) before reporting or acting on it. |
| [`/blast-radius`](../blast-radius/SKILL.md) | Find what a change could break somewhere else before it ships, beyond the diff, and prove safety by running real code. |
| [`/bro`](../bro/SKILL.md) | Restate the last message in plain human language, with no jargon. |
| [`/correct`](../correct/SKILL.md) | Find mistakes agents keep repeating in this repo and make each one impossible via architecture, types, lints, tests, then docs. |
| [`/create-formal-verification-skill`](../create-formal-verification-skill/SKILL.md) | Generate a project-local skill that formally verifies high-stakes concurrency, retries, state machines, parsers, or unsafe code. |
| [`/create-verification-skill`](../create-verification-skill/SKILL.md) | Generate a project-local verification skill that drives your app the way a user does (CLI, TUI, browser, Electron, web). |
| [`/deslop`](../deslop/SKILL.md) | Remove AI-generated code slop from a branch or diff before committing or opening a PR. |
| [`/figure-it-out`](../figure-it-out/SKILL.md) | Design an auditable bespoke playbook when no narrower playbook fits a large or cross-cutting effort. |
| [`/how`](../how/SKILL.md) | Explain subsystem architecture, runtime flow, placement, ownership, and layering before changing code. |
| [`/in-your-own-words`](../in-your-own-words/SKILL.md) | Restate in your own words what you think the user's goals and problem are. |
| [`/interrogate`](../interrogate/SKILL.md) | Adversarial multi-lens review to challenge a diff, design, or plan and verify findings with executable evidence. |
| [`/ketchup`](../ketchup/SKILL.md) | Catch the user up on what changed in this chat since their last message, in plain words and small visuals. |
| [`/maintain-formal-verification-skill`](../maintain-formal-verification-skill/SKILL.md) | Bring a project's formal verification back in line with code changes and classify failures as model drift vs real bugs. |
| [`/maintain-verification-skill`](../maintain-verification-skill/SKILL.md) | Audit a project's verification skill and feature map against current code and live behavior. |
| [`/no-comments`](../no-comments/SKILL.md) | Delegate to the bundled `comment-sicko` agent, fix accepted findings, and offer structural encodings for claimed constraints. |
| [`/no-prose`](../no-prose/SKILL.md) | Audit unstructured agent-facing prose, replace enforceable rules with code, types, lints, and tests, and prune remaining text by blinded ablation. |
| [`/poteto-help`](../poteto-help/SKILL.md) | Guide users through pstack setup, `/poteto-mode`, and picking the right skill, playbook, or principle. |
| [`/poteto-mode`](../poteto-mode/SKILL.md) | Poteto's full engineering style: concise verified replies, deliberate subagents, unslopped prose, simple code, and 23 playbooks. |
| [`/principle-attack-the-premise`](../principle-attack-the-premise/SKILL.md) | Apply when 2+ fixes sharing one premise have failed the same gate. |
| [`/principle-boundary-discipline`](../principle-boundary-discipline/SKILL.md) | Guards at system boundaries, trust internal types, keep business logic pure. |
| [`/principle-build-the-lever`](../principle-build-the-lever/SKILL.md) | Build the script, codemod, or check that proves or performs non-trivial work. |
| [`/principle-encode-lessons-in-structure`](../principle-encode-lessons-in-structure/SKILL.md) | Encode repeated instructions as lints, types, checks, or scripts instead of more prose. |
| [`/principle-exhaust-the-design-space`](../principle-exhaust-the-design-space/SKILL.md) | Build 2-3 competing prototypes for novel decisions with no precedent. |
| [`/principle-experience-first`](../principle-experience-first/SKILL.md) | Optimize for user delight over implementation convenience. |
| [`/principle-explain-the-number`](../principle-explain-the-number/SKILL.md) | Identify the limiter and rule out measurement artifacts before trusting any perf/eval number. |
| [`/principle-fix-root-causes`](../principle-fix-root-causes/SKILL.md) | Reproduce first and trace symptoms to their root cause. |
| [`/principle-foundational-thinking`](../principle-foundational-thinking/SKILL.md) | Design core types, data structures, and shared state before logic. |
| [`/principle-guard-the-context-window`](../principle-guard-the-context-window/SKILL.md) | Offload bulk reading/searching to subagents and keep summaries in the main thread. |
| [`/principle-laziness-protocol`](../principle-laziness-protocol/SKILL.md) | Bias toward deletion and the smallest change that solves the problem. |
| [`/principle-make-operations-idempotent`](../principle-make-operations-idempotent/SKILL.md) | Design lifecycle steps and loops to converge cleanly across retries and crashes. |
| [`/principle-migrate-callers-then-delete-legacy-apis`](../principle-migrate-callers-then-delete-legacy-apis/SKILL.md) | Migrate all callers and remove legacy APIs in one wave. |
| [`/principle-minimize-reader-load`](../principle-minimize-reader-load/SKILL.md) | Collapse single-caller wrappers, reduce indirection, and shrink mutable scope. |
| [`/principle-model-the-domain`](../principle-model-the-domain/SKILL.md) | Encode stateful or branching logic into explicit domain models instead of scattered conditionals. |
| [`/principle-never-block-on-the-human`](../principle-never-block-on-the-human/SKILL.md) | Proceed on reversible local work and present results instead of asking needless permission. |
| [`/principle-outcome-oriented-execution`](../principle-outcome-oriented-execution/SKILL.md) | Converge directly on the target architecture across phased rewrites. |
| [`/principle-prove-it-works`](../principle-prove-it-works/SKILL.md) | Verify against the real artifact before declaring done. |
| [`/principle-redesign-from-first-principles`](../principle-redesign-from-first-principles/SKILL.md) | Integrate new requirements as if they were foundational from day one. |
| [`/principle-separate-before-serializing-shared-state`](../principle-separate-before-serializing-shared-state/SKILL.md) | Eliminate shared mutable state before adding locks or serialization. |
| [`/principle-sequence-verifiable-units`](../principle-sequence-verifiable-units/SKILL.md) | Break work into small checkable units verified sequentially. |
| [`/principle-subtract-before-you-add`](../principle-subtract-before-you-add/SKILL.md) | Remove dead weight first, then build on the simpler base. |
| [`/principle-test-behavior-not-implementation`](../principle-test-behavior-not-implementation/SKILL.md) | Assert observable user-facing behavior against literal expected values. |
| [`/principle-type-system-discipline`](../principle-type-system-discipline/SKILL.md) | Make illegal states unrepresentable and parse untrusted data at boundaries. |
| [`/recall`](../recall/SKILL.md) | Reconstruct recent working context from conversation history, live state, and shared records. |
| [`/reflect`](../reflect/SKILL.md) | Run three parallel review subagents over the active transcript to surface durable skill improvements. |
| [`/reframe`](../reframe/SKILL.md) | Teach the expert terminology for what you are building, borrow from neighboring fields, and rewrite your description with it. |
| [`/setup-pstack`](../setup-pstack/SKILL.md) | Check local `pstack-agy` setup, optional scripts, and Antigravity model settings. |
| [`/sharpen`](../sharpen/SKILL.md) | Make a task deeper, not bigger, then rewrite the prompt. |
| [`/show-me-your-work`](../show-me-your-work/SKILL.md) | Maintain a reviewable TSV decision log for long-running or unattended work. |
| [`/statechart`](../statechart/SKILL.md) | Model-check a TLA+ spec with TLC and render shortest bug paths as a Mermaid statechart. |
| [`/pstack-swarm`](../pstack-swarm/SKILL.md) | Fan out N parallel workers, drain them, and return one consolidated report (prefixed to avoid clashing with Antigravity's built-in `/swarm`). |
| [`/pstack-tdd`](../pstack-tdd/SKILL.md) | Targeted test-first workflow when requested or when a cheap local regression test fits (prefixed to avoid clashing with global `/tdd`). |
| [`/pstack-teach`](../pstack-teach/SKILL.md) | Combine `/how` and `/why` into one clear, plain explanation for a reader (prefixed to avoid clashing with global `/teach`). |
| [`/technical-writing`](../technical-writing/SKILL.md) | Layered technical writing standard for docs, RFCs, READMEs, PR descriptions, and commit messages. |
| [`/typescript-best-practices`](../typescript-best-practices/SKILL.md) | TypeScript best practices when reading or editing `.ts` / `.tsx` files. |
| [`/unslop`](../unslop/SKILL.md) | Cut AI writing tells from any prose surface. |
| [`/why`](../why/SKILL.md) | Investigate rationale, regressions, and tradeoffs across git history and connected MCP sources. |

## Close choices

- `how` explains behavior; `why` explains rationale; `pstack-teach` combines both for a reader.
- `recall` reconstructs recent conversations; `ketchup` catches up only this chat since the user's previous message.
- `arena` compares competing attempts at one task; `pstack-swarm` divides independent work; `interrogate` tries to break a change with executable evidence.
- App verification drives real behavior. Formal verification checks stated properties under explicit bounds. Keep both tied to the code.
- `correct` prevents repeated mistakes through architecture, types, checks, and docs. `reflect` proposes improvements to agent skills.

This port includes its own `deslop` and registers `poteto-agent` and `comment-sicko` as native Antigravity custom agents. It excludes `ketchup-video`, `make-bot-ui`, and Slack automation. Read [the runtime mapping](../../references/agy-runtime.md) for Antigravity tool mappings. Public links point to `https://github.com/chiewoscar/pstack-agy/blob/main/` followed by the package-relative path.

Reply with the direct answer and at most one example prompt unless the user asked for a complete map.
