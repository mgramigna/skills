---
name: team
description: Use when the user asks to run a team, delegate a task to agents, set team defaults, or check on delegated work.
---

# Team

Distinguish setup, launch, and status. "Use a separate reviewer on my team" sets a default for this conversation. "Delegate the parser fix to the team" starts a job. "How's the parser fix going?" checks that same job. A mention of a team, or a request to plan a split, does not authorize launching agents.

## Brief the team

Capture the outcome, what would count as done, relevant decisions from this conversation, permitted edits, and any worker, time, or cost limits. Ask only about gaps that change the assignment. A request for one agent means one agent: give it [the worker brief](references/worker.md) and verify its result yourself.

For a team, resolve these choices once per job. The user's instructions for this job override their conversation defaults.

- **Workspace.** Use the actual current checkout, including local edits. If work would overwrite someone else's changes, ask first. If the user wants a new worktree, establish the committed base and create one worktree for the job. Ask if required changes exist only in the original checkout. Verify the destination and pass its absolute path to every participant.
- **Models.** Unless the user chose otherwise, use the main conversation's model for the coordinator and workers, and the worker model for a separate reviewer. Pass concrete selections where supported. If a requested model, reasoning setting, or execution mode is unavailable, ask rather than substituting.
- **Review.** Include one fresh reviewer if the user requested one for the job or enabled separate review in their team defaults. Otherwise the coordinator verifies the result without spawning a reviewer. Count the coordinator and reviewer against any total agent limit.

## Launch and return

When the user asks to launch a team or specifies an orchestrator for a delegation, run the coordinator in the background, including for smoke tests. Start one coordinator in its own top-level thread or session with access to the chosen workspace. In T3 Code, use `t3_thread_launch`. Reserve subagents for the coordinator's workers and any requested reviewer.

Give the coordinator the [coordinator instructions](references/coordinator.md), the worker brief, and the resolved job brief. Include the user's authorization and limits. Pass the instructions inline if the coordinator cannot read these files. The coordinator starts the workers, collects their results, and returns the final report.

Once the coordinator starts, return the job label, coordinator link or ID, and checkout path. Include the branch for a new worktree. End the launch turn there so the main session stays free while the coordinator runs. If the host lacks nested agents or background execution, explain the limit and get agreement before switching to coordination in the main session.

## Collect an existing job

Use the coordinator's original handle. If the host delivers completions, request one final report; otherwise collect it when the user asks. Distinguish running, verified, and blocked work. If the handle is gone, point to the saved thread if available and say what you cannot verify. A status request is not permission to relaunch.
