import hashlib
import json
import os
import platform
from datetime import datetime, timezone
from importlib.metadata import version
from io import BytesIO
from pathlib import Path
import stat
from tempfile import TemporaryDirectory
from zipfile import ZipFile

os.environ["CUDA_VISIBLE_DEVICES"] = ""
os.environ["LITELLM_LOCAL_MODEL_COST_MAP"] = "True"
os.environ["LITELLM_TELEMETRY"] = "False"
os.environ["OTEL_SDK_DISABLED"] = "true"

from adk_submission import ToolRegistry, compile_submission, validate_directory
from google.adk.models.lite_llm import LiteLlm
from swegemma.config import build_submission_limits

# Permitted model table in the competition HARNESS_README.md.
ALLOWED_MODEL_NAMES = ('gemma-4-12b-it-qat-w4a16-ct', 'gemma-4-31b-it-qat-w4a16-ct', 'gemma-4-e2b-it-qat-w4a16-ct', 'gemma-4-e4b-it-qat-w4a16-ct')
import yaml

WORK = Path("/kaggle/working")
WORK.mkdir(exist_ok=True)
artifact = WORK / "submission.zip"
receipt = WORK / "ARGOS_submission_preflight.json"
MODEL = "gemma-4-31b-it-qat-w4a16-ct"
TOOLS = ["run_command","edit_file","write_file","get_status","submit_patch"]
FILES = ["agent.yaml","eval_config.yaml"]

def sha(blob):
    return hashlib.sha256(blob).hexdigest()

def inert_tool(name):
    def inert(query: str = "") -> dict:
        raise RuntimeError("Compile-only stub. Execution is disabled.")
    inert.__name__ = name
    return inert

def inspect_and_compile(data, expected_sha, expected_budget, report):
    report["source_sha256"] = sha(data)
    assert report["source_sha256"] == expected_sha, "Candidate identity mismatch"
    with ZipFile(BytesIO(data)) as source:
        assert source.testzip() is None, "ZIP CRC failure"
        entries = source.infolist()
        assert sorted(i.filename for i in entries) == FILES, "Unexpected or duplicate ZIP members"
        assert all(not i.is_dir() and not stat.S_ISLNK(i.external_attr >> 16) for i in entries)
        contents = {entry.filename:source.read(entry) for entry in entries}
    with ZipFile(BytesIO(BASELINE_ARCHIVE)) as base:
        baseline_members = {name:base.read(name) for name in base.namelist()}
    assert sha(BASELINE_ARCHIVE) == EXPERIMENT["baseline_sha256"]
    base_config = yaml.safe_load(baseline_members["agent.yaml"])
    config = yaml.safe_load(contents["agent.yaml"])
    assert {key for key in config.keys() | base_config.keys() if config.get(key) != base_config.get(key)} == {"model"}
    assert contents["eval_config.yaml"] == baseline_members["eval_config.yaml"]
    assert contents["agent.yaml"].replace(MODEL.encode(), EXPERIMENT["old_model"].encode(), 1) == baseline_members["agent.yaml"]
    report["baseline_model_only_comparison"] = "PASS"
    report["instruction_sha256"] = sha(config["instruction"].encode())
    evaluation = yaml.safe_load(contents["eval_config.yaml"])["evaluation"]
    assert config["model"] == MODEL and MODEL in ALLOWED_MODEL_NAMES, "Model not permitted"
    assert config["tools"] == TOOLS and config["agent_class"] == "LlmAgent"
    assert not config.get("sub_agents") and config["name"] == "argos_core"
    assert config["generate_content_config"]["thinking_config"]["thinking_budget"] == expected_budget
    assert (evaluation["max_tool_calls"],evaluation["max_time_minutes"],evaluation["max_turns"]) == (20,5,50)
    report["members_sha256"] = {name:sha(blob) for name,blob in contents.items()}
    report["zip_integrity"] = "PASS"
    report["model"] = MODEL
    report["model_allowed"] = True
    report["evaluation"] = evaluation
    with TemporaryDirectory(prefix="argos-submission-cpu-") as temp:
        path = Path(temp)
        for name,blob in contents.items():
            (path / name).write_bytes(blob)
        limits,constraints = build_submission_limits()
        validate_directory(path,limits=limits)
        report["validate_directory"] = "PASS"
        registry = ToolRegistry()
        for name in TOOLS:
            registry.register(name,inert_tool(name))
        models = {MODEL:LiteLlm(model=f"openai/{MODEL}",api_base="http://127.0.0.1:8000/v1",api_key="compile-only")}
        compiled = compile_submission(submission_dir=path,tool_registry=registry,model_registry=models,
                                      limits=limits,generation_constraints=constraints)
        expected_tools = [tool if isinstance(tool,str) else getattr(tool,"name",getattr(tool,"__name__",None)) for tool in compiled.tools]
        assert type(compiled).__name__ == "LlmAgent" and compiled.name == "argos_core"
        assert expected_tools == TOOLS and not compiled.sub_agents
        assert compiled.generate_content_config.thinking_config.thinking_budget == expected_budget
        assert compiled.generate_content_config.max_output_tokens == 2048
        assert {file.name:sha(file.read_bytes()) for file in path.iterdir()} == report["members_sha256"]
        assert compiled.instruction == config["instruction"]
        assert compiled.generate_content_config.model_dump(exclude_none=True) == config["generate_content_config"]
        assert compiled.model.model == f"openai/{MODEL}"
        report["compiled_instruction_and_generation_preserved"] = True
        report["compiled_model_binding"] = compiled.model.model
        report["compile_submission"] = "PASS"
        report["compiled"] = {"name":compiled.name,"root":type(compiled).__name__,
            "tools":expected_tools,"thinking_budget":expected_budget,"max_output_tokens":2048}
    return data

result = {
    "timestamp_utc": datetime.now(timezone.utc).isoformat(),
    "python":platform.python_version(),
    "mode":"Kaggle CPU preflight",
    "packages":{key:version(key) for key in ("adk-submission","google-adk","google-genai","swegemma","adk-eval-core")},
    "wheel_sha256":wheel_sha256,
    "experiment":EXPERIMENT,
    "model_registry_allowlist":sorted(ALLOWED_MODEL_NAMES),
    "gpu":False,"inference":False,
    "candidates":[],
}
for name,data,digest,budget in CANDIDATES:
    attempt = {"version":name,"validate_directory":"NOT_RUN","compile_submission":"NOT_RUN"}
    result["candidates"].append(attempt)
    try:
        approved = inspect_and_compile(data,digest,budget,attempt)
    except Exception as exc:
        attempt["status"] = "FAILED"
        attempt["failure"] = f"{type(exc).__name__}: {exc}"
        print(json.dumps(attempt,ensure_ascii=False),flush=True)
        continue
    attempt["status"] = "PASS"
    artifact.write_bytes(approved)
    assert artifact.read_bytes() == data
    result.update({"status":"PASS","selected_version":name,"submission_sha256":sha(approved),
                   "submission_files":FILES,"submission_bytes":len(approved)})
    break
else:
    result["status"] = "FAILED"
receipt.write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
print(json.dumps(result,ensure_ascii=False,indent=2),flush=True)
assert result["status"] == "PASS"
