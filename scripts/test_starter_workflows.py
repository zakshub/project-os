#!/usr/bin/env python3
"""
Executes the actual `run:` shell steps from all 4 starter GitHub Actions workflows
(`python-ci.yml`, `node-ts-ci.yml`, `go-ci.yml`, `static-docs-ci.yml`) against
minimal temporary fixture projects to prove every starter workflow really works.

Usage:
  python3 scripts/test_starter_workflows.py --target all
  python3 scripts/test_starter_workflows.py --target python
  python3 scripts/test_starter_workflows.py --target node-ts
  python3 scripts/test_starter_workflows.py --target go
  python3 scripts/test_starter_workflows.py --target static-docs
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WF_DIR = ROOT / "templates" / "workflows"


def load_workflow_steps(wf_name: str) -> list[tuple[str, str]]:
    import yaml  # type: ignore

    data = yaml.safe_load((WF_DIR / wf_name).read_text(encoding="utf-8"))
    steps_out: list[tuple[str, str]] = []
    for job in data["jobs"].values():
        for step in job["steps"]:
            if "run" in step:
                steps_out.append((step.get("name", "unnamed"), step["run"]))
    return steps_out


def run_steps(cwd: Path, steps: list[tuple[str, str]], skip_names: set[str] | None = None) -> None:
    skip_names = skip_names or set()
    for name, script in steps:
        if name in skip_names:
            print(f"  [SKIP] {name}")
            continue
        print(f"  [RUN ] {name}")
        res = subprocess.run(
            ["bash", "-euo", "pipefail", "-c", script],
            cwd=str(cwd),
            text=True,
            capture_output=True,
            check=False,
        )
        if res.returncode != 0:
            print(f"  [FAIL] {name} (exit {res.returncode})")
            if res.stdout:
                print("--- STDOUT ---\n" + res.stdout)
            if res.stderr:
                print("--- STDERR ---\n" + res.stderr)
            raise RuntimeError(f"Step failed: {name}")
        if res.stdout.strip():
            for ln in res.stdout.strip().splitlines()[-3:]:
                print(f"         {ln}")


def test_python() -> None:
    print("=== Testing starter workflow: python-ci.yml ===")
    with tempfile.TemporaryDirectory(prefix="wf-python-") as tmp:
        d = Path(tmp)
        (d / "pyproject.toml").write_text(
            '[build-system]\nrequires = ["setuptools"]\nbuild-backend = "setuptools.build_meta"\n\n'
            '[project]\nname = "sample-app"\nversion = "0.1.0"\nrequires-python = ">=3.10"\n\n'
            '[tool.setuptools.packages.find]\nwhere = ["src"]\n',
            encoding="utf-8",
        )
        (d / "src" / "sample_app").mkdir(parents=True)
        (d / "src" / "sample_app" / "__init__.py").write_text(
            "def add(a: int, b: int) -> int:\n    return a + b\n", encoding="utf-8"
        )
        (d / "tests").mkdir()
        (d / "tests" / "test_sample.py").write_text(
            "from sample_app import add\n\ndef test_add():\n    assert add(2, 3) == 5\n",
            encoding="utf-8",
        )
        steps = load_workflow_steps("python-ci.yml")
        run_steps(d, steps)
    print("PASS: python-ci.yml")


def test_node_ts() -> None:
    print("=== Testing starter workflow: node-ts-ci.yml ===")
    with tempfile.TemporaryDirectory(prefix="wf-node-") as tmp:
        d = Path(tmp)
        (d / "package.json").write_text(
            json.dumps(
                {
                    "name": "sample-node-app",
                    "version": "0.1.0",
                    "scripts": {
                        "lint": "node -e 'console.log(\"lint ok\")'",
                        "typecheck": "node -e 'console.log(\"typecheck ok\")'",
                        "test": "node --test tests/sample.test.js",
                        "build": "node -e 'console.log(\"build ok\")'",
                    },
                },
                indent=2,
            ),
            encoding="utf-8",
        )
        (d / "tests").mkdir()
        (d / "tests" / "sample.test.js").write_text(
            "const test = require('node:test');\n"
            "const assert = require('node:assert/strict');\n"
            "test('math works', () => { assert.equal(2 + 2, 4); });\n",
            encoding="utf-8",
        )
        steps = load_workflow_steps("node-ts-ci.yml")
        run_steps(d, steps)
    print("PASS: node-ts-ci.yml")


def test_go() -> None:
    print("=== Testing starter workflow: go-ci.yml ===")
    if not shutil.which("go"):
        raise RuntimeError("`go` binary not found in PATH")
    with tempfile.TemporaryDirectory(prefix="wf-go-") as tmp:
        d = Path(tmp)
        (d / "go.mod").write_text("module example.com/samplego\n\ngo 1.22\n", encoding="utf-8")
        (d / "main.go").write_text(
            'package main\n\nimport "fmt"\n\n'
            'func Add(a, b int) int {\n\treturn a + b\n}\n\n'
            'func main() {\n\tfmt.Println(Add(1, 2))\n}\n',
            encoding="utf-8",
        )
        (d / "main_test.go").write_text(
            'package main\n\nimport "testing"\n\n'
            'func TestAdd(t *testing.T) {\n\tif Add(2, 3) != 5 {\n\t\tt.Fatalf("expected 5")\n\t}\n}\n',
            encoding="utf-8",
        )
        steps = load_workflow_steps("go-ci.yml")
        run_steps(d, steps)
    print("PASS: go-ci.yml")


def test_static_docs() -> None:
    print("=== Testing starter workflow: static-docs-ci.yml ===")
    with tempfile.TemporaryDirectory(prefix="wf-static-") as tmp:
        d = Path(tmp)
        (d / "README.md").write_text("# Sample Docs\n\nSee [Guide](./docs/guide.md).\n", encoding="utf-8")
        (d / "docs").mkdir()
        (d / "docs" / "guide.md").write_text("# Guide\n\nAll good.\n", encoding="utf-8")
        (d / "config.yml").write_text("site: sample\nenabled: true\n", encoding="utf-8")
        (d / "index.html").write_text("<!doctype html><html><body><h1>Hi</h1></body></html>\n", encoding="utf-8")
        (d / "package.json").write_text(
            json.dumps(
                {
                    "name": "sample-static-site",
                    "version": "0.1.0",
                    "scripts": {"build": "node -e 'console.log(\"static build ok\")'"},
                },
                indent=2,
            ),
            encoding="utf-8",
        )
        # Copy the starter workflow into .github/workflows/ci.yml to verify zero self-false-positives
        (d / ".github" / "workflows").mkdir(parents=True)
        shutil.copy2(WF_DIR / "static-docs-ci.yml", d / ".github" / "workflows" / "ci.yml")
        steps = load_workflow_steps("static-docs-ci.yml")
        run_steps(d, steps)
    print("PASS: static-docs-ci.yml")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--target",
        choices=["all", "python", "node-ts", "go", "static-docs"],
        default="all",
    )
    args = parser.parse_args()

    runners = {
        "python": test_python,
        "node-ts": test_node_ts,
        "go": test_go,
        "static-docs": test_static_docs,
    }
    targets = list(runners.keys()) if args.target == "all" else [args.target]
    for t in targets:
        runners[t]()
    print(f"\nALL REQUESTED STARTER WORKFLOW TESTS PASSED ({', '.join(targets)})!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
