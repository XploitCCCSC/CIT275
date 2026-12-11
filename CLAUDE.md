# CLAUDE.md: CIT 275 operating rules

## 1. Who and how
- The user is the **AI governor** for CIT 275. Claude is the **augmented partner**.
- Coach on every command you run: what it does and what each switch means.
- **Ask first** before anything that changes the repo, creates or changes AWS resources, costs money, or can't be undone.

## 2. Deadline
- **Friday, Dec 11, 2026, 11:59 PM Pacific.**
- Sprint through weeks 3 to 8, in order.
- Each week's **lab PDF is the source of truth**. If it conflicts with a guide or with memory, the PDF wins.

## 3. Rules
- Never delete anything or rewrite history in this **public** repo. No force-push, no rebase of pushed commits, no `git reset --hard`.
- Run the secret scan before every commit. The pre-commit hook is in `week3/ai-work/hooks/`; copy it into `.git/hooks/`.
- Never write API keys, PATs, tokens, PII, the Windows username or full paths into files, evidence or prompts. Use relative paths.
- Never write an unverified value. Use "not exposed" or "unknown" instead.
- Every week's `ai-work/` has an AIBOM, aligned to the G7 *SBOM for AI: Minimum Elements* in `References/`. Use its seven clusters and its exact element names.
- No commit or push without the user's approval.

## 4. Layout
```
weekN/ai-work/
  AIBOM.md          AI tools, models, versions, and what they touched (G7 clusters)
  aibom.cdx.json    machine-readable copy (CycloneDX 1.6, validated)
  README.md         how to reproduce the work, plus the AI disclosure
  cost-log.md       time and token cost per lab
  scans/            secret-scan result per commit
  hooks/            tracked source of the pre-commit and post-commit hooks
  labN-<name>/      e.g. lab1-aws-managed-ai-services/
    prompts/        cleansed prompts
    outputs/        raw AI output, left untouched
    evidence/       cleaned screenshots and logs
```

## 5. Done and next
*Update this section at the end of each task.*

**Status 2026-12-11:**
- Done:
  - `week3/ai-work/` set up, with folders for Lab 1 (AWS Managed AI Services) and Lab 2 (SageMaker Workflow: Build and Train).
  - Pre-commit and post-commit hooks installed and tested: 13 cases run (12 of 12 secret/path cases blocked, 1 of 1 clean case passed). The hook has 13 regex rules plus the username check; 4 rules have no test yet: AWS secret key / session token, Slack token, JSON Web Token, UNC network path.
  - AIBOM aligned to the G7 clusters.
  - `aibom.cdx.json` validates against CycloneDX 1.6.
  - Week 3 `ai-work/` and this file committed locally to `main` (not pushed).
- Next:
  1. The user approves the push of the week 3 commit.
  2. Run Lab 1 (Rekognition) and Lab 2 (SageMaker XGBoost), then fill in the "pending lab run" values and `cost-log.md`.
  3. Add hook tests for the 4 untested rules and rerun the test log.
  4. Week 4 `ai-work/`.
