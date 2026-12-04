@echo off
rem Escolhe um Python suportado (3.14, 3.13 ou 3.12). Define PYCMD.
set "PYCMD="
for %%V in (3.14 3.13 3.12) do (
  if not defined PYCMD (
    py -%%V -c "import sys" >nul 2>nul && set "PYCMD=py -%%V"
  )
)
if not defined PYCMD (
  python -c "import sys; sys.exit(0 if (3,12)<=sys.version_info[:2]<=(3,14) else 1)" >nul 2>nul && set "PYCMD=python"
)
if not defined PYCMD (
  echo ERRO: nao encontrei Python 3.12, 3.13 ou 3.14.
  echo Instale em https://www.python.org/downloads/ marcando "Add python.exe to PATH" e abra um novo terminal.
  pause
  exit /b 1
)
