# Loja Qualidade PUC

Laboratório executável da disciplina **Engenharia de Qualidade com IA e Análise de Dados**, ministrada pelo Dr. Rodrigo Fernandes dos Santos. A aplicação combina uma loja Django, dados sintéticos, um modelo de risco por regressão logística, execução segura de casos de teste, cobertura real, Quality Gate determinístico, um assistente baseado em regras e um relatório exportável.

Todo cliente, pedido, commit e histórico é **fictício**. A aplicação funciona **localmente** e não coleta CPF, cartão ou outros dados pessoais. A única interação externa opcional é a IA que o aluno escolher.

## Comece aqui (Projeto Final)

1. Leia o **[AVALIACAO.md](AVALIACAO.md)**: prazo, instalação por sistema operacional, roteiro, entrega e regras.
2. Consulte a **[RUBRICA.md](RUBRICA.md)** para saber como será avaliado.
3. Consulte **[docs/REQUISITOS.md](docs/REQUISITOS.md)** para escrever os casos de teste.

O restante deste README é referência técnica.

## Requisitos

- Python **3.12, 3.13 ou 3.14** (3.15 ou mais novo não é suportado);
- Windows, macOS ou Linux;
- internet somente na primeira instalação das dependências;
- Git, apenas para registrar o histórico da entrega;
- nenhuma API, GPU, Docker, Redis, Node.js ou banco externo (o SQLite vem com o Python).

Dependências fixadas em `requirements.txt`: Django 5.2.17 LTS, pandas 3.0.5, scikit-learn 1.9.1, pytest 9.0.2, pytest-django 4.14.0 e coverage/pytest-cov. Os metadados do modelo (`artifacts/model/metadata.json`) registram as versões usadas.

## Instalação resumida

Abra um terminal **na pasta do projeto**.

| Sistema | Preparar (uma vez) | Iniciar |
|---|---|---|
| Windows (PowerShell) | `.\preparar.bat` | `.\iniciar.bat` |
| Windows (cmd) | `preparar.bat` | `iniciar.bat` |
| macOS / Linux | `./preparar.sh` (ou `sh preparar.sh`) | `./iniciar.sh` |

Depois abra <http://127.0.0.1:8000/> e entre com `aluno` / `Qualidade2026!` (credenciais locais e didáticas). Não ative o `.venv` manualmente: os scripts o usam sozinhos. Detalhes, solução de problemas e FAQ estão no [AVALIACAO.md](AVALIACAO.md).

A preparação cria `.venv`, instala as dependências, gera um segredo local em `.local/`, aplica migrações, cria os dados e o modelo, carrega a demonstração e mede as evidências iniciais. É idempotente: repeti-la não apaga o seu progresso.

## Comandos úteis

`PY` é o seu Python (`py -3.13` no Windows, `python3` no macOS/Linux).

| Comando | Para quê |
|---|---|
| `PY setup_lab.py doctor` | diagnostica Python, dependências, porta, migrações e modelo |
| `PY setup_lab.py start --port 8010` | inicia em outra porta |
| `PY setup_lab.py manage COMANDO` | executa `manage.py COMANDO` no `.venv` |
| `PY setup_lab.py reset --confirm` | **apaga o progresso local** e recria a base didática (as medições iniciais não são refeitas) |
| `PY setup_lab.py manage exportar_evidencias` | exporta as evidências locais para a entrega |
| `PY tools/validar_entrega.py` | valida a estrutura da entrega (não dá nota) |

Variáveis opcionais: `LAB_TIMEOUT_FACTOR` (multiplica os tempos limite em máquinas lentas) e `LAB_ALLOW_NEWER_PYTHON=1` (não recomendado).

## Regras comerciais

Os requisitos da loja estão em [docs/REQUISITOS.md](docs/REQUISITOS.md). Dinheiro é persistido em centavos inteiros e o instante de referência dos casos é 15/06/2026 12:00 em `America/Sao_Paulo`. No SQLite, a consistência do estoque não depende de `select_for_update`.

## Testes de engenharia e cobertura

A suíte de engenharia (`tests/`) verifica o próprio laboratório e **não é** o Quality Gate de nenhum candidato; ela fica no repositório do professor e não é distribuída aos alunos. A cobertura relevante para a atividade é a exibida no aplicativo (escopo `loja.domain` e `loja.services`, medida em cada execução de casos). Ela é diferente do percentual do `pytest --cov` do projeto inteiro: não compare as duas.

## Documentação

- [Requisitos e contrato de observação](docs/REQUISITOS.md)
- [Arquitetura e decisões](docs/ARQUITETURA.md)
- [Catálogo, limpeza e métricas dos dados](docs/DADOS.md)
- [Modelo preditivo e avaliação temporal](docs/MODELO.md)
- [Schema e executor de testes](docs/TESTES_E_EXECUTOR.md)
- [Quality Gate e assistente](docs/GATE_E_BOT.md)
- [Desenvolvimento, testes e CI](docs/DESENVOLVIMENTO.md)
- [Referências oficiais consultadas](docs/REFERENCIAS.md)

## Estrutura resumida

```text
config/            configuração Django e URLs
loja/              modelos, regras e serviços comerciais
laboratorio/       dados, ML, cenários, executor, Gate, assistente e relatório
templates/ static/ interface responsiva sem CDN
data/ artifacts/   saídas locais reproduzíveis, ignoradas pelo Git
schemas/           contrato JSON versionado
tests/             suíte de engenharia (somente no repositório do professor)
tools/             validação da entrega
entrega_modelo/    modelo dos arquivos da entrega
docs/              documentação técnica
```

Este projeto é um laboratório educacional. A release é simulada e não publica a aplicação.
