---
name: council
description: Run a multi-model adversarial code review with independent investigation, debate, and unanimous findings.
disable-model-invocation: true
---

# Council

Run only when the user explicitly requests a council. This is a review, not an implementation task. The coordinator manages independent reviewers and ballots; it is not an extra voter.

## 1. Agree on the run

Collect these inputs directly from the user. Ask for missing member selections before spawning agents. Never load a council config file or silently substitute models.

- Review request and relevant user requirements. With no target, use current staged, unstaged, and untracked changes. An empty working tree is not a request to review the last commit.
- Two to eight genuinely different models, with a unique member name and reasoning effort for each. If a model has no effort control, explain that and obtain the user's approval to use its fixed behavior. Different aliases for the same model do not provide independent membership.
- Optional debate limit and time budget. Defaults are three debate rounds after the independent review and twenty minutes overall. Allow one to six rounds and one to 120 minutes.

Discover the host's available models and reasoning options. Resolve the user's selections to exact model/provider IDs and supported effort values. If unavailable or ambiguous, ask the user; do not fall back. Explain that every selected provider can receive inspected code.

Before proceeding, establish that the host can start independent conversations on the selected models, inspect the requested files/revisions, collect complete responses, and send follow-ups. A text simulation of multiple reviewers in one conversation is not a council. Unsupported capabilities are blockers, not invitations to impersonate members.

## 2. Start a clean coordinator

Discover the host's available session and subagent tools. Start the coordinator in a fresh session/context window in the **same checkout/worktree as the working session**. It must see the same staged, unstaged, and untracked files without inheriting the implementation conversation. A history fork or a new checkout from HEAD does not meet these requirements.

Give it this skill and references, the user's request and requirements, member selections, run limits, and the original checkout's absolute path. Include resolved target information and a return link if available. Tell it that it is already the coordinator and must continue at step 3 rather than spawn another coordinator.

Return a session link or identifier so the user can follow the review. Use the host's own completion and cancellation mechanisms. If it cannot provide a fresh coordinator context in the same checkout, explain the limitation and ask the user how to proceed instead of silently coordinating in the working session.

## 3. Establish the review target

Read [the protocol](references/protocol.md) and [the reviewer brief](references/reviewer.md) completely before dispatching reviewers.

The coordinator and reviewers inspect read-only. Do not edit source, run tests/builds/linters, install dependencies, change refs, fetch, create worktrees, or commit. Creating agent conversations and sending review messages are allowed. Use repository-approved inspection tools.

For a mutable target, ask the user to pause edits, formatting, commits, and branch changes for the review. Capture a scope record with checkout path, repository identity, HEAD, target refs, and relevant file restrictions. For dirty changes, record a digest of staged and unstaged diffs and the paths and contents of relevant untracked files using read-only tools. Recheck it before debate rounds and final reporting. If that cannot be checked, state the limitation and obtain a stable target before proceeding. A digest detects changes; it does not freeze files or prove that no transient edit occurred.

For commits or branch/PR comparisons, pin full commit IDs and read source at those revisions rather than assuming local files match. Reviewers independently verify the requested target. If the scope is ambiguous, inaccessible, or changes during review, stop as incomplete rather than silently choosing another target. Do not build a snapshot as part of this read-only skill. Concurrent implementation requires a separately prepared, user-approved snapshot containing all scoped files, including dirty and untracked content.

## 4. Collect independent reviews

Start one fresh conversation per member, preferably in parallel, with the selected model and effort. Verify the actual selection where the host exposes it; a fallback model or changed effort is a blocker requiring user approval or a restart, not a setting to silently accept. Report any verification limit. Supply every member the same request, requirements, target record, and the full reviewer brief and submission format. Identify its member name and index.

Explicitly give reviewers access to the original checkout, not a new checkout from HEAD that loses dirty changes. Reviewers receive no implementation history, peer findings, or other members' artifacts. They may read trusted repository instructions and source as evidence, subject to the read-only review role.

Wait for a valid independent submission from every member before sharing any findings. Validate each against the protocol. Missing fields, truncated responses, or unavailable scope are not empty findings. Request a corrected submission if the original phase can still complete within budget; otherwise mark the entire run incomplete. Compare reviewed scopes and reconcile discrepancies before voting.

Assign candidate IDs and record exact claim revisions, member identities, scope records, submissions, and subsequent ballots in the coordinator conversation. Use session transcripts as the discussion journal. Do not export source-bearing artifacts without user approval.

## 5. Debate and tally

Follow the round rules in the protocol. Send the same pending candidates and previous-round responses to every member. Continue each member's own conversation so its investigation survives into rebuttals. If resumption is unavailable, a fresh conversation on that same selected model must receive the full member brief, its prior submissions, and the common round packet; disclose this fallback.

Collect every response before updating any candidate. Check all ballots and revisions explicitly. Accept only unanimous acceptance of the exact current revision, including its author's vote. The coordinator cannot repair missing votes by inference, merge different claims, or overrule disagreement. Preserve evidence and concise rationales, not requests for private chain-of-thought.

Stop when all candidates resolve or the round limit is reached. Check elapsed time between operations, and use host deadlines/cancellation where available. A hard background timeout is not guaranteed by a skill. On timeout, cancellation, member/model failure, missing valid submission, or inaccessible/changing scope, cancel outstanding council work where supported and mark the run incomplete. Never reduce membership mid-run to manufacture consensus.

## 6. Report

For a completed run, show:

- Accepted finding count and unresolved candidate count.
- Only unanimously accepted findings, ordered P0, P1, P2, with location, trigger, consequence, evidence, attempted falsification, and smallest suggested correction.
- Each member's actual model/effort, inspected scope, and limitations, including any unverified selection or context fallback.
- Links to the council/reviewer conversations or other available discussion record.

Exclude rejected and unresolved claim details from the findings. If the user requests a debrief, label those as discussion history, not confirmed bugs. With no accepted findings, say "No unanimously accepted findings. This is not a guarantee that the change is correct."

For an incomplete run, lead with "Council review incomplete", explain the blocker and inspected scope, and report no confirmed findings. Earlier provisional acceptance does not turn a failed council into a completed review.

This skill specifies behavior; it does not enforce a sandbox, model selection, JSON validation, or vote tallying in executable code. Disclose host limitations.
