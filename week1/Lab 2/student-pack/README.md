# Gemini Help-Desk Triage

You will turn three synthetic IT tickets into structured triage records. The
project works offline first. If your instructor approves an API-key pathway,
you may also run it with Gemini.

## Learning goals

- Explain the request/response boundary between a local Python program and a
  cloud model.
- Keep credentials outside source code and submitted ZIP files.
- Use tests and a local Git history as feedback loops.
- Compare mock and cloud behavior for correctness, latency, privacy, and cost.
- Package a reproducible project as a ZIP file.

## 1. Set up

Install Python 3.11 or newer. From this folder:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
```

macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[dev]'
```

If PowerShell blocks activation, do not disable your security policy. Run
`.\.venv\Scripts\python.exe` in place of `python` in the commands below.

## 2. Learn the five Git commands used in this course

Git is used locally as a safety net. You do not need a GitHub account.

```text
git init                 start a local repository
git status               see changed and untracked files
git add .                stage the current project files
git commit -m "baseline" save a named checkpoint
git log --oneline        view checkpoints
```

Never add `.env`, API keys, passwords, or exported chat histories.

## 3. Run offline

```powershell
python -m helpdesk_triage.cli --input sample_tickets.jsonl --mode mock
```

Expected result: three JSON records, each with `ticket_id`, `category`,
`priority`, `summary`, `recommended_action`, and `source`.

## 4. Run tests

```powershell
python -m pytest -q
python scripts/validate_skills.py
```

All tests must pass before you use a cloud model. Passing tests cover only the
behaviors they check; they do not prove that every ticket will be correct.

## 5. Optional live Gemini run

Use this only when your instructor has confirmed that your account may create
and use a Gemini API key. Gemini web access does not automatically include API
access. Do not paste a key into Canvas, chat, code, screenshots, or OpenCode
configuration files.

PowerShell, current terminal only:

```powershell
$env:GEMINI_API_KEY = "your-key-from-the-approved-provider"
python -m pip install -e ".[gemini]"
$env:GEMINI_MODEL = "instructor-approved-available-model-id"
python -m helpdesk_triage.cli --input sample_tickets.jsonl --mode gemini
Remove-Item Env:GEMINI_API_KEY
Remove-Item Env:GEMINI_MODEL
```

macOS/Linux, current terminal only:

```bash
export GEMINI_API_KEY="your-key-from-the-approved-provider"
python -m pip install -e '.[gemini]'
export GEMINI_MODEL="instructor-approved-available-model-id"
python -m helpdesk_triage.cli --input sample_tickets.jsonl --mode gemini
unset GEMINI_API_KEY GEMINI_MODEL
```

There is no assumed API model. Set the exact available model ID provided by
your instructor. UI labels and API model IDs can differ. Key-entry examples
above are placeholders; avoid saving a real key in terminal history. Use the
approved secure credential-entry method and close the terminal afterward.

## 6. Use OpenCode and skills safely

OpenCode discovers the two course skills in `.opencode/skills/`:

- `test-first-change`: requires a small test and verification before code edits.
- `redact-support-log`: redacts common secrets from text before analysis.

Start OpenCode from this project folder. Keep its default permission prompts;
do not enable unrestricted or "YOLO" behavior. A model connection is required
to invoke a skill. Use only the instructor-approved Google provider path.

Ask OpenCode to list available skills, invoke `test-first-change`, and propose
one small improvement. Review the plan before allowing edits. Run the tests
yourself afterward.

## 7. Submit one ZIP

Keep your working folder and Git history. Make a separate submission copy
that excludes `.venv`, `.git`, `.env`, caches, and generated outputs. Keep source,
tests, skills, `README.md`, and a `reflection.md`. Create a ZIP named:

`lastname-firstname-week06-lab1-gemini-project.zip`

Your reflection must state which mode you used, test results, one privacy risk,
one security control, one performance/cost observation, and what an LLM did not
verify for you.
# Offline lab support for the accelerated eight-week course

The student pack includes no-cost fallback helpers for **Week 2 Lab 1 through Week 8 Lab 2**. Week 1 Lab 1 is a Gemini web comparison; Week 1 Lab 2 uses the local project above. From the extracted project folder, run the helper for your Canvas lab, for example:

```text
python -m lab_support.runner --course-week 2 --lab 2
```

This creates a `lab-output/week02_lab2/` folder. Some files inside retain an older source-activity number (for example, `week04_metrics.json`); the folder name is the current Canvas lab. Follow the matching **Week N Lab 1/2** assignment for what to submit. To run all 14 helpers:

```text
python -m lab_support.runner --all
```

The runners create no cloud resources and make no network calls. A summary
marked `local_experiment` means that a small local operation really ran;
`template_only` means that it only created blank planning fields. **Neither
means you completed a Canvas lab.** No helper invents AWS confidence scores,
SaaS timing, scan results, or capstone test passes. Inspect the actual output,
change the examples, rerun, and write your own interpretation. A small measured
time can be close to zero; do not replace it with a made-up minimum.

The original keyword mock intentionally misses some Wi-Fi, VPN and printer
wording. The learned-token comparison is trained on a separate tiny example
set. Its higher score on five examples is not proof of real-world accuracy.
Add your own cases without looking at their expected answers while tuning.

Week 6 Lab 2's four fictional source documents are generated in
`lab-output/week06_lab2/week12_sources/`. The helper performs word matching and
quotes sources, not embeddings or generative AI. Check whether each quote
actually answers the question. In particular, it may retrieve a related
document for an ambiguous question without knowing it should ask a follow-up.

## Which AWS class?

Use only [Machine Learning Foundations 195106](https://awsacademy.instructure.com/courses/195106/modules).
Accept its one invitation during Week 1. The first guided activity is Lab 3.1
in Week 2, beginning October 26. Follow only the activities assigned in Canvas,
not every Academy module as extra work. Week 3 uses the named supplied-image
vision activity and Labs 3.3 and 3.4; Week 4 Lab 1 uses Lab 3.5.
Each guided lab has its own temporary account and credit limit. Start once,
save permitted evidence, then End Lab and confirm termination. Follow the
live timer. Restarting is not a credit refill. Never use a personal paid AWS
account, a credit card or a separate sandbox for C275.

Week 2 Lab 2's ticket comparison is local; Lab 3.2 is background on a different
dataset, not a like-for-like ticket result. Week 8's required measurements are
local. Lab 3.7 is optional training/tuning context only when assigned, not a
required monitoring lab.

### Week 7 Lab 1 is local for everyone

No AWS session or S3 bucket is needed. From this project folder, you may run:

```text
python -m lab_support.runner --course-week 7 --lab 1
```

Inspect `lab-output/week07_lab1/`. The helper is a starting example, not your
finished evidence. Follow the Week 7 Canvas assignment: create your own tiny
invented file; copy it between labeled local folders; compare SHA-256 hashes;
reject a deliberately changed candidate; simulate a bad promotion only inside
the lab folder; restore the approved backup and check its hash again; retry a
valid transfer. Keep version, event and recovery records. Explain access,
approval, conflict, retry, encryption and retention choices in a compact table,
distinguishing tested controls from proposed ones. Save evidence before
removing only disposable lab copies. Keep the approved backup for the capstone.
Local folders do not test S3 permissions, network transfer or cloud encryption.
Do not claim a cloud deployment or measured AWS bill from this experiment.

Follow the current C275 Canvas assignment for exact files, dates and points.

If Pytest reports `PermissionError` for its temporary folder on Windows, create a folder you can write to and run:

```text
python -m pytest -q --basetemp .test-tmp -p no:cacheprovider
```

Do not run the terminal as an administrator to work around this problem. A project-local test folder is enough.

## Week 7 Lab 2 scanner setup

Install the scanner in a separate virtual environment so it does not change this project's dependencies. The course-tested version is 2.0.13.

```text
python -m venv .scanner-venv
.\.scanner-venv\Scripts\Activate.ps1
python -m pip install "cisco-ai-skill-scanner==2.0.13"
skill-scanner --version
skill-scanner scan security-lab/benign-canary-skill --policy strict --format table
```

On macOS or Linux, activate with `source .scanner-venv/bin/activate`.

Do not add `--use-llm`, `--use-virustotal`, `--use-aidefense`, or an upload option. The default local analyzers are enough for this lab. The scanner result must always be followed by a line-by-line human review.

## Week 4 Lab 1 local HTTP practice

Use this path when the assigned MLF Lab 3.5 is unavailable. This is a real
HTTP connection on your own computer, not an AWS deployment or a large
language model. It uses the course keyword mock. Do not expose it to the
internet, change firewall settings, or use real tickets or secrets.
Python's `http.server` is for this small practice task, not production:
https://docs.python.org/3.12/library/http.server.html

1. Extract the current ZIP, create/activate the project environment and install
   the development dependencies using the setup steps above. Run the tests.
2. In that terminal, start the server from the extracted project folder:

   ```text
   python -m helpdesk_triage.local_http
   ```

   Leave this terminal open. It should show `127.0.0.1:8765`, which means this
   computer only. It does not send requests to a model provider or AWS, and
   it does not serve files from your folder.
3. Open a second terminal in the same project folder and activate the same
   environment there. In a text editor create `my-cases.jsonl`: one JSON
   object on each line, with no surrounding list. For example:

   ```json
   {"ticket_id":"fictional-1","text":"The wifi is unavailable"}
   ```

   Write at least five different fictional cases of your own. Record each
   expected category separately before testing. Add a sixth line that is
   missing `text`, such as `{"ticket_id":"fictional-invalid"}`, to test a
   safe rejection. Use only small invented inputs, never real private data.
4. In the second terminal run:

   ```text
   python scripts/probe_local_endpoint.py --input my-cases.jsonl --output week04_lab1_results.csv
   ```

   The script sends each line to the local server and measures the actual
   HTTP response. `200` means accepted; `400` means the example malformed
   ticket was rejected; `0` means a connection/response problem, not success.
   It saves observations, not a grade. Check the returned category against
   your expected answer and explain a wrong result. Valid fields alone do
   not prove a correct answer. The CSV does not copy raw ticket text.
5. Capture your success and rejection evidence, then press **Ctrl+C in the
   first terminal**. In the second terminal run:

   ```text
   python scripts/probe_local_endpoint.py --check-stopped
   ```

   Record `Connection refused` as the local shutdown check. A timeout is not
   proof of cleanup. No AWS resources were created by this practice, so do
   not claim cloud deletion or measured cloud cost. Compare real-time and
   batch choices in your own report; these few calls do not measure scale.

If port 8765 is already in use, do not stop an unrelated process. Use
`--port 8766` on both the server and every client command instead. If a
results file exists, choose a new output name so earlier evidence is kept.
Stop only the server you started. For a submitted source ZIP, exclude test
folders, environments and generated result CSVs; submit required evidence
separately as the assignment directs.
