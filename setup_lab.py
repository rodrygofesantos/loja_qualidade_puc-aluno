#!/usr/bin/env python3
import argparse
import os
import socket
import subprocess
import sys
import time
from pathlib import Path


ROOT = Path(__file__).resolve().parent
VENV = ROOT / ".venv"
MIN_PYTHON = (3, 12)
MAX_PYTHON = (3, 14)
TIMEOUT_FACTOR = float(os.environ.get("LAB_TIMEOUT_FACTOR", "1"))
STEP_TIMEOUT = int(600 * TIMEOUT_FACTOR)


def fail(message):
    raise SystemExit(f"ERRO: {message}")


def check_python():
    found = sys.version.split()[0]
    if sys.version_info[:2] < MIN_PYTHON:
        fail(f"Python 3.12, 3.13 ou 3.14 e necessario; encontrado {found}. Instale uma versao compativel (python.org) e tente novamente.")
    if sys.version_info[:2] > MAX_PYTHON and os.environ.get("LAB_ALLOW_NEWER_PYTHON") != "1":
        fail(f"Python {found} e mais novo que o testado (3.12 a 3.14); as dependencias fixadas podem nao ter pacotes para ele. Instale o Python 3.14, 3.13 ou 3.12 e execute novamente.")


def environment_warnings():
    warnings = []
    path = str(ROOT)
    if "onedrive" in path.lower():
        warnings.append("A pasta esta dentro do OneDrive; a sincronizacao pode travar o banco e o .venv. Prefira uma pasta fora dele (ex.: C:\\lab).")
    if len(path) > 120:
        warnings.append(f"O caminho da pasta e longo ({len(path)} caracteres); no Windows isso pode estourar o limite de 260. Mova a pasta para um caminho curto.")
    if any(ord(ch) > 127 for ch in path):
        warnings.append("O caminho contem acentos; deve funcionar, mas se houver erro mova a pasta para um caminho simples.")
    return warnings


def venv_python():
    return VENV / ("Scripts/python.exe" if os.name == "nt" else "bin/python")


def _child_env():
    env = os.environ.copy()
    env.setdefault("PYTHONUTF8", "1")
    env.setdefault("PYTHONIOENCODING", "utf-8")
    env.setdefault("PYTHONUNBUFFERED", "1")
    return env


def run(command, *, timeout=None, check=True, hint=None):
    try:
        return subprocess.run([str(piece) for piece in command], cwd=ROOT, shell=False, check=check, timeout=timeout, env=_child_env())
    except subprocess.TimeoutExpired as exc:
        fail(f"Tempo limite excedido ao executar {' '.join(map(str, command))}. Maquina lenta? Defina LAB_TIMEOUT_FACTOR=3 e repita (o preparo e retomavel).")
    except subprocess.CalledProcessError as exc:
        message = f"Comando falhou (codigo {exc.returncode}): {' '.join(map(str, command))}"
        if hint:
            message += f"\nDica: {hint}"
        fail(message)


def ensure_venv():
    if not venv_python().exists():
        print("Criando ambiente virtual local em .venv ...")
        run([sys.executable, "-m", "venv", VENV], hint="no Ubuntu/Debian instale o modulo venv: sudo apt install python3-venv. No Windows, reinstale o Python marcando 'Add python.exe to PATH'. Apague a pasta .venv se ela ficou incompleta.")
    return venv_python()


def prepare():
    check_python()
    for warning in environment_warnings():
        print(f"AVISO: {warning}")
    python = ensure_venv()
    print("Instalando dependencias fixadas (precisa de internet; pode levar alguns minutos) ...")
    run([python, "-m", "pip", "install", "--disable-pip-version-check", "-r", ROOT / "requirements.txt"], hint="verifique a internet, VPN ou proxy e repita o comando; o preparo e retomavel. Copie a mensagem de erro completa para o registro de falha.")
    steps = [
        ([python, "manage.py", "migrate", "--noinput"], "aplicar migracoes"),
        ([python, "manage.py", "generate_lab_data"], "preparar dados"),
        ([python, "manage.py", "train_risk_model"], "preparar modelo"),
        ([python, "manage.py", "seed_demo"], "criar dados demonstrativos"),
        ([python, "manage.py", "measure_demo_evidence"], "medir evidencias iniciais"),
        ([python, "manage.py", "check"], "verificar configuracao"),
    ]
    started = time.monotonic()
    for command, label in steps:
        print(f"Etapa: {label} ...")
        run(command, timeout=STEP_TIMEOUT)
    print(f"\nPreparacao concluida em {time.monotonic() - started:.1f}s.")
    print("Endereco: http://127.0.0.1:8000/")
    print("Usuario demonstrativo: aluno")
    print("Senha demonstrativa: Qualidade2026!")
    print("Inicie com: python setup_lab.py start")


def doctor(port):
    check_python()
    if not 1 <= port <= 65535:
        fail("A porta deve estar entre 1 e 65535.")
    problems = []
    print(f"Python {sys.version.split()[0]} em {sys.platform}; pasta: {ROOT}")
    for warning in environment_warnings():
        problems.append(f"Aviso: {warning}")
    if not venv_python().exists():
        problems.append("Ambiente .venv ausente: execute prepare.")
    else:
        result = subprocess.run([str(venv_python()), "-c", "import django,pandas,sklearn,pytest,coverage"], cwd=ROOT, capture_output=True, text=True, shell=False)
        if result.returncode:
            problems.append("Dependencia ausente ou incompativel: execute prepare novamente.")
        check = subprocess.run([str(venv_python()), "manage.py", "check"], cwd=ROOT, capture_output=True, text=True, shell=False)
        if check.returncode:
            problems.append(f"Falha na configuracao/migracao: {check.stderr.strip()}")
        migrations = subprocess.run([str(venv_python()), "manage.py", "migrate", "--check"], cwd=ROOT, capture_output=True, text=True, shell=False)
        if migrations.returncode:
            problems.append("Existem migracoes pendentes: execute prepare novamente.")
        model = ROOT / "artifacts/model/risk_pipeline.joblib"
        if not model.exists():
            problems.append("Modelo ausente: execute prepare ou manage.py train_risk_model.")
        else:
            model_check = subprocess.run([str(venv_python()), "manage.py", "shell", "-c", "from laboratorio.ml import load_artifact; load_artifact()"], cwd=ROOT, capture_output=True, text=True, shell=False)
            if model_check.returncode:
                problems.append("Modelo corrompido ou incompativel: execute manage.py train_risk_model --force.")
    with socket.socket() as probe:
        probe.settimeout(0.2)
        if probe.connect_ex(("127.0.0.1", port)) == 0:
            problems.append(f"Porta {port} ocupada. Use: python setup_lab.py start --port OUTRA_PORTA")
    problems_only = [item for item in problems if not item.startswith("Aviso:")]
    if problems and not problems_only:
        for item in problems:
            print(item)
        problems = []
    if problems:
        print("Diagnostico encontrou:")
        for problem in problems:
            print(f"- {problem}")
        raise SystemExit(1)
    print("Diagnostico concluido: Python, dependencias, configuracao, modelo e porta disponiveis.")


def start(port):
    if not venv_python().exists():
        fail("Ambiente nao preparado. Execute: python setup_lab.py prepare")
    doctor(port)
    print(f"Abrindo apenas no computador local: http://127.0.0.1:{port}/")
    run([venv_python(), "manage.py", "runserver", f"127.0.0.1:{port}"])


def reset(confirm):
    if not confirm:
        fail("Restauracao apaga o progresso local. Repita com: python setup_lab.py reset --confirm")
    if not venv_python().exists():
        fail("Ambiente nao preparado.")
    run([venv_python(), "manage.py", "reset_lab", "--confirm"])


def passthrough(kind, rest):
    if not venv_python().exists():
        fail("Ambiente nao preparado. Execute: python setup_lab.py prepare")
    base = ["manage.py"] if kind == "manage" else ["-m", "pytest"]
    result = subprocess.run([str(venv_python()), *base, *rest], cwd=ROOT, shell=False, env=_child_env())
    raise SystemExit(result.returncode)


def main():
    if len(sys.argv) > 1 and sys.argv[1] in {"manage", "pytest"}:
        passthrough(sys.argv[1], sys.argv[2:])
    parser = argparse.ArgumentParser(description="Inicializador multiplataforma do Laboratorio Loja Qualidade PUC")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("prepare", help="cria ambiente, instala e prepara dados uma vez")
    start_parser = commands.add_parser("start", help="inicia sem apagar dados nem retreinar")
    start_parser.add_argument("--port", type=int, default=8000)
    doctor_parser = commands.add_parser("doctor", help="diagnostica Python, dependencias, porta, migracoes e modelo")
    doctor_parser.add_argument("--port", type=int, default=8000)
    reset_parser = commands.add_parser("reset", help="restaura explicitamente o progresso local")
    reset_parser.add_argument("--confirm", action="store_true")
    manage_parser = commands.add_parser("manage", help="executa 'manage.py ...' com o Python do .venv (ex.: manage exportar_evidencias)")
    manage_parser.add_argument("rest", nargs=argparse.REMAINDER)
    pytest_parser = commands.add_parser("pytest", help="executa a suite de engenharia com o Python do .venv")
    pytest_parser.add_argument("rest", nargs=argparse.REMAINDER)
    args = parser.parse_args()
    if args.command == "prepare":
        prepare()
    elif args.command == "start":
        start(args.port)
    elif args.command == "doctor":
        doctor(args.port)
    else:
        reset(args.confirm)


if __name__ == "__main__":
    main()
