# AGENTS.md — TerraForge Studios

## Mandatory repository synchronization

- At the beginning of every task, before planning or editing, Codex MUST check the repository and working tree with `git status`, then run `git pull origin main` from the repository root to synchronize with GitHub.
- Read the updated root AGENTS.md after the pull and follow its latest instructions.
- If the working tree has uncommitted changes that could conflict, the current branch is not main, or the pull fails, stop and report the blocker. Do not discard changes, force a reset, or merge unrelated branches without Augustine's approval.

## Mandatory webpage verification

1. After every change, the agent MUST check the affected webpage three separate times in a browser. Reload or reopen the page for each check and verify that the intended functionality works, the page renders correctly, and there are no relevant browser console errors.
2. If any one check fails, inspect the relevant source code, diagnose the problem, and fix it before continuing.
3. After a fix, restart the verification process from check one. All three consecutive checks must pass before the change can be declared complete.
4. Report the results of all three checks. Never claim a check passed if it was not performed.
5. If no webpage is available or browser access is unavailable, report the blocker explicitly. Documentation-only changes do not require inventing or deploying a webpage to test.

## General development rules

- Augustine is the project owner. Follow his approved design decisions.
- Inspect existing code before editing. Preserve working functionality and avoid unnecessary rewrites.
- Keep changes focused, understandable, and maintainable.
- Never commit secrets or credentials.
- Report changes, tests, and unresolved problems accurately.
