"""The assessor-side model templates — faithful to handler.py, lint-clean, wired to the store.

The two model templates (Learner Lab and standard-account) are what a complete AT2 build looks
like. They embed handler.py inline, so these tests hold that copy to the single source, and hold
both to the brief: the writer uses the PROVIDED store through its export, never a table of its own.

Run from the lab-pack folder:  python -m pytest
"""
import subprocess
import sys
from pathlib import Path

import pytest
from cfnlint.decode.cfn_yaml import load

LAB = Path(__file__).resolve().parent.parent
HANDLER = LAB / "handler.py"
LEARNER_LAB = LAB / "microservice_learner_lab.yaml"
STANDARD = LAB / "microservice_standard.yaml"
TEMPLATES = [LEARNER_LAB, STANDARD]
STORE_EXPORT = {"Fn::ImportValue": {"Fn::Sub": "yat-audit-table-${EnvName}"}}


def _resources(path):
    return load(str(path))["Resources"]


def _writer(path):
    return next(r for r in _resources(path).values() if r["Type"] == "AWS::Lambda::Function")


@pytest.mark.parametrize("template", TEMPLATES, ids=lambda p: p.name)
def test_model_template_code_matches_handler(template):
    assert _writer(template)["Properties"]["Code"]["ZipFile"] == HANDLER.read_text(encoding="utf-8")


@pytest.mark.parametrize("template", TEMPLATES, ids=lambda p: p.name)
def test_model_template_passes_cfn_lint(template):
    cfn_lint = Path(sys.executable).parent / "cfn-lint"
    result = subprocess.run([str(cfn_lint), str(template)], capture_output=True, text=True)
    assert result.returncode == 0, result.stdout + result.stderr


@pytest.mark.parametrize("template", TEMPLATES, ids=lambda p: p.name)
def test_model_template_imports_the_provided_table(template):
    types = {r["Type"] for r in _resources(template).values()}
    assert "AWS::DynamoDB::Table" not in types
    assert _writer(template)["Properties"]["Environment"]["Variables"]["AUDIT_TABLE"] == STORE_EXPORT


def test_learner_lab_template_uses_labrole():
    resources = _resources(LEARNER_LAB)
    assert not any(r["Type"].startswith("AWS::IAM::") for r in resources.values())
    assert _writer(LEARNER_LAB)["Properties"]["Role"] == {
        "Fn::Sub": "arn:aws:iam::${AWS::AccountId}:role/LabRole"}
