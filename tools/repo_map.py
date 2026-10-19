"""Offline AST symbol indexer for Python repositories."""
import argparse
import ast
import json
from pathlib import Path

EXCLUDED = {".git", ".venv", "venv", "__pycache__", "node_modules"}

def index_repo(root: Path) -> dict:
    root = Path(root).resolve()
    results = []
    for path in sorted(root.rglob("*.py")):
        if any(part in EXCLUDED for part in path.relative_to(root).parts):
            continue
        try:
            tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        except (SyntaxError, UnicodeError, OSError):
            continue
        symbols = [
            {"name": node.name, "kind": type(node).__name__, "line": node.lineno}
            for node in ast.walk(tree)
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))
        ]
        results.append({"path": str(path.relative_to(root)), "symbols": symbols})
    return {"files_indexed": len(results), "files": results}

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    result = index_repo(args.root)
    output = json.dumps(result, indent=2)
    if args.out:
        args.out.write_text(output + "\n", encoding="utf-8")
    else:
        print(output)
