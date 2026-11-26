"""The paste-ready Code: block — faithful, deployable, and carried by both workbooks.

Students do not get handler.py as a deployable artefact; they paste handler-code-block.yaml into
their own template so CloudFormation deploys the code inline. These tests hold that block to
handler.py (the single source), to CloudFormation's inline limit, and to the workbooks that
reproduce it — change one without the others and they fail.

Run from the lab-pack folder:  python -m pytest
"""
import subprocess
import sys
import zipfile
from pathlib import Path
from xml.etree import ElementTree

import yaml

LAB = Path(__file__).resolve().parent.parent
HANDLER = LAB / "handler.py"
CODE_BLOCK = LAB / "handler-code-block.yaml"
WORKBOOKS = [LAB.parent / f"AT2-Microservice-IaC-Implementation-{k}.docx"
             for k in ("Student", "Assessor")]

ZIPFILE_LIMIT = 4096  # CloudFormation's cap on inline Lambda code, in characters
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def _zipfile_text():
    return yaml.safe_load(CODE_BLOCK.read_text(encoding="utf-8"))["Code"]["ZipFile"]


def _paragraphs(docx):
    with zipfile.ZipFile(docx) as z:
        root = ElementTree.fromstring(z.read("word/document.xml"))
    return ["".join(t.text or "" for t in p.iter(f"{W}t")) for p in root.iter(f"{W}p")]


def test_code_block_matches_handler():
    assert _zipfile_text() == HANDLER.read_text(encoding="utf-8")


def test_code_block_within_zipfile_limit():
    assert len(_zipfile_text()) <= ZIPFILE_LIMIT


def test_code_block_pastes_into_a_valid_template(tmp_path):
    pasted = "".join(f"      {line}" if line.strip() else line
                     for line in CODE_BLOCK.read_text(encoding="utf-8").splitlines(keepends=True))
    template = tmp_path / "template.yaml"
    template.write_text(
        "AWSTemplateFormatVersion: '2010-09-09'\n"
        "Parameters:\n"
        "  LabRoleArn:\n"
        "    Type: String\n"
        "Resources:\n"
        "  AuditWriter:\n"
        "    Type: AWS::Lambda::Function\n"
        "    Properties:\n"
        "      Runtime: python3.12\n"
        "      Handler: index.handler\n"
        "      Role: !Ref LabRoleArn\n"
        + pasted,
        encoding="utf-8",
    )
    cfn_lint = Path(sys.executable).parent / "cfn-lint"
    result = subprocess.run([str(cfn_lint), str(template)],
                            capture_output=True, text=True)
    assert result.returncode == 0, result.stdout + result.stderr


def test_workbooks_carry_code_block():
    lines = CODE_BLOCK.read_text(encoding="utf-8").splitlines()
    for docx in WORKBOOKS:
        paras = _paragraphs(docx)
        assert any(paras[i:i + len(lines)] == lines for i in range(len(paras))), docx.name
