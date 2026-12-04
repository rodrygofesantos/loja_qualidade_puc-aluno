from laboratorio.activity import build_activity_summary
from laboratorio.models import TestExecution


CHECKLIST_ITEMS = [
    {
        "key": "origem_e_qualidade_dos_dados",
        "label": "Origem e qualidade dos dados",
        "description": "Identifiquei que os dados são sintéticos e registrei limitações relevantes.",
    },
    {
        "key": "interpretacao_das_metricas",
        "label": "Interpretação das métricas",
        "description": "Diferenciei contagem, frequência, churn e densidade.",
    },
    {
        "key": "prioridade",
        "label": "Prioridade justificada",
        "description": "Relacionei a prioridade a risco, impacto e evidências observadas.",
    },
    {
        "key": "adequacao_dos_testes",
        "label": "Adequação dos testes",
        "description": "Revisei entradas, oráculos e relevância dos casos utilizados.",
    },
    {
        "key": "resultados_e_cobertura",
        "label": "Resultados e cobertura",
        "description": "Considerei resultados e o escopo real medido pela cobertura.",
    },
    {
        "key": "limites_da_predicao",
        "label": "Limites da predição",
        "description": "Não tratei estimativa estatística como causa ou certeza de falha.",
    },
    {
        "key": "evidencias_do_gate",
        "label": "Evidências do Gate",
        "description": "Confirmei que a avaliação representa o contexto atual.",
    },
    {
        "key": "registro_do_uso_da_ia",
        "label": "Registro do uso da IA",
        "description": "Registrei a ferramenta e as verificações humanas realizadas.",
    },
]

NARRATIVE_FIELDS = (
    "context",
    "data_decision",
    "priority",
    "visualization",
    "release_decision",
    "ai_tool",
    "human_checks",
)

SECTION_FIELDS = {
    "context_data": ("context", "data_decision"),
    "priority_evidence": ("priority", "visualization"),
    "decision": ("release_decision",),
    "ai": ("ai_tool", "human_checks"),
}


def _section_state(values):
    completed = sum(bool(value) for value in values)
    if completed == len(values):
        return {"status": "complete", "label": "Concluída"}
    if completed:
        return {"status": "current", "label": "Em andamento"}
    return {"status": "pending", "label": "Não iniciada"}


def compatible_report_executions(owner, state):
    return list(
        TestExecution.objects.filter(
            owner=owner,
            candidate=state.candidate,
            scenario=state.scenario,
            scenario_revision=state.scenario.revision,
            code_revision=state.candidate.code_revision,
            status=TestExecution.COMPLETED,
        ).order_by("-created_at", "-pk")
    )


def reviewed_case_evidence(owner, state):
    cases = list(
        owner.test_cases.filter(mandatory=False, reviewed=True)
        .exclude(identifier="T-CUP-ACEITE")
        .order_by("-updated_at", "-pk")[:2]
    )
    executions = compatible_report_executions(owner, state)
    evidence = []
    for case in cases:
        matched_result = None
        matched_run = None
        for execution in executions:
            matched_result = next(
                (
                    result
                    for result in execution.results
                    if result.get("identifier") == case.identifier
                    and result.get("revision") == case.revision
                ),
                None,
            )
            if matched_result:
                matched_run = execution
                break
        evidence.append({"case": case, "result": matched_result, "run": matched_run})
    return evidence


def build_report_workspace(owner, state, report):
    activity = build_activity_summary(owner, state)
    narrative_values = {
        field: bool((getattr(report, field, "") or "").strip())
        for field in NARRATIVE_FIELDS
    }
    checklist_values = {
        item["key"]: bool(report.checklist.get(item["key"]))
        for item in CHECKLIST_ITEMS
    }
    completed_items = sum(narrative_values.values()) + sum(checklist_values.values())
    total_items = len(NARRATIVE_FIELDS) + len(CHECKLIST_ITEMS)
    section_states = {
        name: _section_state([narrative_values[field] for field in fields])
        for name, fields in SECTION_FIELDS.items()
    }
    section_states["checklist"] = _section_state(list(checklist_values.values()))

    checklist = [
        {**item, "checked": checklist_values[item["key"]]}
        for item in CHECKLIST_ITEMS
    ]
    return {
        "candidate": state.candidate,
        "scenario": state.scenario,
        "tests": activity["tests"],
        "coverage": activity["coverage"],
        "latest_gate": activity["latest_gate"],
        "gate_current": activity["gate_current"],
        "gate_label": activity["gate_label"],
        "gate_kind": activity["gate_kind"],
        "gate_stale_reasons": activity["gate_stale_reasons"],
        "case_evidence": reviewed_case_evidence(owner, state),
        "checklist_items": checklist,
        "section_states": section_states,
        "completed_items": completed_items,
        "total_items": total_items,
        "completion_percent": round((completed_items / total_items) * 100),
        "has_content": bool(completed_items),
        "report_status": (
            "Pronto para revisão"
            if completed_items == total_items
            else "Em elaboração"
            if completed_items
            else "Não iniciado"
        ),
    }
