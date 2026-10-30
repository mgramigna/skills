---
name: pr
description: Commit, push, and open a GitHub pull request for the current work. Use when the user asks to submit, open, or create a PR from local changes.
---

# Create a pull request

Choose the GitButler or vanilla Git workflow based on the repository and user instructions. Follow repository-specific version-control and verification requirements when they override this skill.

## Shared guidance

- Infer the PR's intent from the diff and conversation. Include only intended changes. Ask when ownership, branch placement, or scope is ambiguous, unrelated, risky, or may contain secrets.
- Use Conventional Commits for commit messages and PR titles: `type(scope): short imperative summary`.
- Follow repository verification requirements before committing (e.g. format/lint). Reuse other checks already run during implementation rather than repeating them solely for PR creation.
- Write the PR body using the guidance below. Omit file-by-file descriptions, commands run, routine check results, and implementation play-by-play.
- Include requested screenshots through a supported attachment workflow. Check installed CLI capabilities before choosing flags. Report limitations rather than inventing links or unsupported flags.
- Report the PR URL and branch name

## PR body

Write like the author explaining the change to a teammate. For an ordinary PR, aim for 100–200 words across these three sections. Go longer only when a consequential decision, rollout, or risk needs it.

- **Summary:** Use short paragraphs. State what changed, then why it matters now. Say "No behavior change" when verified. Name only the paths or symbols needed to understand the change. Include deferred work only when it explains the scope; promise a follow-up only if agreed.
- **Evidence:** A test file or screenshot can be enough. Use Before/After labels only for an actual comparison. Describe coverage only when it explains a non-obvious guarantee or gap.
- **Merge Danger:** Give Risk a level and a short reason, including rollback difficulty. Give Blast Radius a short area name, then one sentence naming the concrete failure a reviewer should watch for. Expand for destructive or hard-to-reverse changes.

Before submitting, cut repeated rationale, exhaustive symbol lists, and sentences that merely introduce the next sentence. Prefer "A mistake here would lock or unlock completed notes for the wrong users" to enumerating every affected permission.

Use this structure and level of detail. The example illustrates style, not facts to reuse:

```markdown
## Summary

Moves the edit, sign, addend, and bill visit permission rules into common/data/visitPermissions.

The four useCan*Visit hooks each had their own copy of the same role checks. They now call the shared functions. No behavior change.

The carry-forward mutation needs to check on the server who can edit visit documentation, using the same rule as useCanEditVisit on the frontend. This PR sets that up so the server check isn't another copy.

signVisit and the claims.ts submit check still have their own copies. I'll move those in a follow-up.

## Evidence

Unit tests in visitPermissions.test.ts.

## Merge Danger

**Risk:** Low. Refactor only, easy to revert.

**Blast Radius:** Visit permissions

A mistake here would lock or unlock completed notes for the wrong users.
```

## GitButler

A GitButler workspace can contain several applied branches and PRs. The checked-out workspace branch does not identify the intended PR.

1. Read the `but` skill. Inspect with `but diff` for selected dirty changes, or `but status` when branch and stack placement is needed. Use `but show <id>` or `but diff <branch-id>` to inspect existing work.
2. Select this session's intended branch and any dependencies. Use a dedicated `<name>/<short-description>` branch, or the branch the user requested. Follow the `but` skill to stack dependent work with `but move`.
3. After required verification, commit relevant files or hunks with `but commit -b <branch> -m "type(scope): summary" <id> <id>`. Follow the `but` skill for amendments to unpublished commits.
4. Write a temporary Markdown file whose first line is the PR title, followed by a blank line and the body.
5. Run `but pr new <branch-name> -F <tmp-file>`. This pushes the branch and its ancestors, chooses the correct base, and maintains stack metadata. No separate push is needed. Follow the `but` skill if forge authentication is missing.
6. For an existing PR, push changes with `but push <branch-name>`. Use its explicit number or URL with `gh pr view` and `gh pr edit`. Preserve GitButler's stack footers when editing descriptions. Resolve dependency placement before changing a stacked PR's base.

For screenshots, create the PR with `but pr new` first, then use `gh pr edit <number-or-url>` to attach them. Check the installed `gh` attachment flags and preserve GitButler's stack footers when editing the body.

## Vanilla Git

1. Determine the default branch with `gh repo view --json defaultBranchRef --jq '.defaultBranchRef.name'`. Use it as the PR base unless the user names another base.
2. Inspect `git status --short --branch`, unstaged and staged diffs, and `<base>...HEAD` for existing commits. Resolve the correct local or remote base ref if needed.
3. Identify the target branch with `git branch --show-current`. If HEAD is detached or the current branch is protected, create a descriptive feature branch before committing.
4. After required verification, stage only relevant files or hunks and create a Conventional Commit. Keep unrelated changes out.
5. Push with `git push -u origin <branch>` when it has no upstream, otherwise use `git push`.
6. Write the body to a temporary Markdown file and create the PR explicitly:

```bash
gh pr create \
  --base <base> \
  --head <branch> \
  --title '<conventional title>' \
  --body-file <tmp-file>
```

For an existing PR, use its explicit number or URL with `gh pr view` and `gh pr edit`. If the repository uses another stack manager, follow that manager's workflow instead of creating dependent PRs with plain `gh pr create`.
