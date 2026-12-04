#!/usr/bin/env sh
set -eu
cd "$(dirname "$0")"
PY=""
for candidate in python3.14 python3.13 python3.12 python3; do
  if command -v "$candidate" >/dev/null 2>&1 && "$candidate" -c 'import sys; sys.exit(0 if (3,12)<=sys.version_info[:2]<=(3,14) else 1)' 2>/dev/null; then
    PY="$candidate"; break
  fi
done
if [ -z "$PY" ]; then
  echo "ERRO: nao encontrei Python 3.12, 3.13 ou 3.14. Instale em python.org (macOS) ou pelo gerenciador de pacotes (Linux)." >&2
  exit 1
fi
exec "$PY" setup_lab.py prepare "$@"
