#!/usr/bin/env python3
"""Validador local da entrega do Projeto Final.

Confere SOMENTE existência, formato e consistência interna dos arquivos.
NAO atribui nota e NAO avalia a qualidade do conteudo.

Usos:
  python tools/validar_entrega.py --atribuicao MATRICULA   # mostra requisitos e modulo atribuidos
  python tools/validar_entrega.py --iniciar                # cria entrega/ a partir de entrega_modelo/
  python tools/validar_entrega.py --historico              # grava entrega/evidencias/historico_git.txt (usa git)
  python tools/validar_entrega.py                          # valida ./entrega
  python tools/validar_entrega.py --pasta CAMINHO          # valida outra pasta
  python tools/validar_entrega.py --zip MATRICULA SOBRENOME  # valida e gera PF-MATRICULA-SOBRENOME.zip

Requer apenas Python 3.12+ (biblioteca padrao).
"""
import argparse
import hashlib
import json
import re
import shutil
import sys
import zipfile
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

SEED = 20260615
EXERCISE_START = datetime(2026, 12, 10, 0, 0)
DEADLINE = datetime(2026, 12, 20, 23, 59)
REQUIREMENTS = [
    "REQ-CAT-001", "REQ-CAR-001", "REQ-CUP-001", "REQ-CUP-002",
    "REQ-EST-001", "REQ-PED-001", "REQ-PED-002", "REQ-PAG-001",
]
MODULES = ["checkout", "cupons", "carrinho", "estoque", "pagamento"]
CANDIDATES = ["CAND-A", "CAND-B", "CAND-C"]
ZIP_NAME = re.compile(r"^PF-[0-9A-Za-z]{4,20}-[a-z]{2,40}\.zip$")
PLACEHOLDER = re.compile(r"<<[^>]*>>")
ID_PATTERNS = {"RUN": re.compile(r"RUN-[0-9a-f]{32}"), "GATE": re.compile(r"GATE-[0-9a-f]{32}"), "DATA": re.compile(r"DATA-[0-9a-f]{32}")}

REQUIRED_FILES = [
    "00_identificacao.md",
    "01_dados_indicadores.md",
    "02_modelo_risco.md",
    "03_casos_ia/prompt_completo.txt",
    "03_casos_ia/resposta_bruta.txt",
    "03_casos_ia/casos.json",
    "03_casos_ia/revisao_humana.md",
    "04_cobertura_gate.md",
    "05_decisao_release.md",
    "06_ia_etica.md",
    "evidencias/evidencias.json",
    "evidencias/historico_git.txt",
]
RECOMMENDED_FILES = ["evidencias/evidencias_pos_reset.json"]
IDENTIFICATION_FIELDS = [
    "Nome", "Matrícula", "Sistema operacional", "Versão do sistema operacional", "Versão do Python",
    "Cenário", "Semente", "Data e hora de início", "Requisitos atribuídos", "Módulo atribuído",
    "Ferramenta de IA", "Versão da ferramenta de IA", "Data de uso da IA",
]
WORD_LIMITS = {
    "01_dados_indicadores.md": 900, "02_modelo_risco.md": 600, "04_cobertura_gate.md": 900,
    "05_decisao_release.md": 700, "06_ia_etica.md": 1100, "03_casos_ia/revisao_humana.md": 700,
}
CRITICAL_QUESTIONS = 8


def assignment(matricula):
    digest = hashlib.sha256(f"PF2026:{matricula.strip().lower()}".encode("utf-8")).digest()
    first = digest[0] % len(REQUIREMENTS)
    second = (first + 1 + digest[1] % (len(REQUIREMENTS) - 1)) % len(REQUIREMENTS)
    return REQUIREMENTS[first], REQUIREMENTS[second], MODULES[digest[2] % len(MODULES)]


class Report:
    def __init__(self):
        self.rows = []

    def add(self, level, where, message):
        self.rows.append((level, where, message))

    def ok(self, where, message):
        self.add("OK", where, message)

    def warn(self, where, message):
        self.add("AVISO", where, message)

    def error(self, where, message):
        self.add("ERRO", where, message)

    @property
    def errors(self):
        return sum(1 for row in self.rows if row[0] == "ERRO")

    def print(self):
        for level, where, message in self.rows:
            print(f"[{level:5}] {where}: {message}")
        warns = sum(1 for row in self.rows if row[0] == "AVISO")
        print(f"\nResumo: {self.errors} erro(s), {warns} aviso(s). Esta validacao NAO atribui nota.")
        if self.errors:
            print("Corrija os ERROS antes de entregar. AVISOS merecem sua atencao, mas nao impedem a entrega.")
        else:
            print("Estrutura e formato conferem. A qualidade do conteudo sera avaliada pela RUBRICA.md.")


def read(path):
    return path.read_text(encoding="utf-8", errors="replace")


def words(text):
    return len(re.findall(r"\w+", PLACEHOLDER.sub("", text)))


def parse_fields(text):
    fields = {}
    for match in re.finditer(r"^\s*[-*]?\s*\*\*([^*:]+):\*\*\s*(.*)$", text, flags=re.M):
        fields[match.group(1).strip()] = match.group(2).strip()
    return fields


def sections(text, level="###"):
    parts = re.split(rf"^{level}\s+(.+)$", text, flags=re.M)
    return {parts[i].strip(): parts[i + 1] for i in range(1, len(parts) - 1, 2)}


def check_files(folder, report):
    for name in REQUIRED_FILES:
        path = folder / name
        if not path.is_file():
            report.error(name, "arquivo obrigatorio ausente.")
        elif path.stat().st_size == 0:
            report.error(name, "arquivo vazio.")
        else:
            report.ok(name, "presente.")
    for name in RECOMMENDED_FILES:
        if not (folder / name).is_file():
            report.warn(name, "arquivo recomendado ausente (necessario para o criterio correspondente, salvo falha documentada).")
    for path in folder.rglob("*"):
        if path.is_file() and path.suffix == ".md" or path.is_file() and path.suffix == ".txt":
            if PLACEHOLDER.search(read(path)) and path.name != "LEIA-ME.md":
                report.error(str(path.relative_to(folder)), "ainda contem marcadores <<PREENCHER ...>>.")
    big = [p for p in folder.rglob("*") if p.is_file() and p.stat().st_size > 5_000_000]
    for path in big:
        report.warn(str(path.relative_to(folder)), "arquivo maior que 5 MB; reduza imagens.")
    for forbidden in (".venv", "db.sqlite3", ".local"):
        if (folder / forbidden).exists():
            report.error(forbidden, "nao inclua ambiente virtual, banco ou segredos locais na entrega.")


def check_identification(folder, report):
    path = folder / "00_identificacao.md"
    if not path.is_file():
        return {}, None
    fields = parse_fields(read(path))
    for name in IDENTIFICATION_FIELDS:
        value = fields.get(name, "")
        if not value or PLACEHOLDER.search(value):
            report.error("00_identificacao.md", f"campo obrigatorio vazio: {name}.")
    if fields.get("Semente") and fields["Semente"] != str(SEED):
        report.error("00_identificacao.md", f"Semente deve ser {SEED}; encontrado {fields['Semente']!r}.")
    python = fields.get("Versão do Python", "")
    if python and not re.fullmatch(r"3\.(12|13|14)\.\d+", python):
        report.warn("00_identificacao.md", f"Versão do Python {python!r} fora do formato 3.12/3.13/3.14.x (ex.: 3.13.2).")
    started = None
    value = fields.get("Data e hora de início", "")
    if value:
        try:
            started = datetime.fromisoformat(value.replace("Z", "")[:19])
            if not EXERCISE_START <= started <= DEADLINE:
                report.warn("00_identificacao.md", "Data e hora de início fora da janela 10/12/2026 a 20/12/2026.")
        except ValueError:
            report.error("00_identificacao.md", "Data e hora de início deve estar em AAAA-MM-DDTHH:MM (ex.: 2026-12-10T14:05).")
    matricula = fields.get("Matrícula", "")
    if matricula and not PLACEHOLDER.search(matricula):
        r1, r2, module = assignment(matricula)
        assigned = fields.get("Requisitos atribuídos", "")
        found = sorted(set(re.findall(r"REQ-[A-Z]{3}-\d{3}", assigned)))
        if found != sorted([r1, r2]):
            report.error("00_identificacao.md", f"Requisitos atribuídos não conferem com a matrícula (use: python tools/validar_entrega.py --atribuicao {matricula}).")
        if fields.get("Módulo atribuído", "").strip().lower() != module:
            report.error("00_identificacao.md", "Módulo atribuído não confere com a matrícula.")
    return fields, matricula


def load_evidence(folder, report, name):
    path = folder / name
    if not path.is_file():
        return None
    try:
        document = json.loads(read(path))
        body = document["evidence"]
    except (json.JSONDecodeError, KeyError):
        report.error(name, "JSON invalido: gere o arquivo com 'python manage.py exportar_evidencias'.")
        return None
    canonical = json.dumps(body, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    if hashlib.sha256(canonical.encode("utf-8")).hexdigest() != document.get("sha256"):
        report.error(name, "impressao digital (sha256) nao confere: o arquivo foi editado depois de exportado.")
    else:
        report.ok(name, "JSON valido e impressao digital confere.")
    return body


def evidence_ids(body):
    ids = {"RUN": set(), "GATE": set(), "DATA": set()}
    per_candidate = {}
    for code, data in body["candidates"].items():
        runs = {e["run_id"] for e in data["executions"]}
        gates = {g["evaluation_id"] for g in data["gate_evaluations"]}
        per_candidate[code] = {"RUN": runs, "GATE": gates}
        ids["RUN"] |= runs
        ids["GATE"] |= gates
    ids["DATA"] |= {d["run_id"] for d in body["data_preparations"]}
    return ids, per_candidate


def check_ids(folder, report, bodies):
    known = {"RUN": set(), "GATE": set(), "DATA": set()}
    per_candidate = {code: {"RUN": set(), "GATE": set()} for code in CANDIDATES}
    for body in bodies:
        ids, per = evidence_ids(body)
        for kind in known:
            known[kind] |= ids[kind]
        for code, value in per.items():
            for kind in ("RUN", "GATE"):
                per_candidate.setdefault(code, {"RUN": set(), "GATE": set()})[kind] |= value[kind]
    for name in ("01_dados_indicadores.md", "04_cobertura_gate.md", "05_decisao_release.md", "03_casos_ia/revisao_humana.md"):
        path = folder / name
        if not path.is_file():
            continue
        text = read(path)
        for kind, pattern in ID_PATTERNS.items():
            for found in sorted(set(pattern.findall(text))):
                if found not in known[kind]:
                    report.error(name, f"{found} nao existe nos arquivos de evidencias da sua entrega.")
    gate_text_path = folder / "04_cobertura_gate.md"
    if gate_text_path.is_file():
        blocks = sections(read(gate_text_path))
        for code in CANDIDATES:
            block = next((v for k, v in blocks.items() if k.startswith(code)), None)
            if block is None:
                report.error("04_cobertura_gate.md", f"falta a secao '### {code}'.")
                continue
            for kind in ("RUN", "GATE"):
                cited = set(ID_PATTERNS[kind].findall(block))
                if not cited:
                    report.error("04_cobertura_gate.md", f"secao {code}: cite pelo menos um identificador {kind}-.")
                elif not cited & per_candidate.get(code, {}).get(kind, set()):
                    report.warn("04_cobertura_gate.md", f"secao {code}: os identificadores {kind}- citados nao pertencem a esse candidato nas evidencias.")


def check_cases(folder, report, matricula, bodies):
    path = folder / "03_casos_ia/casos.json"
    if not path.is_file():
        return
    try:
        payload = json.loads(read(path))
    except json.JSONDecodeError as exc:
        report.error("03_casos_ia/casos.json", f"JSON invalido: {exc.msg} (linha {exc.lineno}).")
        return
    try:
        from laboratorio.test_schema import PackageValidationError, validate_package
    except Exception as exc:  # pragma: no cover
        report.error("03_casos_ia/casos.json", f"nao foi possivel carregar o validador do schema ({exc}). Execute a partir da pasta do laboratorio.")
        return
    try:
        package = validate_package(payload)
    except PackageValidationError as exc:
        report.error("03_casos_ia/casos.json", f"fora do schema aceito: {exc}")
        return
    cases = package["cases"]
    if len(cases) != 2:
        report.error("03_casos_ia/casos.json", f"entregue exatamente 2 casos; encontrados {len(cases)}.")
    else:
        report.ok("03_casos_ia/casos.json", "2 casos no schema aceito.")
    if matricula:
        r1, r2, _ = assignment(matricula)
        got = sorted(case["requirement_id"] for case in cases)
        if got != sorted([r1, r2]):
            report.error("03_casos_ia/casos.json", f"os casos devem cobrir exatamente os requisitos atribuídos ({r1} e {r2}); encontrados {got}.")
    identifiers = [case["identifier"] for case in cases]
    mandatory_like = [i for i in identifiers if i.startswith("T-")]
    if mandatory_like:
        report.warn("03_casos_ia/casos.json", f"identificadores {mandatory_like} imitam a suite obrigatoria (T-...); use um prefixo proprio (ex.: IA-).")
    review = folder / "03_casos_ia/revisao_humana.md"
    if review.is_file():
        text = read(review)
        for identifier in identifiers:
            if identifier not in text:
                report.error("03_casos_ia/revisao_humana.md", f"falta a revisao do caso {identifier}.")
    for body in bodies[:1]:
        stored = {c["identifier"]: c for c in body.get("student_cases", [])}
        executed = {r["identifier"]: r for cand in body["candidates"].values() for e in cand["executions"] for r in e["case_results"]}
        for case in cases:
            item = stored.get(case["identifier"])
            if item is None:
                report.warn("evidencias/evidencias.json", f"caso {case['identifier']} nao aparece no banco local exportado (foi importado no aplicativo?).")
                continue
            if item["expected"] != case["expected"] or item["inputs"] != case["inputs"]:
                report.warn("03_casos_ia/casos.json", f"caso {case['identifier']}: entradas/esperado diferem do registrado no aplicativo; explique a revisao em revisao_humana.md.")
            if not item["reviewed"]:
                report.warn("evidencias/evidencias.json", f"caso {case['identifier']} nao foi marcado como revisado no aplicativo.")
            if case["identifier"] not in executed:
                report.warn("evidencias/evidencias.json", f"caso {case['identifier']} nao tem resultado de execucao nas evidencias.")
    for name in ("prompt_completo.txt", "resposta_bruta.txt"):
        file = folder / "03_casos_ia" / name
        if file.is_file() and len(read(file).strip()) < 200:
            report.warn(f"03_casos_ia/{name}", "conteudo muito curto (<200 caracteres): cole o texto completo.")


def check_ethics(folder, report):
    path = folder / "06_ia_etica.md"
    if not path.is_file():
        return
    blocks = sections(read(path), level="###")
    found = {}
    for title, body in blocks.items():
        match = re.match(r"P(\d+)\b", title)
        if match:
            found[int(match.group(1))] = body
    for number in range(1, CRITICAL_QUESTIONS + 1):
        if number not in found:
            report.error("06_ia_etica.md", f"falta a secao '### P{number}'.")
        elif words(found[number]) < 15:
            report.error("06_ia_etica.md", f"P{number}: resposta com menos de 15 palavras.")
    lgpd = read(path).lower()
    if "lgpd" not in lgpd:
        report.warn("06_ia_etica.md", "a sigla LGPD nao aparece no texto.")


def check_limits(folder, report):
    for name, limit in WORD_LIMITS.items():
        path = folder / name
        if path.is_file() and words(read(path)) > limit:
            report.warn(name, f"{words(read(path))} palavras (limite sugerido: {limit}); seja objetivo.")


def check_git(folder, report):
    path = folder / "evidencias/historico_git.txt"
    if not path.is_file():
        return
    commits = []
    for line in read(path).splitlines():
        parts = line.split("|", 3)
        if len(parts) >= 3:
            try:
                commits.append(datetime.fromisoformat(parts[1].strip()[:19].replace(" ", "T")))
            except ValueError:
                report.warn("evidencias/historico_git.txt", f"linha fora do formato 'hash|data|autor|mensagem': {line[:60]!r}")
    if len(commits) < 5:
        report.error("evidencias/historico_git.txt", f"{len(commits)} commit(s); o historico incremental e obrigatorio (>= 5 commits, um por etapa).")
    else:
        report.ok("evidencias/historico_git.txt", f"{len(commits)} commits.")
    outside = [c for c in commits if not EXERCISE_START <= c <= DEADLINE]
    if commits and len(outside) > 1:
        report.warn("evidencias/historico_git.txt", f"{len(outside)} commits fora da janela 10/12 a 20/12/2026 (o commit-base do laboratorio e esperado).")
    if len({c.replace(second=0) for c in commits}) < min(3, len(commits)):
        report.warn("evidencias/historico_git.txt", "quase todos os commits tem o mesmo minuto: o historico deve refletir o trabalho ao longo das etapas.")


def validate(folder):
    report = Report()
    check_files(folder, report)
    fields, matricula = check_identification(folder, report)
    bodies = [b for b in (load_evidence(folder, report, "evidencias/evidencias.json"), load_evidence(folder, report, "evidencias/evidencias_pos_reset.json")) if b]
    if bodies:
        first = bodies[0]
        env = first.get("environment", {})
        declared = fields.get("Versão do Python", "")
        if declared and env.get("python") and declared != env["python"]:
            report.warn("00_identificacao.md", f"Versão do Python declarada ({declared}) difere da registrada nas evidencias ({env['python']}).")
        if first["lab"]["seed"] != SEED:
            report.error("evidencias/evidencias.json", f"semente {first['lab']['seed']} diferente da oficial {SEED}.")
        check_ids(folder, report, bodies)
    check_cases(folder, report, matricula, bodies)
    check_ethics(folder, report)
    check_limits(folder, report)
    check_git(folder, report)
    return report


def make_zip(folder, matricula, sobrenome):
    name = f"PF-{matricula}-{sobrenome}.zip"
    if not ZIP_NAME.match(name):
        raise SystemExit(f"ERRO: nome de arquivo invalido: {name}. Use matricula alfanumerica e sobrenome em minusculas sem acento (ex.: PF-20261234-silva.zip).")
    target = ROOT / name
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(folder.rglob("*")):
            if path.is_file():
                archive.write(path, Path("entrega") / path.relative_to(folder))
    return target


def main():
    parser = argparse.ArgumentParser(description="Valida a estrutura da entrega (nao atribui nota).")
    parser.add_argument("--pasta", default=str(ROOT / "entrega"))
    parser.add_argument("--atribuicao", metavar="MATRICULA")
    parser.add_argument("--iniciar", action="store_true")
    parser.add_argument("--historico", action="store_true")
    parser.add_argument("--zip", nargs=2, metavar=("MATRICULA", "SOBRENOME"))
    args = parser.parse_args()
    if args.atribuicao:
        r1, r2, module = assignment(args.atribuicao)
        print(f"Requisitos atribuidos: {r1} e {r2}\nModulo atribuido: {module}")
        return 0
    if args.historico:
        import subprocess

        try:
            result = subprocess.run(["git", "log", "--date=iso-strict", "--pretty=format:%h|%ad|%an|%s"], cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace")
        except FileNotFoundError:
            print("ERRO: o Git nao esta instalado. Registre isso em 00_identificacao.md (veja a politica no AVALIACAO.md).")
            return 2
        if result.returncode:
            print("ERRO: esta pasta nao e um repositorio Git (execute 'git init' e faca commits).")
            return 2
        target = ROOT / "entrega/evidencias/historico_git.txt"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(result.stdout + "\n", encoding="utf-8")
        print(f"Historico gravado em {target} ({len(result.stdout.splitlines())} commits).")
        return 0
    if args.iniciar:
        source, target = ROOT / "entrega_modelo", ROOT / "entrega"
        created = 0
        for path in sorted(source.rglob("*")):
            if path.is_dir() or path.name.startswith("OPCIONAL_"):
                continue
            destination = target / path.relative_to(source)
            if destination.exists():
                continue
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, destination)
            created += 1
        print(f"entrega/ pronta: {created} arquivo(s) criado(s); arquivos existentes foram preservados.")
        print("Preencha os trechos <<PREENCHER ...>>.")
        return 0
    folder = Path(args.pasta)
    if not folder.is_dir():
        print(f"ERRO: pasta nao encontrada: {folder}. Crie-a com: python tools/validar_entrega.py --iniciar")
        return 2
    report = validate(folder)
    report.print()
    if args.zip and not report.errors:
        print(f"\nPacote gerado: {make_zip(folder, *args.zip)}")
    elif args.zip:
        print("\nPacote NAO gerado por causa dos erros acima.")
    return 1 if report.errors else 0


if __name__ == "__main__":
    sys.exit(main())
