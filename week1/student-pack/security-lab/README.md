# Benign Skill-Scanner Lab

The `benign-canary-skill` is intentionally harmless and quarantined outside
`.opencode/skills`. It contains one quoted prompt-injection phrase so students
can practice interpreting scanner findings without handling malware.

Install Cisco AI Defense Skill Scanner in an isolated environment, then run:

```powershell
skill-scanner scan .\security-lab\benign-canary-skill --policy strict --format table
```

Record the rule, severity, evidence line, and your human-review decision. A
finding is not proof of malware, and no findings do not prove safety. Do not add
`--use-llm`, cloud scanning, VirusTotal uploads, or unknown-file uploads in this
lab. The exercise must remain local and static.
