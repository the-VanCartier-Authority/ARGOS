from pathlib import Path
from decimal import Decimal
from io import BytesIO
from zipfile import ZipFile
from copy import deepcopy
from datetime import datetime,timezone
import base64,difflib,hashlib,json,re
import nbformat as nbf
import yaml
W=Path(__file__).resolve().parent
TARGET='gemma-4-31b-it-qat-w4a16-ct';OLD='gemma-4-12b-it-qat-w4a16-ct'
known={58410267:('v0.8','a060a2460f56a39b1f2473c255c82c003d87f334e0d0627c913d6f932833ad51',W.parent/'.argos-submit-work/official-download/58410267.raw'),58524819:('v0.9','4a5f116d9778f9c9e17530959dee1d898c79239a437320e143a175d83c0803ae',W/'baseline-current-download/58524819.raw')}
rows=[json.loads((W/f'official-status-{r}.json').read_bytes()) for r in known]
evaluated=[r for r in rows if r['status']=='COMPLETE' and r['public_score'] is not None and r['error'] is None]
assert evaluated,'No officially evaluated baseline available'
selected=max(evaluated,key=lambda r:(Decimal(r['public_score']),-r['submission_id']))
base_version,base_sha,path=known[selected['submission_id']];baseline=path.read_bytes();sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(baseline)==base_sha
# Preserve exact baseline snapshots; the candidates of earlier cycles are read-only inputs.
base_dir=W/'baselines';base_dir.mkdir(exist_ok=True)
for ref,(version,digest,p) in known.items():
 b=p.read_bytes();assert sha(b)==digest;(base_dir/f'ARGOS_{version}_submission_{ref}.zip').write_bytes(b)
with ZipFile(BytesIO(baseline)) as z:
 assert z.testzip() is None and sorted(z.namelist())==['agent.yaml','eval_config.yaml']
 info=[deepcopy(i) for i in z.infolist()];members={i.filename:z.read(i) for i in info}
old_members=deepcopy(members)
needle=f'model: {OLD}\n'.encode();replacement=f'model: {TARGET}\n'.encode()
assert members['agent.yaml'].count(needle)==1
members['agent.yaml']=members['agent.yaml'].replace(needle,replacement,1)
a=yaml.safe_load(old_members['agent.yaml']);b=yaml.safe_load(members['agent.yaml'])
assert a['model']==OLD and b['model']==TARGET
assert {k for k in a.keys()|b.keys() if a.get(k)!=b.get(k)}=={'model'}
assert members['agent.yaml'].replace(replacement,needle,1)==old_members['agent.yaml']
assert members['eval_config.yaml']==old_members['eval_config.yaml']
readme=(W/'official-docs/HARNESS_README.md').read_text()
assert re.search(r'\*\*`'+re.escape(TARGET)+r'`\*\*.*Permitted in Kaggle competition submissions',readme)
(W/'candidate').mkdir(exist_ok=True)
for name,blob in members.items():(W/'candidate'/name).write_bytes(blob)
archive=W/'ARGOS_v10_31B_candidate.zip'
with ZipFile(archive,'w') as z:
 for item in info:z.writestr(item,members[item.filename])
with ZipFile(archive) as z:
 assert z.testzip() is None and sorted(z.namelist())==['agent.yaml','eval_config.yaml']
 assert all(not i.is_dir() for i in z.infolist())
change=''.join(difflib.unified_diff(old_members['agent.yaml'].decode().splitlines(True),members['agent.yaml'].decode().splitlines(True),fromfile=f'{base_version}/agent.yaml',tofile='v1.0/agent.yaml'))
(W/'model-only.diff').write_text(change)
selection={'observed_utc':datetime.now(timezone.utc).isoformat(),'candidates':rows,'selected_version':base_version,'selected_submission_id':selected['submission_id'],'selected_public_score':selected['public_score'],'selected_archive_sha256':base_sha,'selection_rule':'Highest public score among COMPLETE, error-free official submissions; earliest submission ID breaks a tie.'}
(W/'baseline-selection.json').write_text(json.dumps(selection,indent=2)+'\n')
manifest={'version':'v1.0','experimental_change':'model only','baseline_version':base_version,'baseline_submission_id':selected['submission_id'],'baseline_public_score':selected['public_score'],'baseline_sha256':base_sha,'sha256':sha(archive.read_bytes()),'bytes':archive.stat().st_size,'old_model':OLD,'model':TARGET,'changed_semantic_fields':['model'],'all_other_agent_bytes_unchanged':True,'eval_config_byte_identical':True,'tools':b['tools'],'generate_content_config':b['generate_content_config'],'evaluation':yaml.safe_load(members['eval_config.yaml']),'instruction_sha256':sha(b['instruction'].encode()),'members_sha256':{n:sha(x) for n,x in members.items()},'baseline_members_sha256':{n:sha(x) for n,x in old_members.items()},'official_harness_readme_sha256':sha(readme.encode()),'private_gpu_evaluations_this_cycle':0}
(W/'candidate_manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
# CPU validation uses the competition packages in the same pinned competition image.
prior=nbf.read(W.parent/'.argos-cycle-09/cpu-v09/ARGOS_v09_CPU_preflight.ipynb',4)
setup=prior.cells[1].source.split('ENCODED_CANDIDATES =',1)[0]
setup+=f'ENCODED_CANDIDATES = {[("v1.0",base64.b64encode(archive.read_bytes()).decode(),manifest["sha256"],1024)]!r}\n'
setup+='CANDIDATES = [(name,base64.b64decode(content,validate=True),digest,budget) for name,content,digest,budget in ENCODED_CANDIDATES]\n'
setup+=f'BASELINE_ARCHIVE = base64.b64decode({base64.b64encode(baseline).decode()!r},validate=True)\n'
setup+=f'EXPERIMENT = {manifest!r}\n'
body=(W.parent/'.argos-submit-work/release_cpu.py').read_text()
body=body.replace(f'MODEL = "{OLD}"',f'MODEL = "{TARGET}"')
body=body.replace('    config = yaml.safe_load(contents["agent.yaml"])', '''    with ZipFile(BytesIO(BASELINE_ARCHIVE)) as base:
        baseline_members = {name:base.read(name) for name in base.namelist()}
    assert sha(BASELINE_ARCHIVE) == EXPERIMENT["baseline_sha256"]
    base_config = yaml.safe_load(baseline_members["agent.yaml"])
    config = yaml.safe_load(contents["agent.yaml"])
    assert {key for key in config.keys() | base_config.keys() if config.get(key) != base_config.get(key)} == {"model"}
    assert contents["eval_config.yaml"] == baseline_members["eval_config.yaml"]
    assert contents["agent.yaml"].replace(MODEL.encode(), EXPERIMENT["old_model"].encode(), 1) == baseline_members["agent.yaml"]
    report["baseline_model_only_comparison"] = "PASS"
    report["instruction_sha256"] = sha(config["instruction"].encode())''')
body=body.replace('        report["compile_submission"] = "PASS"', '''        assert compiled.instruction == config["instruction"]
        assert compiled.generate_content_config.model_dump(exclude_none=True) == config["generate_content_config"]
        assert compiled.model.model == f"openai/{MODEL}"
        report["compiled_instruction_and_generation_preserved"] = True
        report["compiled_model_binding"] = compiled.model.model
        report["compile_submission"] = "PASS"''')
body=body.replace('    "wheel_sha256":wheel_sha256,','    "wheel_sha256":wheel_sha256,\n    "experiment":EXPERIMENT,')
(W/'release_cpu10.py').write_text(body)
nb=nbf.v4.new_notebook(cells=[nbf.v4.new_markdown_cell('# ARGOS v1.0 | Cambio exclusivo a Gemma 4 31B\n\nBase: '+base_version+' / submission '+str(selected['submission_id'])+' / puntuación '+selected['public_score']+'. Valida y compila en CPU, verifica que solo cambia model y genera submission.zip. Sin inferencia ni pruebas privadas GPU.'),nbf.v4.new_code_cell(setup),nbf.v4.new_code_cell(body)],metadata=prior.metadata)
for c in nb.cells:
 if c.cell_type=='code':compile(c.source,'<CPU v1.0>','exec')
nbf.validate(nb)
folder=W/'cpu-notebook';folder.mkdir(exist_ok=True);nbf.write(nb,folder/'ARGOS_v10_31B_CPU.ipynb')
meta=json.loads((W.parent/'.argos-cycle-09/cpu-v09/kernel-metadata.json').read_bytes());meta.update({'id':'jafs696/argos-v10-31b-cpu-preflight-20261121','title':'ARGOS v10 31B CPU Preflight 20261121','code_file':'ARGOS_v10_31B_CPU.ipynb'})
assert meta['is_private'] and not meta['enable_gpu'] and not meta['enable_internet'] and meta['machine_shape']=='None'
(folder/'kernel-metadata.json').write_text(json.dumps(meta,indent=2)+'\n')
print(json.dumps(manifest,indent=2));print(change)
