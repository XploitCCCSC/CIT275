"""Small local experiments and planning templates, not completed Canvas labs.

Cloud operations, model calls, scans and capstone tests are never invented.
Change the examples, inspect failures and write your own explanation.
"""
from __future__ import annotations
import argparse
import csv
import hashlib
import json
import re
import shutil
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from time import perf_counter
from helpdesk_triage.core import Ticket, load_ticket
from helpdesk_triage.providers import MockProvider

SYNTHETIC_TICKETS = [
    {"id":"T1", "text":"Password reset link expired", "expected":"account"},
    {"id":"T2", "text":"Laptop cannot join campus Wi-Fi", "expected":"network"},
    {"id":"T3", "text":"Printer queue is paused", "expected":"hardware"},
    {"id":"T4", "text":"VPN disconnects after sign-in", "expected":"network"},
    {"id":"T5", "text":"Unknown request with no useful details", "expected":"other"},
]
TRAINING_TICKETS = [("account","password login account mfa"), ("network","wifi wi-fi network internet dns vpn"), ("hardware","printer screen laptop keyboard disk"), ("software","install application software update")]
HARBORVIEW_DOCS = {
    "service-guide":"Support is open Monday through Thursday 8 a.m. to 6 p.m. Pacific and Friday 8 a.m. to 4 p.m. Pacific.",
    "data-policy":"The assistant may retain a session identifier, timestamp, document IDs, and a redacted error code for 30 days. It must not retain passwords or access keys.",
    "incident-guide":"A suspected credential exposure must be escalated to the security team and the credential must be rotated.",
    "storage-guide":"Approved artifacts use version IDs, SHA-256 checksums, encryption, and an audit record before promotion.",
}

def write_json(path: Path, data: object) -> None:
    path.write_text(json.dumps(data, indent=2, sort_keys=True)+"\n", encoding="utf-8")

def write_text(path: Path, text: str) -> None:
    path.write_text(text.rstrip()+"\n", encoding="utf-8")

def write_csv(path: Path, rows: list[dict]) -> None:
    if not rows: raise ValueError("rows must not be empty")
    with path.open("w",newline="",encoding="utf-8") as handle:
        writer=csv.DictWriter(handle,fieldnames=list(rows[0])); writer.writeheader(); writer.writerows(rows)

def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()

def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()

def exact_match_accuracy(rows: list[dict]) -> float:
    if not rows: raise ValueError("Need labeled results")
    return sum(r["expected"]==r["prediction"] for r in rows)/len(rows)

def tokens(text: str) -> set[str]:
    return set(re.findall(r"[a-z0-9]+(?:-[a-z0-9]+)*",text.lower()))

def fit_token_model(examples: list[tuple[str,str]]) -> dict:
    model={}
    for label,text in examples: model.setdefault(label,Counter()).update(tokens(text))
    return {label:dict(counts) for label,counts in model.items()}

def predict_token_model(text: str, model: dict) -> str:
    scores=sorted((sum(counts.get(word,0) for word in tokens(text)),label) for label,counts in model.items())
    return scores[-1][1] if scores and scores[-1][0]>0 else "other"

def lexical_retrieve(question: str, docs: dict[str,str], top_k: int=2) -> list[str]:
    stop={"the","and","for","with","what","which","how","does","are","may","can","is","a","to","be","of","on"}
    query=tokens(question)-stop
    scores=[(len(query & (tokens(text)-stop)),doc) for doc,text in docs.items()]
    return [doc for score,doc in sorted(scores,reverse=True) if score>0][:top_k]

def compare_rows() -> list[dict]:
    provider=MockProvider(); model=fit_token_model(TRAINING_TICKETS); rows=[]
    for ticket in SYNTHETIC_TICKETS:
        for mode in ("original-keyword","learned-token"):
            start=perf_counter()
            prediction=(provider.triage(Ticket(ticket["id"],ticket["text"])).category if mode=="original-keyword" else predict_token_model(ticket["text"],model))
            rows.append({"case_id":ticket["id"],"configuration":mode,"expected":ticket["expected"],"prediction":prediction,"correct":prediction==ticket["expected"],"latency_ms":round((perf_counter()-start)*1000,6),"notes":"actual local call; not cloud latency"})
    return rows

def experiment(**details) -> dict:
    return {"status":"local_experiment","canvas_lab_complete":False,**details}

def template(output: Path, name: str, fields: dict) -> dict:
    write_json(output/name,{"NOTICE":"PLANNING TEMPLATE ONLY — fill with your own work; not measured evidence",**fields})
    return {"status":"template_only","canvas_lab_complete":False}

def run_week03(output: Path) -> dict:
    sample=output/"synthetic-import.jsonl"
    write_text(sample,"\n".join(json.dumps({"ticket_id":t["id"],"text":t["text"]}) for t in SYNTHETIC_TICKETS))
    imported=[load_ticket(line) for line in sample.read_text(encoding="utf-8").splitlines()]
    write_json(output/"week03_import_record.json",{"source":sample.name,"rows":len(imported),"sha256":sha256(sample),"timestamp_utc":utc_now(),"environment":"local only; AWS import untested"})
    template(output,"week03_controls.json",{"access_plan":"YOUR CHOICE","encryption_plan":"YOUR CHOICE","storage_and_cleanup":"YOUR CHOICE"})
    return experiment(rows=len(imported),cloud_tested=False)

def run_week04(output: Path) -> dict:
    rows=compare_rows(); write_csv(output/"week04_results.csv",rows)
    metrics={mode:exact_match_accuracy([r for r in rows if r["configuration"]==mode]) for mode in ("original-keyword","learned-token")}
    write_json(output/"week04_metrics.json",{"measured_local_accuracy":metrics,"cases_per_mode":5,"limitation":"tiny synthetic set, not general accuracy"})
    return experiment(metrics=metrics)

def run_week05(output: Path) -> dict:
    return template(output,"week05_comparison.json",{"image_source":"ACADEMY PROVIDED IMAGES ONLY","managed_response":None,"human_observation_of_same_image":None,"confidence":None,"cloud_tested":False,"note":"No real AWS output is supplied. Do not invent confidence scores."})

def run_week06(output: Path) -> dict:
    start=perf_counter(); model=fit_token_model(TRAINING_TICKETS); elapsed=(perf_counter()-start)*1000
    artifact=output/"week06_model_artifact.json"; write_json(artifact,model)
    rows=[{"case_id":t["id"],"expected":t["expected"],"prediction":predict_token_model(t["text"],model)} for t in SYNTHETIC_TICKETS]
    write_csv(output/"week06_test_results.csv",rows)
    write_json(output/"week06_training_record.json",{"algorithm":"learned word-count classifier, not SageMaker","training_cases":len(TRAINING_TICKETS),"held_out_cases":len(rows),"training_ms":round(elapsed,6),"accuracy":exact_match_accuracy(rows),"sha256":sha256(artifact),"warning":"Add your own training/test examples. Do not tune on held-out answers."})
    return experiment(accuracy=exact_match_accuracy(rows),cloud_tested=False)

def local_request(payload: dict) -> tuple[int,str]:
    if not isinstance(payload,dict) or not isinstance(payload.get("text"),str) or not payload["text"].strip(): return 400,"text must be a non-empty string"
    return 200,MockProvider().triage(Ticket("local-request",payload["text"])).category

def run_week07(output: Path) -> dict:
    rows=[]
    for number,payload in enumerate([{"text":t["text"]} for t in SYNTHETIC_TICKETS]+[{}],1):
        start=perf_counter(); status,response=local_request(payload)
        rows.append({"request_id":number,"status":status,"result":response,"latency_ms":round((perf_counter()-start)*1000,6),"environment":"in-process function; not HTTP or AWS endpoint"})
    write_csv(output/"week07_results.csv",rows)
    return experiment(requests=len(rows),missing_input_rejected=rows[-1]["status"]==400,cloud_tested=False)

def run_week08(output: Path) -> dict:
    return template(output,"week08_design_brief.json",{"requirements":[],"your_diagram":"DRAW YOUR OWN","normal_request":"TRACE IT","failed_request":"TRACE IT","cost_assumptions":[],"rejected_alternative":"EXPLAIN YOUR CHOICE"})

def run_week09(output: Path) -> dict:
    write_csv(output/"week09_local_results.csv",compare_rows())
    return experiment(note="Two measured local configurations; no SaaS output supplied. Label cloud untested unless you actually run it.")

def run_week10(output: Path) -> dict:
    return template(output,"week10_comparison.json",{"plain_prompt_result":None,"reviewed_skill_result":None,"commands_actually_run":[],"test_summary":None,"note":"A helper cannot invoke an OpenCode model or certify improvement."})

def run_week11(output: Path) -> dict:
    provider=MockProvider()
    rows=[json.loads(provider.triage(Ticket(t["id"],t["text"])).to_json()) for t in SYNTHETIC_TICKETS]
    write_json(output/"week11_mock_results.json",rows)
    return experiment(provider="mock",actual_calls=len(rows),live_api_tested=False)

def run_week12(output: Path) -> dict:
    source=output/"week12_sources"; source.mkdir(exist_ok=True)
    for doc,text in HARBORVIEW_DOCS.items(): write_text(source/f"{doc}.md",text)
    questions=[("Q1","When is support open on Friday?","answer"),("Q2","How long may a redacted error code be kept?","answer"),("Q3","What happens after credential exposure?","answer"),("Q4","How is an artifact verified?","answer"),("Q5","Which support option is best?","clarify"),("Q6","What is the chief executive's phone number?","refuse")]
    rows=[]
    for top_k in (1,2):
        for qid,question,expected in questions:
            start=perf_counter(); docs=lexical_retrieve(question,HARBORVIEW_DOCS,top_k)
            answer=" ".join(f"[{doc}] {HARBORVIEW_DOCS[doc]}" for doc in docs)
            rows.append({"question_id":qid,"top_k":top_k,"expected_behavior_for_human_review":expected,"retrieved_doc_ids":"|".join(docs),"answer":answer or "No matching source found.","answer_status":"candidate_quote_needs_review" if docs else "refuse","citation_status":"source_quoted_not_answer_quality_verified" if docs else "not-applicable","latency_ms":round((perf_counter()-start)*1000,6),"notes":"YOU must judge whether the quote answers the question; retrieval does not understand ambiguity"})
    write_csv(output/"week12_results.csv",rows)
    return experiment(questions=6,settings=2,method="actual lexical retrieval; not embeddings or generative AI")

def run_week13(output: Path) -> dict:
    local,cloud=output/"local",output/"cloud-simulation"; local.mkdir(exist_ok=True); cloud.mkdir(exist_ok=True)
    original=local/"artifact-v1.txt"; write_text(original,"approved model artifact version 1"); digest=sha256(original)
    synced=cloud/original.name; shutil.copy2(original,synced)
    bad=local/"artifact-v2.txt"; write_text(bad,"deliberately corrupted version")
    current=cloud/"artifact-current.txt"; shutil.copy2(synced,current)
    record={"artifact_id":"itc275-local-demo","version":1,"sha256":digest,"timestamp_utc":utc_now(),"source":original.name,"environment":"two local folders, not S3","verified":sha256(synced)==digest,"bad_update_blocked":sha256(bad)!=digest,"restored":sha256(current)==digest}
    write_json(output/"week13_metadata.json",record)
    write_text(output/"week13_audit.log","copied v1; compared checksums; rejected corrupted bytes; restored v1")
    return experiment(**record)

def run_week14(output: Path) -> dict:
    return template(output,"week14_review.json",{"scanner_command":"RUN THE ACTUAL SCANNER FROM security-lab/README.md","scanner_version":None,"finding_and_line":None,"your_six_threats":[],"note":"This helper does not invoke a scanner."})

def run_week15(output: Path) -> dict:
    rows=compare_rows()
    for r in rows: r.update({"quality_result":"correct" if r["correct"] else "incorrect","error_category":"none" if r["correct"] else "misclassification","fallback_used":False,"cost_basis":"local execution; cloud charge not measured; electricity/hardware excluded"})
    write_csv(output/"week15_results.csv",rows)
    write_json(output/"week15_telemetry.json",{"timestamp_utc":utc_now(),"provider_mode":"local","model_id":"original-keyword","latency_ms":rows[0]["latency_ms"],"validation":"category produced; accuracy separately scored","fallback_used":False,"input_size":len(SYNTHETIC_TICKETS[0]["text"]),"output_size":len(rows[0]["prediction"]),"error_category":rows[0]["error_category"]})
    return experiment(configurations=2,cloud_cost_measured=False)

def run_week16(output: Path) -> dict:
    return template(output,"week16_capstone_check.json",{"clean_folder_test_command":"RUN YOUR COMMAND IN A CLEAN FOLDER","clean_folder_test_result":None,"security_scan_result":None,"normal_and_failure_demo":None,"cost_measurements_and_estimates":None,"note":"This checklist does not run tests, inspect your project, scan secrets or certify a capstone."})

RUNNERS=dict(zip(range(3,17),(run_week03,run_week04,run_week05,run_week06,run_week07,run_week08,run_week09,run_week10,run_week11,run_week12,run_week13,run_week14,run_week15,run_week16)))

def run_week(week: int, output_root: Path, label: str|None=None) -> dict:
    if week not in RUNNERS: raise ValueError(f"No helper for source activity {week}")
    output=output_root/(label or f"week{week:02d}"); output.mkdir(parents=True,exist_ok=True)
    result=RUNNERS[week](output)
    write_json(output/"run-summary.json",{"source_activity":week,"course_week":(week+1)//2,"lab":1 if week%2 else 2,"timestamp_utc":utc_now(),**result})
    return result

def main() -> int:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--week",type=int,choices=sorted(RUNNERS),help=argparse.SUPPRESS)
    parser.add_argument("--course-week",type=int,choices=range(2,9)); parser.add_argument("--lab",type=int,choices=(1,2))
    parser.add_argument("--all",action="store_true"); parser.add_argument("--output",type=Path,default=Path("lab-output"))
    args=parser.parse_args()
    if (args.course_week is None)!=(args.lab is None): parser.error("Use --course-week and --lab together")
    if sum((args.all,args.week is not None,args.course_week is not None))!=1: parser.error("Choose exactly one: --all, or --course-week N --lab N")
    weeks=([2*args.course_week-1+args.lab-1] if args.course_week else sorted(RUNNERS) if args.all else [args.week])
    summaries={}
    for source in weeks:
        week,lab=(source+1)//2,1 if source%2 else 2
        summaries[f"Week {week} Lab {lab}"]=run_week(source,args.output,f"week{week:02d}_lab{lab}")
    print(json.dumps(summaries,indent=2)); return 0

if __name__=="__main__": raise SystemExit(main())
