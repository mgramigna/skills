# Agent skills

```sh
npx skills add mgramigna/skills
```

| Skill | What it does |
| --- | --- |
| [council](skills/council/SKILL.md) | Has multiple models review code independently, debate findings, and report only what they agree on. |
| [leaving-pr-comments](skills/leaving-pr-comments/SKILL.md) | Asks before posting GitHub comments and labels them as AI-written. |
| [mergeable-pr](skills/mergeable-pr/SKILL.md) | Verifies the change, opens a PR with [pr](skills/pr/SKILL.md), and monitors CI without merging. |
| [playwright-screenshot](skills/playwright-screenshot/SKILL.md) | Captures and checks screenshots using the project's Playwright setup and fixtures. |
| [pr](skills/pr/SKILL.md) | Commits, pushes, and opens a GitHub PR using Git and `gh` or GitButler and its `but` skill. |
| [reference-repos](skills/reference-repos/SKILL.md) | Checks upstream source and tests for the dependency version in your lockfile. |
| [team](skills/team/SKILL.md) | Delegates work to other agents and tracks their progress. |

## License and credits

[MIT](LICENSE). I adapted `council`, `mergeable-pr`, and `leaving-pr-comments` from Theo Browne's [t3dotgg/tstack](https://github.com/t3dotgg/tstack).
