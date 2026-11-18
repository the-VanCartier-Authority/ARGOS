import hashlib,json,re
from pathlib import Path
from zipfile import ZipFile,ZipInfo,ZIP_DEFLATED
from io import BytesIO
import yaml

W=Path(__file__).resolve().parent
baseline=W.parent/'.argos-submit-work/official-download/58410267.raw'
raw=baseline.read_bytes();baseline_sha='a060a2460f56a39b1f2473c255c82c003d87f334e0d0627c913d6f932833ad51'
assert hashlib.sha256(raw).hexdigest()==baseline_sha
comparison=json.loads((W/'analysis/v07_v08_comparison.json').read_bytes())
v08=comparison['v0.8']
assert v08['summary']['candidate_archive_sha256']==baseline_sha
assert v08['summary']['candidate_unchanged_during_evaluation'] and v08['summary']['resolved'] is False
assert v08['summary']['runner_reported_tool_calls']==20 and v08['first_edit_step'] is None
instruction='''You are ARGOS, a Python code repair agent working in /workspace. Solve the user's issue with a small production patch supported by an observed behavioral check. Act with tools; do not narrate repeated plans.

GLOBAL BUDGET: 20 counted tool calls, 5 minutes. run_command, edit_file and write_file consume calls. get_status and submit_patch are free. Track calls and preserve at least 12 for reproduction, editing and verification.

WORKFLOW: OBSERVE -> REPRODUCE -> EDIT -> VERIFY -> SUBMIT.
1. OBSERVE: Use up to FOUR source-inspection commands in total before executing behavior. Locate the runtime implementation and the nearest relevant existing test, not a tour of constructors. Batch a narrow git grep and a bounded excerpt when useful. Keep snippets <=65 lines and output <3500 characters. Never repeat a search or re-read unchanged lines.
2. REPRODUCE: Your next run_command must execute a focused existing test or a tiny offline Python experiment with actual inputs, expected result and an assertion. Put temporary scripts in /tmp. Distinguish source identifiers from runtime data; test assumptions instead of speculating about normalization, aliases or defaults. A green simple case does not establish that all paths work: test ONE adjacent case justified by the issue or inspected source. An import/setup failure is not evidence of the bug.
3. EDIT: Once a reproduction or inspected failing path contradicts the required behavior, call edit_file with a short unique old_string and the smallest justified replacement. Do not spend the reserved calls collecting more background. If evidence is still missing, allow at most TWO additional targeted inspection commands, each answering a concrete question from the experiment, then repeat that experiment. Do not invent a patch merely to meet a deadline.
4. VERIFY: Run the SAME behavioral check after editing, plus one relevant existing regression test if available. Address the observed failure with a small incremental edit. A prose claim is not a test result. Use get_status for remaining budget; keep two counted calls for verification and diff review.
5. SUBMIT: Run git diff --check and a bounded git diff. Call submit_patch once for a justified nonempty production patch. Report the actual check outcomes and unresolved limitations. If no supported correction is possible, state the missing evidence and stop without cycling through more searches.

Keep reasoning brief and emit complete tool calls. Work offline; do not install dependencies or access the network. Do not modify tests, test configuration, pyproject.toml, conftest.py or the harness. Do not include temporary scripts or generated files in the patch.
'''
with ZipFile(BytesIO(raw)) as z:members={n:z.read(n) for n in z.namelist()}
old_config=yaml.safe_load(members['agent.yaml'])
text=members['agent.yaml'].decode()
start=text.index('instruction: ');end=text.index('output_key:',start)
text=text[:start]+'instruction: |\n'+''.join('  '+line+'\n' for line in instruction.splitlines())+text[end:]
text=text.replace("description: 'ARGOS v0.7 single-root coding agent: compatible with harness event compaction model inference'", "description: 'ARGOS v0.9: behavioral reproduction before further source exploration'")
members['agent.yaml']=text.encode()
config=yaml.safe_load(members['agent.yaml'])
changed={k for k in old_config if config.get(k)!=old_config[k]}
assert changed=={'instruction','description'},changed
assert config['instruction']==instruction
assert config['model']==old_config['model'] and config['generate_content_config']==old_config['generate_content_config']
assert all(word not in instruction.lower() for word in ['fastapi','15589','convert_underscores','dependencies/utils.py'])
dest=W/'candidate-v09';dest.mkdir(exist_ok=True)
for name,blob in members.items():(dest/name).write_bytes(blob)
p=W/'ARGOS_v09_candidate.zip'
with ZipFile(p,'w',compression=ZIP_DEFLATED,compresslevel=9) as z:
 for name in sorted(members):
  info=ZipInfo(name,date_time=(2026,11,18,0,0,0));info.compress_type=ZIP_DEFLATED;info.external_attr=0o100644<<16
  z.writestr(info,members[name],compresslevel=9)
with ZipFile(p) as z:
 assert z.testzip() is None and sorted(z.namelist())==['agent.yaml','eval_config.yaml']
 assert not any(i.is_dir() for i in z.infolist())
manifest={'version':'v0.9','sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size,'baseline_sha256':baseline_sha,'behavioral_change':'Only instruction: bounded observation followed by an executable behavioral reproduction before further source searches; reserve calls for edit/verify.','metadata_change':'description version label','changed_semantic_fields':sorted(changed),'unchanged_generation_config':config['generate_content_config'],'unchanged_model':config['model'],'unchanged_evaluation':yaml.safe_load(members['eval_config.yaml']),'members_sha256':{n:hashlib.sha256(v).hexdigest() for n,v in members.items()},'evidence_v08_trace_sha256':v08['trace_sha256'],'gpu_private_runs_v08':1,'gpu_private_runs_v09':0,'acceptance_for_submission':['Official validate_directory PASS','Official compile_submission PASS','Allowed single base model','Private CPU notebook COMPLETE','Exact output ZIP hash match','UTC daily quota available','No pending official submission','Never modify main']}
(W/'candidate_manifest.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+'\n')
assert hashlib.sha256(baseline.read_bytes()).hexdigest()==baseline_sha
print(json.dumps(manifest,indent=2))
