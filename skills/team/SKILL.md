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

When the user asks to launch a team or requests a coordinator, start one coordinator in a separate top-level agent session, even for smoke tests. The launcher must start it in the chosen checkout, return control to this conversation immediately, and give you a link or ID you can use to retrieve its report. The coordinator must be able to start its own workers.

Use the launcher the user requested. Otherwise, prefer a native tool that opens a new agent thread or session and meets those requirements. If none qualifies, check whether this terminal is managed by a session manager. Use its documented launcher to open a new tab with a full agent session without taking focus. Check tool descriptions, installed skills, or CLI help for the exact commands. If the requested launcher is unavailable or no launcher qualifies, explain what's missing and ask before changing the launch plan.

Give the coordinator the [coordinator instructions](references/coordinator.md), the worker brief, and the resolved job brief. Include the user's authorization and limits. Pass the instructions inline if the coordinator cannot read these files. The coordinator starts the workers, collects their results, and returns the final report.

Once the coordinator starts, return the job label, coordinator link or ID, and checkout path. Include the branch for a new worktree. Keep the handle and the details needed to retrieve the report. End the launch turn without waiting for results.

## Collect an existing job

Use the coordinator's original handle. If the launcher can deliver results back to this conversation, request one final report. Otherwise have the coordinator leave its report in its own session and collect it when the user asks. Distinguish running, verified, and blocked work. If the handle is gone, point to the saved thread if available and say what you cannot verify. A status request is not permission to relaunch.
