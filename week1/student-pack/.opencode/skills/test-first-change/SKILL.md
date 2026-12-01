---
name: test-first-change
description: Make one small Python change with a failing test first, then run the narrow test and full suite.
license: CC-BY-4.0
compatibility: opencode
---

## Purpose

Use this skill for a small change to this teaching project.

## Workflow

1. Restate the requested behavior in one sentence.
2. Read the smallest relevant source and test files.
3. Propose one narrow test. Do not edit until the user approves the plan.
4. Add the test and run only that test. Confirm it fails for the expected reason.
5. Make the smallest source change that can pass the test.
6. Run the narrow test, then `python -m pytest -q`.
7. Report the changed files, test evidence, and one remaining limitation.

Do not read `.env`, credential stores, browser data, or files outside this project.
Do not install packages, make network requests, or use destructive commands.
