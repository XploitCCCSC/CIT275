"""Measure your own synthetic JSONL cases against the loopback practice server."""
import argparse
import csv
import json
import time
import urllib.error
import urllib.request
from pathlib import Path


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--port',type=int,default=8765)
    parser.add_argument('--input',type=Path)
    parser.add_argument('--output',type=Path)
    parser.add_argument('--check-stopped',action='store_true')
    args=parser.parse_args()
    if not 1 <= args.port <= 65535:
        parser.error('Choose a port from 1 to 65535')
    base=f'http://127.0.0.1:{args.port}'
    opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
    if args.check_stopped:
        try:
            with opener.open(base+'/health',timeout=5) as response:
                print('Server still responds; stop it in the first terminal.')
            return 1
        except urllib.error.URLError as exc:
            if isinstance(exc.reason,ConnectionRefusedError):
                print('Connection refused: no listener accepted this local port.')
                return 0
            print('Could not confirm shutdown; timeout/other connection error is not proof.')
            return 2
    if not args.input or not args.output:
        parser.error('Provide --input your-cases.jsonl and --output a-new-results.csv')
    if args.output.exists():
        parser.error('Output already exists; choose a new filename to preserve earlier results')
    lines=[line for line in args.input.read_text(encoding='utf-8').splitlines() if line.strip()]
    if not 1 <= len(lines) <= 100:
        parser.error('Use 1 to 100 small synthetic cases')
    rows=[]
    for number,line in enumerate(lines,1):
        data=line.encode('utf-8')
        if len(data)>4096:
            parser.error('Each case must be at most 4096 bytes')
        request=urllib.request.Request(base+'/triage',data=data,headers={'Content-Type':'application/json'})
        start=time.perf_counter()
        try:
            try:
                response=opener.open(request,timeout=4)
            except urllib.error.HTTPError as error_response:
                response=error_response
            with response:
                status=response.code
                result=json.loads(response.read().decode('utf-8'))
            observation='accepted' if status==200 else 'rejected'
        except (urllib.error.URLError,OSError,ValueError):
            status=0;result={};observation='connection-or-response-error'
        elapsed=round((time.perf_counter()-start)*1000,6)
        # Do not copy raw input or response summaries into the CSV/log.
        rows.append({'request_id':number,'input_case':f'line-{number}','status':status,
                     'latency_ms':elapsed,'validation_result':observation,
                     'notes':'Measured local HTTP; check the expected result yourself',
                     'result_category':result.get('category','')})
        print(json.dumps(rows[-1],sort_keys=True))
    with args.output.open('x',newline='',encoding='utf-8') as handle:
        writer=csv.DictWriter(handle,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
    print('Saved actual observations. Add expected results and your analysis; this does not grade correctness.')
    return 0 if all(r['status'] for r in rows) else 2


if __name__=='__main__':
    raise SystemExit(main())
