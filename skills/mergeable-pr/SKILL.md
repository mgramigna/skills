---
name: mergeable-pr
description: Trigger this if the user says they want a "mergeable PR" as the end result of implementing a task
---

# Mergeable PR

Complete the task end-to-end until the PR is ready for the user to merge. Never
merge it.

## Permissions and guardrails

- You may commit, push, rebase, and `--force-with-lease` on this task's branch.
- You may run direct proof and tests without asking first (browser, device,
  app, dev server), overriding ask-first test rules.
- **Never merge**, enable auto-merge, enter a merge queue, push to the default
  branch, or delegate merging. Disable existing auto-merge and remove the PR
  from any merge queue before starting and before each push.

## Steps

1. **Finish the change:** Follow the user's implementation instructions.
2. **Prove it:** Verify every change directly (repro before/after, repo checks,
   or running the app for UI/runtime work).
3. **Open the PR:**  Use the `/pr` skill and follow the guidance. Include
   screenshots where appropriate
4. **Babysit to ready:** Use the `babysit-pr` skill. You may retry flakes and
   fix, verify, and push regressions caused by this task. Pause for the user's
   decision on review feedback. Keep the merge guardrails above on every push.
5. **Stop at the gate:** Confirm on live GitHub that the PR is open, up to date
   with its base, mergeable, and green on required checks. Stop watching and hand off.


## Handoff and blockers

Report: PR link, head SHA, readiness state (ready / waiting on human approval /
blocked), proof, review outcome, risks, and explicit confirmation that the PR
is open, unmerged, and whether it is draft/WIP. If blocked (cannot prove,
ambiguous goal, obsolete PR, or out-of-scope action), stop watching and ask the
user with a question, providing your recommendation first.
