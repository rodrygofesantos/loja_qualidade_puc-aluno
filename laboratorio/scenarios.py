from dataclasses import dataclass


# Mapa minimo usado pelo Gate para relacionar um identificador a um requisito.
# O catalogo descritivo fica somente no material do professor.
BUGS = {
    "BUG-001": {"requirement": "REQ-CUP-001"},
    "BUG-002": {"requirement": "REQ-CUP-002"},
    "BUG-003": {"requirement": "REQ-EST-001"},
    "BUG-004": {"requirement": "REQ-PED-001"},
    "BUG-005": {"requirement": "REQ-PED-002"},
}


@dataclass(frozen=True)
class ScenarioPolicy:
    code: str
    bugs: frozenset[str]

    def has(self, bug_id):
        return bug_id in self.bugs


def policy_for(scenario):
    bugs = scenario.bug_ids if hasattr(scenario, "bug_ids") else scenario
    code = getattr(scenario, "code", "ad-hoc")
    return ScenarioPolicy(code=code, bugs=frozenset(bugs))

