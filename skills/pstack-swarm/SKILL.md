---
name: pstack-swarm
description: "Use only when explicitly invoked or routed by another pstack skill. Fan out N parallel workers, drain them, and return one report. Use for /pstack-swarm, 'pstack swarm', or parallel coverage, races, gauntlets, and exploration (renamed from swarm to avoid clashing with Antigravity's built-in /swarm)."
---

Antigravity runtime: Read `../../references/agy-runtime.md` before following tool or agent steps. Host and user instructions take precedence.

# Swarm

Fan out bounded independent workers in Antigravity. They may cover separate slices, race the same brief, or mix both. The parent waits, aggregates, and returns one report.

> **Built-in `/swarm` note:** Antigravity ships a native `/swarm` message-board plugin. Only call the `swarm` tool when already inside an active `/swarm` session or when explicitly directed by that workflow. Otherwise, execute this skill's fan-out using `invoke_subagent` or `run_workflow`.

## Start

Open a checklist (`update_steps`) with one entry per phase before launching anything.

1. Frame
2. Fan out
3. Aggregate
4. Report

## Phase A: Frame

1. State the done predicate and the artifact or report the fan-out must return.
2. Choose the shape. Partition into slices, race N workers on identical briefs, or mix both. For a race or mixed shape, declare `first pass`, `rank all`, or `best-of` before spawning.
3. Set N from the user or derive it from the shape.
4. **Model policy:** Default to Antigravity's active session model (`Model: "inherit"` on `invoke_subagent`) for routine slice fan-outs, or native tiers (`pro`, `flash`, `flash_lite`) when budgeting. For a **model race** or cross-model comparison, assign each arm its explicit model from `agy models` (or `~/.gemini/config/pstack-models.md`) using `agy -p --model <slug>` (or `swarm` with `model` inside an active `/swarm`, or a configured external CLI), and name each arm's model up front.
5. Give each writer its own isolated workspace (`Workspace: "share"` or `"branch"` in `invoke_subagent`, or a distinct scratch output directory). Never let parallel writers mutate the same files in `Workspace: "inherit"`.
6. Choose the execution mode from `../../references/agy-runtime.md`:
   - `invoke_subagent` with `TypeName: "research"` for enforced read-only parallel coverage/review.
   - `invoke_subagent` with `TypeName: "self"` (or a custom `define_subagent`) and `Workspace: "share"` or `"branch"` for parallel writers.
   - `run_workflow` (after reading the built-in `run-workflow` skill) when fanning out across many slices or multi-stage pipelines in Python.
   - State the selected isolation level in the report.

## Phase B: Fan out

Launch all independent workers in parallel (do not spawn one per turn, and do not poll in a loop — reactive wakeup notifies you as subagents finish).

Every brief stands alone. Include the goal, scope, exact slice or race arm, how to verify, and what to report. Reports use `PASS`, `ISSUES`, or `BLOCKED` with evidence.

If a worker drops out or fails, proceed with N-1 and note it explicitly.

## Phase C: Aggregate

Read the terminal results. For coverage, every required slice needs a result. For a race, apply the selection rule declared up front (`first pass`, `rank all`, or `best-of`). Inspect every returned diff before integrating anything. Do not paste raw worker dumps.

Keep a compact result table, one-line evidenced issues, and explicit gaps or dropouts.

## Phase D: Report

Return one consolidated in-chat report with the table, issue one-liners, gaps or dropouts, and the race rule when used.
