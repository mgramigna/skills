# Council protocol

The coordinator reads this file before dispatch. Include the submission format and phase-specific rules in each member's task. Reviewers must return complete structured submissions, not just narrative verdicts. Use native structured output when supported; otherwise require a single JSON object and check its contents explicitly.

## Submission format

Every submission has exactly these fields:

```json
{
  "reviewedScope": "Repository, checkout or source revisions, comparison base/head, and inspected file restrictions",
  "scopeStatus": "complete",
  "findings": [],
  "ballots": [],
  "revisions": [],
  "limitations": []
}
```

- `scopeStatus` is `complete` or `unavailable`. Complete means the requested target was resolved and inspected, not that the code is correct. Ambiguous, inaccessible, or changing targets are unavailable.
- `findings` contains zero to twenty finding objects during independent review only.
- `ballots` contains one ballot per pending candidate during debate only.
- `revisions` contains permitted author revisions during debate only.
- `limitations` contains concrete inspection gaps. Empty arrays are valid; missing fields are not.

A finding has exactly these nonempty string fields:

```json
{
  "title": "Short description of the behavioral failure",
  "severity": "P1",
  "location": "path/to/file.ts:42-48 at the reviewed revision",
  "trigger": "Reachable input or operational condition",
  "consequence": "Observable incorrect behavior",
  "evidence": "Source, callers, constraints, and relevant tests supporting the claim",
  "falsification": "Guards and contrary explanations checked, and why they do not prevent it",
  "fix": "Smallest correction restoring intended behavior"
}
```

Severity is `P0`, `P1`, or `P2`. All evidence must concern the inspected scope. Do not include secrets or private reasoning traces.

## Independent phase

Each member independently resolves and investigates the same user request. It submits scope, findings, and limitations, with empty `ballots` and `revisions`.

Wait for all members, then assign findings stable IDs `m1-f1`, `m1-f2`, `m2-f1`, and so on. Member numbering follows the agreed roster, not response arrival order. Each candidate starts with its author, finding, `revision: 1`, and `status: pending`.

Check all members inspected the same requested target. Reconcile a mistaken or different scope through further inspection before debate. If that cannot be done within budget, the run is incomplete. Similar findings remain separate candidates. Do not manufacture a merged claim with no exact ballot history.

If all complete independent reviews contain no findings, finish successfully without debate.

## Debate packet and submissions

For each round, send every member the identical packet:

- Round number and maximum rounds.
- Every pending candidate's ID, author, exact finding, and current revision.
- Previous-round submissions with evidence, objections, scopes, and limitations. In round one, include independent reviewed scopes and limitations alongside the candidate list.
- Instructions to investigate objections, reconcile scope differences, and vote on every pending candidate, including their own.

A ballot has exactly these fields:

```json
{
  "id": "m1-f1",
  "revision": 1,
  "verdict": "accept",
  "reason": "Specific evidence and checked guards supporting this vote"
}
```

`verdict` is `accept`, `reject`, or `insufficient_evidence`.

- Accept endorses the exact trigger, consequence, evidence, and minimal correction as reachable and worth fixing.
- Reject explains evidence disproving the claim or its practical relevance.
- Insufficient evidence records what prevents a decision. It is not acceptance or rejection.

Each response has empty `findings`, current scope and limitations, and exactly one ballot per pending candidate. Unknown IDs, duplicate or missing ballots, and stale revision numbers are invalid. Request correction before tallying. Missing evidence must not be guessed from a member's prose.

## Revisions

Before the final debate round, a member may correct or narrow only its own pending finding, preserving the same underlying issue:

```json
{
  "id": "m1-f1",
  "finding": {
    "title": "Narrowed claim",
    "severity": "P2",
    "location": "path/to/file.ts:42",
    "trigger": "Corrected reachable trigger",
    "consequence": "Specific failure",
    "evidence": "Updated evidence",
    "falsification": "Updated checks",
    "fix": "Minimal correction"
  }
}
```

Validate authorship, pending status, and at most one revision per candidate per round. Unrelated new findings are outside this debate; suggest a separate review rather than reusing an ID.

A revision takes precedence over every ballot for that candidate in that round. Increment the revision number, keep it pending, discard all votes on its previous text, and obtain fresh votes from everyone in a later round. Even the author's current accept ballot cannot approve its revised claim. Revisions must be empty in the final round so changed claims cannot bypass a fresh vote.

## Tally and completion

Only tally after all members submit valid responses for the same packet. For each unrevised pending candidate:

| Current-round votes from all members | Result |
|---|---|
| All accept | Accepted |
| All reject | Rejected |
| Anything else | Pending |

Tally each round independently; do not accumulate stale votes across rounds. Accepted and rejected candidates leave subsequent packets. A substantive correction to an already resolved claim requires a new review, not silent report editing.

Stop when no candidates remain pending or the round limit is reached. Remaining pending candidates are unresolved and excluded from findings. This is a completed review with disagreement, not a missing-submission failure. Any missing member, failed model, invalid uncorrected response, unavailable scope, cancellation, or time-budget exhaustion makes the whole run incomplete. Report no confirmed findings from an incomplete run.
