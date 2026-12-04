"""Exportacao de evidencias da maquina do aluno (somente leitura)."""
import hashlib
import json
import platform
import sys

from django.conf import settings
from django.utils import timezone

from laboratorio.data_pipeline import BASE_DATE, SEED
from laboratorio.models import Candidate, DataPreparationRun, GateEvaluation, RiskPrediction, TestExecution
from laboratorio.ml import load_artifact

FORMAT_VERSION = "1.0"
SCENARIO_NAME = "Loja Qualidade - cenario oficial do Projeto Final"


def _iso(value):
    return timezone.localtime(value).isoformat(timespec="seconds") if value else None


def _execution(execution):
    outcomes = {"passed": 0, "failed": 0, "not_run": 0}
    for result in execution.results:
        key = result.get("outcome", "not_run")
        outcomes[key] = outcomes.get(key, 0) + 1
    return {
        "run_id": execution.run_id,
        "created_at": _iso(execution.created_at),
        "status": execution.status,
        "scope_kind": execution.scope_kind,
        "case_count": len(execution.results),
        "outcomes": outcomes,
        "coverage_percent": execution.coverage_percent,
        "coverage_lines": execution.coverage_lines,
        "coverage_considered": execution.coverage_considered,
        "coverage_scope": execution.coverage_scope,
        "case_results": [
            {"identifier": r.get("identifier"), "revision": r.get("revision"), "outcome": r.get("outcome")}
            for r in execution.results
        ],
    }


def build_evidence(owner):
    try:
        _, metadata = load_artifact()
        model = {"model_version": metadata["model_version"], "libraries": metadata.get("libraries", {})}
    except RuntimeError as exc:
        model = {"model_version": None, "error": str(exc)}
    candidates = {}
    for candidate in Candidate.objects.select_related("scenario").order_by("code"):
        executions = TestExecution.objects.filter(owner=owner, candidate=candidate).order_by("created_at", "pk")
        gates = GateEvaluation.objects.filter(owner=owner, candidate=candidate).order_by("created_at", "pk")
        candidates[candidate.code] = {
            "scenario_code": candidate.scenario.code,
            "code_revision": candidate.code_revision,
            "changed_modules": candidate.changed_modules,
            "open_critical_defects": candidate.open_critical_defects,
            "declared_fixes": candidate.declared_fixes,
            "risk_scores": {
                p.module: p.score
                for p in RiskPrediction.objects.filter(candidate=candidate).order_by("module")
            },
            "executions": [_execution(e) for e in executions],
            "gate_evaluations": [
                {
                    "evaluation_id": g.evaluation_id,
                    "created_at": _iso(g.created_at),
                    "status": g.status,
                    "config_version": g.config.version,
                    "coverage_threshold": g.config.coverage_threshold,
                    "risk_threshold": g.config.risk_threshold,
                    "rules": [{"rule": r["rule"], "status": r["status"], "detail": r["detail"]} for r in g.rule_results],
                }
                for g in gates
            ],
        }
    cases = []
    for case in owner.test_cases.filter(mandatory=False).order_by("identifier"):
        cases.append({
            "identifier": case.identifier,
            "revision": case.revision,
            "reviewed": case.reviewed,
            "requirement_id": case.requirement_id,
            "description": case.description,
            "scenario_type": case.scenario_type,
            "operation": case.operation,
            "inputs": case.inputs,
            "expected": case.expected,
            "review_notes": case.review_notes,
        })
    body = {
        "format_version": FORMAT_VERSION,
        "generated_at": timezone.localtime().isoformat(timespec="seconds"),
        "environment": {
            "os": platform.system(),
            "os_release": platform.release(),
            "machine": platform.machine(),
            "python": platform.python_version(),
            "python_implementation": platform.python_implementation(),
        },
        "lab": {
            "scenario_name": SCENARIO_NAME,
            "seed": SEED,
            "base_date": BASE_DATE,
            "lab_revision": settings.LAB_REVISION,
            "time_zone": settings.TIME_ZONE,
        },
        "model": model,
        "data_preparations": [
            {"run_id": d.run_id, "created_at": _iso(d.created_at), "issues": d.issues, "decision_note": d.decision_note}
            for d in DataPreparationRun.objects.filter(owner=owner).order_by("created_at", "pk")
        ],
        "candidates": candidates,
        "student_cases": cases,
    }
    return body


def fingerprint(body):
    canonical = json.dumps(body, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def export_document(owner):
    body = build_evidence(owner)
    return {"evidence": body, "sha256": fingerprint(body)}
