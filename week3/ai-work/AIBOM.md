# AI Bill of Materials (AIBOM) – Week 3

Structured to the G7 **"Software Bill of Materials for AI – Minimum Elements"** (BSI, ACN, ANSSI, CSE,
CISA, NCSC, NCO; G7 France 2026). Section and element names below are the document's exact names.
Machine-readable copy: [`aibom.cdx.json`](aibom.cdx.json) (CycloneDX 1.6).

**Value rules:** only verified values are written. *unknown* = the producer gives no value or I
could not check it. *not exposed* = a hosted service that does not reveal the value.
*pending lab run* = will be recorded during the lab. *(from lab doc)* = taken from the assignment
page, still to be confirmed in my own run.

---

## 1. Metadata

| Element | Value |
|---|---|
| SBOM author | XploitCCCSC (the student who owns this repository; CIT 275) |
| SBOM version | 1.0.0 |
| SBOM data format name | CycloneDX (machine-readable: `aibom.cdx.json`); this Markdown file is the human-readable view |
| SBOM data format version | 1.6 |
| SBOM author signature | **not signed yet**. Proposal below |
| SBOM tool name | Claude Code (drafted by the AI assistant; reviewed and owned by the SBOM author) |
| SBOM tool version | 2.1.345 |
| SBOM generation context | **before build**: written before either lab was run. It will be updated **during labs** (models, datasets, hashes marked *pending lab run*) |
| SBOM timestamp | `2026-12-11T12:57:31-05:00[America/New_York]` (RFC 9557) |
| SBOM dependency relationship | See the graph below |

### SBOM dependency relationship

```
Week 3 AI-assisted coursework (system)
├── includes  Claude Code 2.1.345 ── includes ── claude-opus-5-5 (Anthropic)
├── includes  Claude Duet (assistant and orchestrator) ── model: unknown
├── includes  Lab 1 workflow ── includes ── Amazon Rekognition ── uses ── Rekognition sample images (Academy)
└── includes  Lab 2 workflow ── includes ── SageMaker built-in XGBoost container 1.0-1
                                 ├── uses ── Vertebral Column dataset (train / validation channels)
                                 └── produces ── c275_mlf34_model.tar.gz
                                      (derived from: XGBoost container + Vertebral Column dataset)
```

### SBOM author signature: proposal
1. **Sign the JSON file** with an SSH Ed25519 key, which Git for Windows' OpenSSH already supports, so nothing new is installed:
   `ssh-keygen -Y sign -f <your-private-key> -n file aibom.cdx.json` creates `aibom.cdx.json.sig`.
   Anyone can verify it with `ssh-keygen -Y verify -f allowed_signers -I <your-id> -n file -s aibom.cdx.json.sig < aibom.cdx.json`.
   Ed25519 (EdDSA) is an approved algorithm in NIST FIPS 186-5 (Digital Signature Standard), as the G7 element asks.
2. **Also sign the commit** that adds the AIBOM (`git config gpg.format ssh` + `git commit -S`), so the file and its history are both attributable.
3. Re-sign after every version bump. The signature covers one exact file. Never commit the private key; the secret scan blocks private-key blocks.

---

## 2. System Level Properties

| Element | Value |
|---|---|
| System name | CIT 275 Week 3 AI-assisted coursework ("Week 3 AI work") |
| System components | Claude Code + `claude-opus-5-5`; Claude Duet; Amazon Rekognition (Lab 1); SageMaker built-in XGBoost (Lab 2); the pre-commit secret scan; the datasets in section 4 |
| System producer | XploitCCCSC (student) |
| System version | 1.0.0 (first version, same as the SBOM version) |
| System timestamp | `2026-12-11T12:57:31-05:00[America/New_York]` |
| System data flow | see below |
| System data usage | see below |
| System input/output properties | see below |
| Intended application area | Education: CIT 275 coursework (AI Integration: Local & Cloud). Not real time, not production. No real users or customers. |

**System data flow** (source → destination):
- My Windows terminals (PowerShell, Git Bash) → **Claude Code** → Anthropic API (`claude-opus-5-5`): prompts, the text of the 5 Week 3 PDFs listed in section 3, `.gitignore`, and command output from this repo.
- Claude Code → public web (documentation pages only), to verify the license and doc links in this file.
- My browser → **AWS Academy** temporary lab account (us-east-1 *(from lab doc)*) → Amazon Rekognition (Lab 1) and SageMaker / S3 (Lab 2).
- Claude Duet (planning week 3) → endpoint: *unknown*.
- **Not sent anywhere:** API keys, access tokens, passwords, AWS credentials, my Windows username, full file paths, personal photos, or other PII. The pre-commit secret scan enforces this for git (section 6).

**System data usage**
- Anthropic: how session data is handled is set by the plan's terms. This account uses a Claude subscription, so the Consumer Terms apply: <https://www.anthropic.com/legal/consumer-terms> (Commercial Terms, for API/organization use: <https://www.anthropic.com/legal/commercial-terms>).
- AWS: AWS Service Terms <https://aws.amazon.com/service-terms/>. Whether Rekognition inputs are used to improve the service: *unknown* (not verified; check the AI Services section before Lab 1).
- Course rule: use only public, sample, or instructor-provided data.

**System input/output properties**
- Input: text (prompts, PDF text, command output) to Claude; images (Academy samples) to Rekognition; CSV tabular data to SageMaker XGBoost.
- Output: text and new files (Claude Code); labels + confidence scores in JSON (Rekognition); a model artifact `model.tar.gz` + validation metric (XGBoost).

---

## 3. Models

### 3.1 AI assistants (used to help do the work)

| # | Tool | Vendor | Model (exact ID) | Tool version | Date used | Access path | Data sent to the vendor |
|---|------|--------|------------------|--------------|-----------|-------------|-------------------------|
| 1 | Claude Code (CLI, remote session) | Anthropic | `claude-opus-5-5` (configured and served; checked with the session `get_session` tool) | 2.1.345 (`claude --version`) | 2026-12-11 | Claude Code on Windows 11, repo `CIT275` | Text of the 5 Week 3 PDFs listed below, `.gitignore`, command output from this repo; for this AIBOM revision also the G7 SBOM-for-AI PDF |
| 5 | Claude Duet (assistant and orchestrator; reported by the SBOM author) | unknown (not verified) | unknown | unknown | unknown (used to plan Week 3) | unknown | unknown |

**Other AI tools:** none besides rows 1–5. The earlier draft said no other AI tool was used;
that was wrong because it left out Claude Duet. Corrected in SBOM 1.0.0. Fill in Claude Duet's
model, version and data sent when known; never guess them.

#### What row 1 (Claude Code) touched

**Read (content was sent to the model):**
- `week3/Topic_ Week 3 - Try a Ready-Made AI Tool, Then Build a Small Model.pdf`
- `week3/Week 3 Part 1 Overview - AWS Managed AI Services_ ….pdf`
- `week3/Week 3 Part 2 Overview - SageMaker Workflow_ Build and Train_ ….pdf`
- `week3/Week 3 Lab 1 - AWS Managed AI Services.pdf`
- `week3/Week 3 Lab 2 - SageMaker Workflow_ Build and Train.pdf`
- `.gitignore` (repo root)
- `References/SBOM-for-AI_minimum-elements.pdf` (G7 guidance; for this revision)

**Listed only (names seen, content not read):** the other files in `week3/` and the top-level `Lab 3.1/` folder.

**Created (new files only; no existing file outside `week3/ai-work/` was changed, moved, or deleted):**
- `week3/ai-work/` folder tree, including `.gitkeep` placeholders
- `week3/ai-work/AIBOM.md`, `README.md`, `cost-log.md`, `.gitignore`, `.gitattributes`
- `week3/ai-work/aibom.cdx.json` (CycloneDX 1.6 copy of this file)
- `week3/ai-work/scans/hook-test-results.txt` (secret-scan test log)
- `week3/ai-work/hooks/pre-commit`, `week3/ai-work/hooks/post-commit` (secret-scan source)
- `.git/hooks/pre-commit`, `.git/hooks/post-commit` (installed copies; inside `.git`, never committed)

**Commands run:** read-only checks (`git status`, `git config --get`, `git check-ignore`,
`Get-Command`, `--version`, `wsl --list`), folder/file creation, and hook tests in a throwaway repo
outside this project. For CycloneDX validation, `jsonschema` was installed into a temporary
virtual environment outside the repo (approved by the SBOM author); nothing was installed
system-wide. Nothing was committed or pushed.

### 3.2 AI services and models used *inside* the labs

| # | Lab | Service / model | Version | Region | Status | What it touched |
|---|-----|-----------------|---------|--------|--------|-----------------|
| 2 | Lab 1 | Amazon Rekognition (managed vision service, via MLF Module 5 Guided Lab: Facial Recognition) | API version not exposed in the console; record the run date | us-east-1 *(from lab doc)* | not yet run | Academy-supplied sample images only |
| 3 | Lab 2 | SageMaker built-in XGBoost container (MLF Lab 3.4) | container `1.0-1`, SageMaker Python SDK `2.189.0` *(from lab doc)*; confirm with the version-check cell | Academy lab region | not yet run | Academy vertebral-column dataset (train/validate channels only) |
| 4 | Lab 2 | Local fallback `lab_support.runner` (only if guided access is blocked) | record from the student pack | local | not used | synthetic examples |

Lab 3.3 (Encoding Categorical Data) uses pandas only. It contains no AI model, so it is not listed here.

### 3.3 Model elements (G7)

| Element | `claude-opus-5-5` | Claude Duet | Amazon Rekognition | SageMaker XGBoost (trained in Lab 2) |
|---|---|---|---|---|
| Model name | Claude Opus 5.5 | unknown | Amazon Rekognition (face/label detection) | XGBoost (SageMaker built-in algorithm) |
| Model identifier | `claude-opus-5-5` | unknown | not exposed | image URI from `sagemaker.image_uris.retrieve('xgboost', region, '1.0-1')`: *pending lab run* |
| Model version | not exposed beyond the ID | unknown | not exposed | container `1.0-1` *(from lab doc)* |
| Model timestamp | not exposed | unknown | not exposed | training job end time: *pending lab run* |
| Model producer | Anthropic | unknown | Amazon Web Services | Algorithm: XGBoost project (dmlc), container: Amazon Web Services; trained weights: SBOM author |
| Model description | Large language model used as a coding/documentation assistant | Assistant and orchestrator used to plan Week 3 | Managed image analysis service | Gradient-boosted decision trees; binary classification of the vertebral data; 42 rounds *(from lab doc)* |
| Model hash value | not exposed (hosted model) | not exposed (hosted) | not exposed (hosted service) | SHA256 of `c275_mlf34_model.tar.gz`: *pending lab run* |
| Model hash algorithm | n/a | n/a | n/a | SHA-256 (IANA name `sha-256`) |
| Model properties | Transformer LLM; parameter count not exposed | unknown | not exposed | Decision-tree ensemble (gradient boosting); hyperparameters: Academy `hyperparams` cell, *pending lab run* |
| Model input-output properties | Text in → text out; 1M-token context, 128K max output (vendor models page) | unknown | Image in → labels + confidence JSON | CSV rows in → score/probability out |
| Model training properties | not exposed by this AIBOM (see vendor docs) | unknown | not exposed | Supervised; train + validation channels; test set held out; `max_run=300`, 1 × `ml.m5.4xlarge` *(from lab doc)* |
| Model license | Proprietary; use under Anthropic Consumer Terms (subscription) <https://www.anthropic.com/legal/consumer-terms>. Closed weights | unknown | Proprietary AWS service; AWS Service Terms <https://aws.amazon.com/service-terms/>. Closed | XGBoost: Apache-2.0 (<https://github.com/dmlc/xgboost>); container: Apache-2.0 (<https://github.com/aws/sagemaker-xgboost-container>); open source |
| Model external references | <https://platform.claude.com/docs/en/about-claude/models/overview> | unknown | <https://docs.aws.amazon.com/rekognition/latest/dg/what-is.html> | <https://docs.aws.amazon.com/sagemaker/latest/dg/xgboost.html>; SDK docs <https://sagemaker.readthedocs.io/en/v2.189.0/> |

---

## 4. Datasets Properties

| Element | Vertebral Column dataset (Lab 2 / MLF Lab 3.4) | Rekognition sample images (Lab 1 / MLF Module 5) |
|---|---|---|
| Dataset name | Vertebral Column | AWS Academy MLF Module 5 Guided Lab sample images |
| Dataset description | Training + validation for the Lab 2 XGBoost model; test split held out. Public dataset | Input images for one managed-service test (inference only, no training). Supplied by Academy for the course |
| Dataset content | Medical (orthopaedic) measurements of patients; tabular CSV; 310 instances, 6 features (UCI page) | Images; exact content and format *pending lab run* |
| Dataset identifier | UCI ML Repository id 212, <https://archive.ics.uci.edu/dataset/212/vertebral+column>, DOI 10.24432/C5K89B. That the Academy notebook pulls this exact copy: *pending lab run* (record its download URL) | unknown (Academy-hosted; record file names during the lab) |
| Dataset hash | unknown (not downloaded yet); record SHA-256 of the CSV during the lab | unknown (not downloaded); record if files are available |
| Dataset provenance | Creators: Guilherme Barreto and Ajalmar Neto; donated to UCI 2011-08-08 (UCI page). Preprocessing: Academy notebook split into train / validation / test | AWS Academy course material; origin of the images: unknown |
| Dataset statistical properties | 310 rows, 6 features (UCI). Class balance and split sizes: *pending lab run* | not applicable / unknown |
| Dataset sensitivity | **Medical data** (de-identified public research data); no direct PII stated. The lab forbids uploading it to Canvas, so keep it out of git | **Biometric-category** (face images used for facial recognition). Use only the supplied samples, never real people. Treat results as sensitive |
| Dataset dependency relationship | Derived splits made with pandas / the Academy notebook; stored in the lab's S3 bucket | Uploaded/used through the Academy lab console |
| Dataset license | CC BY 4.0 (UCI page) | unknown (Academy course material; terms of AWS Academy) |

Not listed as an AI dataset: the Lab 3.3 Automobile data (`imports-85.csv`), which is used for pandas encoding only and trains no model.

---

## 5. Infrastructure

**Infrastructure software** (versions checked read-only on 2026-12-11)

| Component | Version | Where | How checked |
|---|---|---|---|
| Windows 11 Pro | 10.0.26300 (build 26300) | local | `Get-CimInstance Win32_OperatingSystem` |
| WSL | 3.0.5.0, kernel 6.18.58.1-1, WSLg 1.0.79 | local | `wsl --version` |
| Ubuntu (WSL distro, WSL 2) | 26.04.1 LTS, Python 3.14.4 | local | `wsl --list --verbose`, `/etc/os-release` |
| Git for Windows | 2.56.1.windows.2 | local | `git --version` |
| Git Bash | GNU bash 5.3.20, MINGW64 (MSYS2 runtime 3.6.12) | local | `$BASH_VERSION`, `uname -s -r` |
| Python | 3.14.3 | local | `python --version` |
| pandas | 3.1.0 (local); Academy notebook version *pending lab run* | local / Academy | `importlib.metadata` |
| SageMaker Python SDK | not installed locally; 2.189.0 in Academy *(from lab doc)*, Apache-2.0 | Academy | `importlib.metadata`; version-check cell in lab |
| Jupyter (JupyterLab) | not installed locally; Academy JupyterLab version *pending lab run* | Academy | `importlib.metadata` |
| Claude Code | 2.1.345 | local | `claude --version` |

**Infrastructure hardware**: no HBOM exists. Compute used: local Windows 11 PC, Anthropic-hosted model servers (not exposed), AWS Academy notebook instance and one `ml.m5.4xlarge` training instance *(from lab doc)*.

---

## 6. Security Properties

| Element | Value |
|---|---|
| Security controls | see below |
| Security compliance | None claimed. This is student coursework, with no certification |
| Cybersecurity policy information | Anthropic security.txt: <https://www.anthropic.com/.well-known/security.txt>; AWS security.txt: <https://aws.amazon.com/.well-known/security.txt> |
| Vulnerability referencing | XGBoost container `1.0-1` is listed by AWS as *"not officially supported"* (supported: 1.2-1 and later) <https://docs.aws.amazon.com/sagemaker/latest/dg/xgboost.html>; the `aws/sagemaker-xgboost-container` repo is no longer maintained for new XGBoost versions. Use only inside the time-limited Academy lab. Upstream advisories: <https://github.com/dmlc/xgboost/security>, <https://github.com/aws/sagemaker-python-sdk/security> |

**Security controls implemented**
1. **Pre-commit secret scan** (`hooks/pre-commit`, installed in `.git/hooks`): blocks AWS keys, GitHub PATs, Anthropic/OpenAI, Google/Gemini and Hugging Face keys, Slack tokens, private-key blocks, JWTs, generic secret assignments, the Windows username (read at run time, never stored), and full file paths (drive, UNC, home-folder). Reports show `file:line rule` only, never the matched text. Binary files are listed for a manual check.
2. **Tested:** 12 of 12 secret/path test cases were blocked, the clean case passed, and the real `ai-work` files passed. The full log is [`scans/hook-test-results.txt`](scans/hook-test-results.txt).
3. **Cleansed prompts:** prompts saved in `lab*/prompts/` must contain no keys, account IDs, bucket names, usernames, or full paths. Screenshots in `evidence/` are cropped and redacted (lab screenshot rule).
4. **Approval before commit:** the AI assistant does not commit or push. The SBOM author reviews and approves every commit.
5. **Data minimization:** only course-supplied sample data; temporary Academy accounts; End Lab cleanup; no endpoint deployment in Lab 2.
6. **Private artifacts kept out of git:** `*.tar.gz` (model file) is git-ignored.

---

## 7. Key Performance Indicators

| Element | Value |
|---|---|
| Security metrics | Secret-scan detection on the test set: 12/12 blocked (100%), 0 false negatives; 1/1 clean case passed; test coverage 9 of 13 regex rules plus the username check (untested: AWS secret key / session token, Slack token, JSON Web Token, UNC network path); 1 false positive found during testing (the hook matched its own rule text) and fixed. Source: [`scans/hook-test-results.txt`](scans/hook-test-results.txt) |
| Operational performance KPIs | Time, token and AWS-credit cost per lab: [`cost-log.md`](cost-log.md). Model score (e.g. validation AUC) and training time for Lab 2: *pending lab run* |
