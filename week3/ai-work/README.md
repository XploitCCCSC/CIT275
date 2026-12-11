# Week 3 – AI work folder

This folder holds every AI-assisted part of Week 3, kept separate from the course PDFs in
`week3/`. Another student should be able to repeat the work from this file alone.

Week 3 has two graded labs (from the Part 1 and Part 2 Overview pages):

| Folder | Graded lab | Academy activity it uses |
|--------|-----------|--------------------------|
| `lab1-aws-managed-ai-services/` | Week 3 Lab 1 – AWS Managed AI Services | MLF Module 5 Guided Lab: Facial Recognition |
| `lab2-sagemaker-workflow-build-and-train/` | Week 3 Lab 2 – SageMaker Workflow: Build and Train | MLF Lab 3.3 Encoding Categorical Data, then MLF Lab 3.4 Training a model |

## Folder layout

```
ai-work/
  AIBOM.md        every AI tool/model/version used and what it touched (G7 SBOM-for-AI clusters)
  aibom.cdx.json  machine-readable copy of AIBOM.md (CycloneDX 1.6, schema-validated)
  README.md       this file
  cost-log.md     time and token/credit cost per lab
  .gitignore      keeps private artifacts (model file, pending scan) out of git
  hooks/          source of the pre-commit secret scan (copied into .git/hooks)
  scans/          one secret-scan report per commit (written by the hooks)
  lab*/prompts/   exact prompts sent to an AI tool, one file per prompt
  lab*/outputs/   AI output exactly as received; never edit these files
  lab*/evidence/  cleaned (redacted) screenshots and logs used in the submission
```

**Rule for `outputs/` vs `evidence/`:** `outputs/` is the raw record and stays untouched.
Anything cropped, redacted, or annotated goes in `evidence/`. Name each pair the same
(`01-…`), so a prompt, its output, and the evidence built from it line up.

## Reproduce the work

### 0. One-time setup: the secret scan
Requires Git for Windows (any recent version; tested with 2.56). Nothing else is installed.
From the repo root in PowerShell:

```powershell
Copy-Item week3\ai-work\hooks\pre-commit  .git\hooks\pre-commit
Copy-Item week3\ai-work\hooks\post-commit .git\hooks\post-commit
```

From then on, every `git commit` scans the staged changes first. If it finds an API key,
token, your Windows username, or a full file path, the commit is **blocked** and the
report shows `file:line  rule` (the matched text itself is never printed). Each scan result
is saved in `scans/`. Screenshots and other binary files cannot be text-scanned; the report
lists them, so check them by eye before committing.

### 1. Lab 1 – AWS Managed AI Services
1. In AWS Academy, open *Machine Learning Foundations → Module 5 Guided Lab: Facial Recognition*.
   Choose **Start Lab** once, and use only its temporary account in **us-east-1**.
2. Use only the images Academy supplies. Never upload photos of real people.
3. Save the actual service response (labels and confidence) **before** End Lab.
4. Write down your own visual labels for the same image (the *human baseline*) and compare them in one table.
5. Write a 150–250 word recommendation (managed / local / hybrid), covering privacy, permissions, cost, and cleanup.
6. **End Lab → Yes**. Record the cleanup result.
7. Fallback if Academy is blocked: follow the lab page's "If you get stuck" path. Never invent a confidence score.

Deliverables: `week03_lab1_evidence.pdf` (or `.docx`) and one redacted result screenshot.

### 2. Lab 2 – SageMaker Workflow: Build and Train
1. **Lab 3.3:** Start that lab, open JupyterLab → `en_us/3_3-machinelearning.ipynb` (kernel
   `conda_python3`), run the original cells in order, then add the missing/unexpected-value
   check cell from the assignment page. Record the output and any `FutureWarning`. Download
   the notebook, then End Lab.
2. **Lab 3.4 (separate lab and account):** Open `en_us/3_4-machinelearning.ipynb`. First run the
   version-check cell from the assignment page. Apply the package repair only if it shows
   Python 3.10 + SageMaker 2.189.0 and a package is missing.
3. Run the training cell **once** (`c275-xgboost`, 1 × `ml.m5.4xlarge`, `max_run=300`, 42 rounds).
   Do **not** deploy and do not use Run All.
4. Record: score name (e.g. validation AUC; this is not accuracy), the data group the score used,
   start/end time, artifact S3 path, and SHA256.
5. Download `c275_mlf34_model.tar.gz` and check it locally:
   `Get-FileHash .\c275_mlf34_model.tar.gz -Algorithm SHA256`. It must match the notebook's value.
   (The model file is git-ignored; keep it privately.)
6. **End Lab → Yes**. Record the cleanup result.

Deliverables: `week03_lab2_evidence.pdf` (or `.docx`) with the encoding example, training-result
screenshot, reproducibility table, score name/data group, artifact path, matching checksum,
cleanup, and a 150–250 word result + limitation.

## AI disclosure

- **Tool and model:** Claude Code 2.1.345 running `claude-opus-5-5` (Anthropic), and Claude Duet
  (assistant and orchestrator used to plan Week 3; model and version unknown). Full list in `AIBOM.md`.
- **What AI did:** read the Week 3 assignment PDFs to identify the labs, created this folder
  structure and its documentation, and wrote and tested the pre-commit secret-scan hook.
- **What AI did not do:** run any AWS lab, produce any service response, score, or checksum,
  or write the graded recommendation or reflection text. Those come from my own lab runs.
- **Data shared with the AI vendor:** the text of the Week 3 course PDFs listed in `AIBOM.md`
  and command output from this repo. No credentials, personal photos, or lab datasets.
- **Verification:** I check every AI-written file before committing it. Raw AI output is
  kept unchanged in `outputs/` so a reviewer can compare it with what I submitted.
