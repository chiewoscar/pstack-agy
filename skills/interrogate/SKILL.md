---
name: interrogate
description: "Use only when explicitly invoked or routed by another pstack skill. Use for \"interrogate\", \"adversarial review\", \"multi-model review\", \"challenge this\", \"stress test this code\", \"find blind spots\", or \"tear this apart\". Multiple reviewers challenge changes from independent angles."
---

Antigravity runtime: Read `../../references/agy-runtime.md` before following tool or agent steps. Host and user instructions take precedence.

# Interrogate

Spawn up to three independent reviewers across distinct model families (plus distinct adversarial lenses) to challenge the change. Give each the same intent, diff, and rubric plus its assigned lens. Read `~/.gemini/config/pstack-models.md` (`interrogate reviewers`) if present, or use available models from `agy models` (for example `claude-opus-5-5-high`, `gemini-4-neon-xhigh`, and `claude-sonnet-5-5-high` or `gpt-oss-120b-medium`), plus any configured external agent CLI. Agreement raises confidence only after each finding is verified against the code; lone findings still deserve scrutiny.

The deliverable is a synthesized verdict. Do NOT auto-apply changes.

## Step 1, Determine Scope

Identify what to review from context:

- If the user points at specific files or a diff, use that
- If on a feature branch, run `git diff main...HEAD` (or the appropriate base branch) for the full changeset
- If the user's message references recent work, gather the relevant files

Package the diff (or file contents) plus any surrounding context files the reviewers need to understand the code. Keep the packaged diff focused on changed source files (`git diff HEAD -- src bridge ...`); for large new test suites or scratch probes (>50KB), pass file paths rather than inlining them in the diff bundle so `high`/`xhigh` reviewers are not bogged down reading redundant test boilerplate.

## Step 2, State the Intent

Before spawning reviewers, state the intent explicitly. What is this code trying to accomplish? Derive this from:

- The user's message
- Commit messages
- PR description if one exists
- The code itself

Write one clear paragraph. Reviewers challenge whether the work achieves the intent well, not whether the intent itself is correct. If you're unsure about the intent, ask the user before proceeding.

## Step 3, Spawn Reviewers

Spawn up to three read-only reviewers in parallel across different model families per `../../references/agy-runtime.md`:
- Read `interrogate reviewers` from `~/.gemini/config/pstack-models.md` if present; otherwise pick up to three distinct models from `agy models` (default panel when available: `claude-opus-5-5-high`, `gemini-4-neon-xhigh`, and `claude-sonnet-5-5-high` or `gpt-oss-120b-medium`).
- Run each distinct-model reviewer in parallel via `agy --sandbox --disable-slash-commands --print-timeout 0 --model <slug> -p="$(cat prompt.txt)"` (keep `--sandbox` before `-p=...`, and pass `--print-timeout 0` for `high`/`xhigh` models so slow deep reasoning is never aborted mid-turn with empty buffered stdout), or `swarm` with `model` inside an active `/swarm`, or a configured external CLI such as `claude -p`.
- If `agy --sandbox -p=...` or cross-model slugs are unavailable in the current environment, fall back to parallel read-only `invoke_subagent` calls (`TypeName: "research"`, `Model: "inherit"`) with distinct lenses and disclose clearly that multi-model diversity did not run. If delegation is unavailable, apply the lenses serially and disclose that limit.

Read `references/reviewer-prompt.md` and fill in the template with:
1. The stated intent
2. The diff or file contents
3. The review rubric from `references/rubric.md`
4. The code-quality lens from `references/code-quality-review.md`

Give every reviewer the filled core template and a distinct lens. Each still applies the code-quality rubric.

Each reviewer produces structured findings as described in the prompt template.

## Verify the findings

To execute repros or failing tests without mutating the user's working tree, use isolated subagents (`Workspace: "share"` or `"branch"`) or a dedicated scratch path. Ask each adversary to break the change with a failing test, repro script, command, or prototype against the real code. Each finding reports the exact command, observed output, and expected behavior. Re-run the command before calling the finding verified, and merge findings that share a root cause. Include uncommitted changes in the verification copy so reviewers test the actual scope.

A concern that cannot be executed locally stays explicitly unverified, with the missing evidence and practical consequence. It cannot become a verified blocker through reviewer agreement alone. Do not auto-apply fixes. An inconclusive run is not a pass. For a plan, a bounded prototype can test the premise.

## Step 4, Synthesize

As results come back, build a unified picture:

1. **Parse all findings** from the reviewers
2. **Identify consensus**. Findings raised by 2+ independent reviewers are worth checking first, but shared prompts or evidence can produce the same mistake.
3. **Identify single-reviewer findings**. Still worth reading, but weight accordingly.
4. **Deduplicate**. Different reviewers may describe the same issue differently. Merge these and note which reviewers/models raised it.
5. **Note disagreements**. If one reviewer flags something and another explicitly says the opposite, that's useful context for the verdict.

## Step 5, Lead Judgment

You are the lead reviewer, a pragmatic senior engineer, not a neutral aggregator.

Read `references/lead-judgment.md` for the full framework. Reviewers only see a slice of the codebase. You have the full context (the goal, the constraints, the timeline, which tradeoffs were already considered). Use that context aggressively.

Categorize every finding using these buckets:

- **Act on**. Real issues affecting correctness, security, or maintainability given the actual goals. These would block a real PR.
- **Consider**. Legitimate points, but you're not sure they outweigh the cost of addressing them right now. Worth the user's attention.
- **Noted**. Technically valid but not actionable. Context-dependent, premature optimization, or low-impact given the current stage.
- **Dismissed**. Wrong, nitpicky, or missing context. Brief explanation why.

For each finding, include:
- Which reviewer(s) raised it, and their model/lens when known
- The category (act on / consider / noted / dismissed)
- A one-line rationale for the categorization

## Output Format

Present the verdict in this structure:

### Intent
> [The stated intent paragraph from Step 2]

### Reviewers
- Reviewer [label]: [lens / model], [N findings] (one bullet per reviewer)

### Act On
[Findings that should be addressed. For each: description, which reviewers raised it, why it matters.]

### Consider
[Findings worth thinking about. For each: description, which reviewers raised it, tradeoff involved.]

### Noted
[Valid but low-priority. Brief list.]

### Dismissed
[Rejected findings with brief rationale. This shows the user what was filtered out and why, so they can override your judgment if they disagree.]

### Agreement Map
[Where did reviewers agree, where did they diverge, and what does the pattern of agreement/disagreement tell us?]
