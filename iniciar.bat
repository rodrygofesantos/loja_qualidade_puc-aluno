@echo off
cd /d "%~dp0"
call _python.bat
if errorlevel 1 exit /b 1
%PYCMD% setup_lab.py start %*
if errorlevel 1 (
  echo.
  echo O comando falhou. Leia a mensagem acima e a secao "Solucao de problemas" do AVALIACAO.md.
  pause
  exit /b 1
)
rem servidor encerrado
