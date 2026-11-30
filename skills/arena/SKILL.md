---
name: arena
description: "Use only when explicitly invoked or routed by another pstack skill. Spawn N parallel candidates at the same task, pick a base, graft the strongest parts of the losers into it. Use for /arena, 'arena this', 'throw it in the arena', or when one attempt at a non-trivial artifact would lock in the wrong shape."
---

Antigravity runtime: Read `../../references/agy-runtime.md` before following tool or agent steps. Host and user instructions take precedence.

# Arena

Fan out N parallel attempts at the same task. Read every candidate end to end. Pick the strongest as the base. Graft the best ideas from the others into it. Verify the synthesized result.

## Start

Open a checklist (`update_steps`) with one entry per phase before launching anything. The arena runs autonomously and the list keeps phases from silently disappearing.

1. Frame
2. Fan out
3. Cross-judge
4. Pick
5. Graft
6. Verify

## Phase A: Frame

The N candidates will receive the same prompt, so the prompt is the contract. Get it right before spawning anything.

1. State the artifact each candidate is producing.
2. Derive the rubric. State what success looks like for *this* task, then turn it into 3-6 concrete gradeable criteria. Concrete: `Adds a --dry-run flag that skips writes`. Vague: `code is correct`. The rubric is the picker's tool in Phase D; candidates only see the task.
3. Pick two or three candidates across distinct model families from `arena runners` in `~/.gemini/config/pstack-models.md`, or from `agy models` (default panel when available: `claude-opus-5-5-high`, `gemini-4-neon-xhigh`, and `claude-sonnet-5-5-high` or `gpt-oss-120b-medium`). Run each distinct-model seat via `agy -p --model <slug>` in its own isolated workspace/worktree (or via `swarm` with `model` inside `/swarm`, or a configured external CLI). If a slug is rejected or headless multi-model execution is unavailable, fall back to the nearest valid model from `agy models` or `invoke_subagent` (`Model: "inherit"`) with distinct design directions, keep at least two runners, and disclose the fallback.
4. Assign isolated workspaces. Give each candidate writer `Workspace: "share"` (or `"branch"`) in `invoke_subagent`, or a distinct scratch output directory. N candidates writing to the same path is shared mutable state and fails the **principle-separate-before-serializing-shared-state** skill test.
5. Choose the execution mode in `../../references/agy-runtime.md`: `invoke_subagent` with `Workspace: "share"` / `"branch"` for 2-3 candidates, or `run_workflow` when scripting larger multi-stage bakeoffs. Record the isolation mode used.

## Phase B: Fan out

Launch all N candidates in parallel in one turn, each with the same task and its own isolated workspace or output path. If workspace isolation is unavailable for a target, run candidates into distinct directories or serially rather than sharing a mutable tree.

The rationale is mandatory. Without it, the parent cannot tell whether a candidate's structure is principled or accidental, which makes Phase E grafting unreliable. Each rationale names the alternatives the candidate considered and what it rejected.

If a candidate fails to produce output, proceed with N-1 and note the dropout in the synthesis record.

## Phase C: Cross-judge

After candidates finish, spawn one read-only judge on a **different vendor's model** than the parent session, picked from `arena cross-judge pool` in `~/.gemini/config/pstack-models.md` or `agy models` (for example `claude-opus-5-5-high` when the parent runs Gemini, or `gemini-4-neon-xhigh` when the parent runs Claude). Run the judge with `agy -p --sandbox --model <slug>` (or `swarm` inside `/swarm`, or a configured external CLI). If no cross-vendor model is available in the environment, fall back to `invoke_subagent` (`TypeName: "research"`, `Model: "inherit"`) or score locally and state that the cross-vendor check did not run. The judge sees complete candidates by sanitized path label, never partial files. Review all candidates yourself before choosing.

## Phase D: Pick a base

Read every candidate end to end before picking. Skimming N candidates surfaces only the candidate whose surface looks most familiar.

Score each candidate against the rubric criterion by criterion, not on holistic feel. Compare against the cross-judge. Agreement on the base confirms the pick. Disagreement means one of you is biased or the rubric was ambiguous. Read both rationales before deciding.

Pick the base on which candidate a future maintainer can extend most easily without breaking invariants. Prefer the cleaner boundary or smaller surface area when two feel tied, per the Laziness Protocol.

Record the pick and the reason in a short synthesis note alongside the base artifact, including the cross-judge's verdict.

## Phase E: Graft

Walk each losing candidate once more and identify what is worth porting into the base. The signal is usually one or two things per candidate, not most of it.

Fold each graft in by hand, per the **principle-redesign-from-first-principles** skill. Don't paste mechanically. The result has to remain coherent under one mental model.

Record what was grafted, from which candidate, and what was rejected and why. The rejection notes are the highest-signal part of the record. Future readers learn from what you considered and dropped, not just what you kept.

When N candidates converge on the same shape, that is a strong agreement signal. Note the convergence in the record and ship the consensus shape. No graft is needed. When N candidates wildly diverge, Phase A was under-specified. Reframe and re-run rather than averaging the divergence.

## Phase F: Verify

The synthesized artifact has to hold up under the same scrutiny as any other output, per the **principle-prove-it-works** skill. The arena does not earn you a pass.

If verification surfaces a problem the arena did not catch, either Phase A was wrong (re-frame and re-run) or one candidate caught it and you missed the graft (go back to Phase E). Don't paper over.

## Outputs

One synthesized artifact. One short synthesis note alongside, naming the base, the grafts (with source candidate), the rejections, the dropouts if any, and the verification result.
