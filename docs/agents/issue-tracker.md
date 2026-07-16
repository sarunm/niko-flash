# Issue tracker: GitHub

Repository: `https://github.com/sarunm/niko-flash`

Issues and specs for this repo live as GitHub issues. Use the `gh` CLI for all operations and target `sarunm/niko-flash` explicitly when the local remote is unavailable.

## Conventions

- **Create an issue**: `gh issue create --title "..." --body "..."`
- **Read an issue**: `gh issue view <number> --comments`, including labels
- **List issues**: `gh issue list --state open` with appropriate label and JSON filters
- **Comment on an issue**: `gh issue comment <number> --body "..."`
- **Apply or remove labels**: `gh issue edit <number> --add-label "..."` or `--remove-label "..."`
- **Close an issue**: `gh issue close <number> --comment "..."`

Infer the repository from `git remote -v` when possible. Pull requests are not treated as an incoming request or triage surface.

## Publishing and fetching

When a skill says "publish to the issue tracker", create a GitHub issue in `sarunm/niko-flash`.

When a skill says "fetch the relevant ticket", run `gh issue view <number> --comments` and include labels.

## Blocking relationships

Use GitHub native issue dependencies when they are available. Otherwise, add a `Blocked by: #<number>, #<number>` line near the top of the dependent issue body. A ticket is unblocked only when every blocker is closed.

## Wayfinding operations

- **Map**: one issue labelled `wayfinder:map`, containing Notes, Decisions-so-far, and Fog
- **Child ticket**: an issue linked as a sub-issue when available, otherwise listed in the map and containing `Part of #<map>`
- **Type labels**: `wayfinder:research`, `wayfinder:prototype`, `wayfinder:grilling`, or `wayfinder:task`
- **Frontier**: open child issues that have no open blocker and no assignee, in map order
- **Claim**: assign the issue to the current developer before work begins
- **Resolve**: comment with the result, close the issue, and add a context pointer to the map
