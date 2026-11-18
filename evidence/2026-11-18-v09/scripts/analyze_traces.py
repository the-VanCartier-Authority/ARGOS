import collections,csv,hashlib,json
from pathlib import Path
W=Path(__file__).resolve().parent
out=W/'analysis';out.mkdir(exist_ok=True)
reports={}
for label,folder in [('v0.7',W/'baseline'),('v0.8',W/'private-v08-output')]:
 summary_paths=list(folder.rglob('argos_task_result.json'))
 trace_paths=list(folder.rglob('*ATIF*15589.json')) or list(folder.rglob('trace_fastapi_15589.json'))
 assert len(summary_paths)==len(trace_paths)==1,(label,summary_paths,trace_paths)
 summary=json.loads(summary_paths[0].read_bytes()); raw=trace_paths[0].read_bytes();trace=json.loads(raw)
 rows=[];counts=collections.Counter();nudge_count=0;first_edit=None
 for s in trace['steps']:
  calls=s.get('tool_calls') or [];metrics=s.get('metrics') or {};tokens=metrics.get('completion_tokens',0)
  message=s.get('message','');nudge=s['source']=='system' and ('previous response reached' in message or 'continue' in message.lower())
  nudge_count+=nudge
  for c in calls:counts[c['function_name']]+=1
  if first_edit is None and any(c['function_name'] in {'edit_file','write_file'} for c in calls): first_edit=s['step_id']
  rows.append({'version':label,'step_id':s['step_id'],'source':s['source'],'completion_tokens':tokens,'prompt_tokens':metrics.get('prompt_tokens',0),'at_2048':tokens==2048,'continuation_nudge':nudge,'tool_names':';'.join(c['function_name'] for c in calls),'arguments':json.dumps([c.get('arguments') for c in calls],ensure_ascii=False),'message':message,'observation':json.dumps(s.get('observation'),ensure_ascii=False)})
 with (out/f'{label}_events_tokens.csv').open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
 reports[label]={'summary':summary,'trace_sha256':hashlib.sha256(raw).hexdigest(),'trace_file':str(trace_paths[0].relative_to(W)),'tool_counts':dict(counts),'saturation_steps':[r['step_id'] for r in rows if r['at_2048']],'nudge_count':nudge_count,'first_edit_step':first_edit,'final_metrics':trace['final_metrics'],'agent_steps':[r['step_id'] for r in rows if r['source']=='agent']}
(out/'v07_v08_comparison.json').write_text(json.dumps(reports,indent=2,ensure_ascii=False)+'\n')
for label,r in reports.items():print(label,json.dumps({k:v for k,v in r.items() if k!='summary'},ensure_ascii=False));print(json.dumps(r['summary'],indent=2))
