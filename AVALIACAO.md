# Projeto Final — Engenharia de Qualidade com IA e Análise de Dados (40 pontos)

Leia este arquivo **inteiro uma vez** antes de começar (10 minutos). Ele traz o que você precisa para executar o projeto; se mesmo assim travar, procure o professor pelo canal da disciplina, que dará o suporte necessário. Os critérios de nota estão em [RUBRICA.md](RUBRICA.md) e os requisitos da loja em [docs/REQUISITOS.md](docs/REQUISITOS.md).

## 1. Objetivo

Você é o(a) engenheiro(a) de qualidade que decide se três candidatos a release de uma loja virtual (`CAND-A`, `CAND-B`, `CAND-C`) podem ser liberados. Você vai:

1. identificar o ambiente e executar o laboratório, registrando evidências;
2. analisar dados e indicadores de um módulo;
3. interpretar um modelo de risco;
4. gerar com IA, revisar e executar **dois casos de teste**;
5. avaliar cobertura e Quality Gate dos três candidatos;
6. recomendar, com justificativa, a release;
7. declarar o uso de IA e refletir eticamente.

Tudo é **fictício e local**: não existe dado pessoal real. A única interação externa opcional é a IA que **você** escolher.

## 2. Datas e prazo

| Evento | Data |
|---|---|
| Execução autônoma | **quinta-feira, 10/12/2026** (3 a 4 horas; a instalação faz parte do tempo) |
| Prazo de entrega | **17/12/2026, 23h59** (horário de Brasília) |
| Atraso até 18/12, 23h59 | desconto de 10% |
| Atraso até 19/12, 23h59 | desconto de 20% |
| Atraso até 20/12, 23h59 | desconto de 30% |
| Depois de 20/12, 23h59 | **nota zero** |

O desconto incide sobre a nota final (de 40 pontos). Cada período de 24 horas iniciado após o prazo conta como um dia. Vale o horário de recebimento no canal de entrega.

**Canal de entrega:** pelo **Canvas** (tarefa do Projeto Final da disciplina). Envie o arquivo `PF-<matrícula>-<sobrenome>.zip`. O horário de recebimento registrado pelo Canvas é o que vale para o prazo. Confira, depois de enviar, se o Canvas mostra o arquivo anexado e o status "Enviado".

## 3. Regras do trabalho (resumo)

- **Individual.** Mesmo cenário e mesma semente (`20260615`) para todos, mas **cada aluno tem requisitos e módulo atribuídos** (ver etapa 1) e evidências com identificadores únicos gerados na sua máquina.
- **Não edite o código** do laboratório (`loja/`, `laboratorio/`, `config/`). Você só precisa usar o aplicativo e escrever os arquivos da entrega.
- **Ler o código-fonte não substitui o requisito:** o oráculo dos seus casos deve derivar de [docs/REQUISITOS.md](docs/REQUISITOS.md).
- Você pode usar **qualquer ferramenta de IA**, desde que declare (seção 8).

## 4. Instalação, passo a passo

**Requisitos:** Windows, macOS ou Linux; **Python 3.12, 3.13 ou 3.14** (3.15 ou mais novo **não** é suportado); internet só na instalação; **Git** (obrigatório, para o histórico de commits; instale em <https://git-scm.com/downloads>). Nada de Docker, Node, GPU ou API.

Reserve de 15 a 25 minutos (até 60 se precisar instalar o Python). **Registre a hora em que começou** em `00_identificacao.md`.

### 4.0 Caminho recomendado: clonar pelo VS Code

1. Instale **Git**, **Python 3.12–3.14** e **VS Code** (<https://code.visualstudio.com>); abra um VS Code novo depois de instalar.
2. *File → Open Folder* e escolha uma pasta **vazia, curta e fora de OneDrive/Dropbox/iCloud** (ex.: `C:\lab`, `~/lab`).
3. Abra o terminal do VS Code (*Terminal → New Terminal*) e clone **dentro** da pasta, só com a versão atual (assim o seu histórico Git contém apenas o seu trabalho):
   ```bash
   git clone --depth 1 https://github.com/rodrygofesantos/loja_qualidade_puc-aluno.git .
   git remote remove origin
   ```
   (o ponto final é necessário; o repositório é público, não exige login). Se o VS Code perguntar se confia na pasta, aceite.
4. Siga a partir do passo 3 de 4.1 (descobrir o `PY`) e a seção do seu sistema. **Não rode `git init`** na etapa 1: o Git já existe.

Se preferir, o **ZIP** continua valendo: descompacte, abra a pasta no VS Code e siga 4.1 (nesse caso rode `git init` na etapa 1).

### 4.1 Preparação comum

1. (ZIP) Descompacte o ZIP em uma pasta **curta, fora do OneDrive/Dropbox/iCloud**, por exemplo `C:\lab` (Windows) ou `~/lab` (macOS/Linux). Caminhos com espaço ou acento costumam funcionar, mas se algo falhar, mude para um caminho simples.
2. Abra um terminal **dentro da pasta** do laboratório (a que contém `setup_lab.py`).
3. Descubra o seu comando Python, chamado abaixo de **`PY`**:

| Sistema | `PY` | Como conferir |
|---|---|---|
| Windows | `py -3.13` (troque por `-3.14` ou `-3.12` conforme o que instalou) | `py --list` mostra as versões instaladas |
| macOS / Linux | `python3` (ou `python3.13`) | `python3 --version` |

### 4.2 Windows

1. Instale o Python em <https://www.python.org/downloads/> e **marque "Add python.exe to PATH"** na primeira tela do instalador. Abra um **novo** terminal depois de instalar.
2. No **PowerShell** (na pasta do laboratório):
   ```powershell
   .\preparar.bat
   .\iniciar.bat
   ```
   No **Prompt de Comando (cmd)** use `preparar.bat` e `iniciar.bat` (sem `.\`).
3. **Não ative o ambiente virtual** (`Activate.ps1`): os scripts usam o `.venv` sozinhos. Assim a política de execução de scripts do PowerShell não é necessária.
4. Se `py` não for reconhecido, reinstale o Python marcando "py launcher" e "Add python.exe to PATH". Se digitar `python` abrir a Microsoft Store, desative o atalho em *Configurações → Aplicativos → Configurações avançadas → Aliases de execução de aplicativo* ou use `py`.

### 4.3 macOS

1. Instale o Python de <https://www.python.org/downloads/> (o `python3` das Ferramentas de Linha de Comando é antigo, 3.9).
2. No Terminal, na pasta:
   ```bash
   ./preparar.sh
   ./iniciar.sh
   ```
   Se aparecer `Permission denied`, use `sh preparar.sh` e `sh iniciar.sh`.

### 4.4 Linux (Debian/Ubuntu)

```bash
sudo apt update && sudo apt install -y python3 python3-venv python3-pip git
./preparar.sh
./iniciar.sh
```

### 4.5 Verificação (todos os sistemas)

- A preparação termina com "Preparacao concluida" e mostra o endereço e o usuário. Ela só precisa rodar **uma vez**; pode repeti-la sem perder progresso.
- `iniciar` mantém o servidor ligado: **deixe esse terminal aberto** e abra **outro** para os demais comandos. Para parar, `Ctrl+C`.
- Abra <http://127.0.0.1:8000/> e entre com usuário `aluno` e senha `Qualidade2026!` (credenciais locais e didáticas).
- Diagnóstico a qualquer momento: `PY setup_lab.py doctor`.
- Comandos do projeto, no outro terminal: `PY setup_lab.py manage COMANDO` (executa `manage.py`) .

Se a instalação falhar, siga a seção 12 (Solução de problemas) e, se não resolver, a seção 11 (Política de falha de instalação).

## 5. Roteiro do laboratório

Tempo total estimado: **3h45**, incluindo a instalação (25 min). Faça um commit ao final de cada etapa (ver 5.0).

| Etapa | Tema | Tempo | Critério |
|---|---|---|---|
| 0 | Instalação | 25 min | 1 |
| 1 | Ambiente, identificação e atribuição | 10 min | 1 |
| 2 | Dados e quatro leituras do módulo | 30 min | 2 |
| 3 | Modelo de risco | 20 min | 3 |
| 4 | Dois casos com IA | 45 min | 4 e 7 |
| 5 | Cobertura e Quality Gate (3 candidatos) | 30 min | 1 e 5 |
| 6 | Evidência ausente | 15 min | 5 |
| 7 | Decisão de release | 20 min | 6 |
| 8 | Uso de IA e reflexão ética | 20 min | 7 |
| 9 | Fechamento, validação e entrega | 10 min | todos |

### 5.0 Git e a pasta de entrega

Na etapa 1 você vai criar um repositório Git local. Ele serve para registrar o **histórico incremental** do seu trabalho (commits com data e hora). Depois de cada etapa:

```bash
git add -A
git commit -m "etapa N: o que você fez"
```

(Na primeira vez, o Git pode pedir `git config user.name "Seu Nome"` e `git config user.email "voce@exemplo.com"`; use dados que quiser, locais.) O histórico é **obrigatório**: faça **pelo menos 5 commits**, um por etapa concluída; o validador acusa erro se faltar. O `.gitignore` já exclui `.venv`, banco e segredos.

### Etapa 1 — Ambiente, identificação e atribuição (10 min)

1. Crie a pasta de entrega e obtenha sua atribuição:
   ```bash
   PY tools/validar_entrega.py --iniciar
   PY tools/validar_entrega.py --atribuicao SUA_MATRICULA
   ```
   O segundo comando mostra os **dois requisitos** dos seus casos (etapa 4) e o **módulo** das suas quatro leituras (etapa 2).
2. Preencha `entrega/00_identificacao.md` (SO, versão do SO, versão do Python, data e hora de início, requisitos e módulo atribuídos, ferramenta de IA).
3. Se você **clonou** o repositório, o Git já está pronto; se usou o **ZIP**, rode `git init`. Depois `git add -A` e `git commit -m "base: laboratório instalado"`.

### Etapa 2 — Dados e quatro leituras (30 min) — critério 2

1. Tela **Dados**: examine os dados brutos, identifique os problemas e **quantifique** cada um. Registre uma decisão de tratamento (mínimo de 10 caracteres) em *Preparar e registrar decisão*; anote o identificador `DATA-…`.
2. Tela **Métricas**: filtre o seu módulo para ver churn, frequência e defeitos. A quarta leitura (correção declarada × verificada) e os valores brutos × tratados você calcula nos arquivos `data/raw/module_versions.csv`, `data/raw/change_events.csv` e `data/treated/module_versions.csv`, com a ferramenta de sua preferência (planilha ou código). Definições na [RUBRICA.md](RUBRICA.md#glossário-definições-oficiais-usadas-na-correção).
3. Preencha `entrega/01_dados_indicadores.md`. Commit.

### Etapa 3 — Modelo de risco (20 min) — critério 3

1. Tela **Predição**: veja a matriz de confusão e os escores. As métricas de validação e da linha de base estão em `artifacts/model/metadata.json`. Leia [docs/MODELO.md](docs/MODELO.md).
2. Em **Cenários**, escolha cada candidato e anote seus escores na tela *Predição*.
3. Preencha `entrega/02_modelo_risco.md`. Commit.

### Etapa 4 — Dois casos com IA (45 min) — critérios 4 e 7

1. Em **Casos de teste**, clique em **Copiar prompt**. Abra a IA que escolheu e envie esse texto **mais** a seguinte instrução, trocando os requisitos pelos seus:
   > Gere exatamente dois casos: o primeiro para o requisito `REQ-X` e o segundo para `REQ-Y`. O primeiro deve ser de risco relevante ou fronteira, e o segundo de exceção ou regressão. Fora do JSON, explique as hipóteses que eu devo revisar.
2. Salve o **prompt completo** em `entrega/03_casos_ia/prompt_completo.txt` e a **resposta bruta** em `resposta_bruta.txt`, sem editar. Em caso de várias tentativas, guarde todas.
3. Em **Importar**, cole **somente o JSON**. Mensagem de erro? Corrija o JSON (ver schema na seção 7) e importe de novo.
4. **Revise cada caso antes de executar:** abra-o em *Casos de teste → editar*. Derive o `expected` do requisito (conta ou regra), **sem executar antes**. Salve; isso marca o caso como revisado e incrementa a revisão (`vN`).
5. Execute **somente os seus dois casos** (marque-os e clique em *Executar selecionados*) em ao menos **dois candidatos de cenários diferentes** (use *Cenários* para trocar). Compare esperado e observado nas telas **Execuções**; anote cada `RUN-…`. Um caso aprovado não prova que o esperado estava certo; um reprovado pode indicar o sistema **ou** o oráculo.
6. Salve o JSON final em `entrega/03_casos_ia/casos.json` e preencha `revisao_humana.md`. Commit.

### Etapa 5 — Cobertura e Quality Gate dos 3 candidatos (30 min) — critérios 1 e 5

1. Para **cada** candidato (`CAND-A`, `CAND-B`, `CAND-C`): em **Cenários**, selecione-o e clique em *Aplicar novo contexto*. Em **Execuções** e **Cobertura**, localize a execução **completa** (suíte obrigatória inteira) e anote `RUN-…`, linhas cobertas/consideradas e percentual. Se não houver execução completa para o candidato, rode-a: em *Casos de teste*, **Selecionar suíte obrigatória** e **Executar selecionados**.
2. **Termine todas as execuções antes de avaliar o Gate.** Em **Quality Gate**, clique em *Avaliar candidato agora* para cada candidato, anote `GATE-…`, estado e regras. (Uma avaliação fica "desatualizada" quando surgem execuções novas; basta avaliar de novo.) Use também o **Assistente** para entender o resultado.
3. Gere o arquivo de evidências, **antes** da etapa 6:
   ```bash
   PY setup_lab.py manage exportar_evidencias
   ```
   (cria `entrega/evidencias/evidencias.json`; **não edite** esse arquivo.)
4. Preencha `entrega/04_cobertura_gate.md` (exceto a seção "Evidência ausente"). Commit.

### Etapa 6 — Evidência ausente (15 min) — critério 5

> **Atenção:** esta etapa **apaga** o progresso local do aplicativo (casos, execuções e avaliações). Só comece depois de concluir a etapa 5, de exportar `evidencias.json` e de fazer o commit.

1. Reinicie a atividade (terminal): `PY setup_lab.py reset --confirm`. (Ou, na interface, *Opções da atividade → Reiniciar atividade*.)
2. Entre de novo, selecione `CAND-A` e avalie o Gate. Observe quais regras ficaram com **evidência ausente** e o estado resultante. Pergunte ao Assistente *Quais evidências faltam?* Anote o `GATE-…`.
3. Supra a evidência: execute a suíte obrigatória para `CAND-A` (etapa 5.1) e avalie o Gate de novo. Se ainda restar alguma regra com evidência ausente, **leia o detalhe da regra no Gate**: ele diz o que falta (pode exigir uma execução completa em **outro candidato**). Supra, avalie de novo e anote cada `GATE-…` e estado, até chegar ao resultado final de `CAND-A`.
4. Exporte: `PY setup_lab.py manage exportar_evidencias --saida entrega/evidencias/evidencias_pos_reset.json`.
5. Complete a seção "Evidência ausente" do `04_cobertura_gate.md`. Commit.

### Etapa 7 — Decisão de release (20 min) — critério 6

Preencha `entrega/05_decisao_release.md` com a recomendação por candidato, a justificativa **citando identificadores**, os riscos e as limitações. Commit.

### Etapa 8 — Uso de IA e reflexão ética (20 min) — critério 7

Preencha `entrega/06_ia_etica.md`: declaração de uso e as perguntas críticas **P1 a P8**, com **argumentação própria** (seção 8). Commit.

### Etapa 9 — Fechamento, validação e entrega (10 min)

1. Gere o histórico: `PY tools/validar_entrega.py --historico`.
2. Valide o formato: `PY tools/validar_entrega.py`. Corrija todos os **ERROS**. O validador **não dá nota**; ele só confere arquivos, formato e consistência dos identificadores.
3. Gere o pacote: `PY tools/validar_entrega.py --zip SUA_MATRICULA seu_sobrenome` (sem acento, minúsculas), que cria `PF-MATRICULA-sobrenome.zip` (por exemplo, `PF-20261234-silva.zip`).
4. Envie pelo canal indicado na seção 2.

## 6. O que entregar (estrutura padronizada)

```text
PF-MATRICULA-sobrenome.zip
└── entrega/
    ├── 00_identificacao.md
    ├── 01_dados_indicadores.md
    ├── 02_modelo_risco.md
    ├── 03_casos_ia/
    │   ├── prompt_completo.txt
    │   ├── resposta_bruta.txt
    │   ├── casos.json
    │   └── revisao_humana.md
    ├── 04_cobertura_gate.md
    ├── 05_decisao_release.md
    ├── 06_ia_etica.md
    ├── falha_instalacao.md        (somente se aplicável, seção 11)
    └── evidencias/
        ├── evidencias.json
        ├── evidencias_pos_reset.json
        ├── historico_git.txt
        └── capturas/              (opcional)
```

- Nome do arquivo: `PF-<matrícula>-<sobrenome>.zip` (sobrenome em minúsculas, sem acento ou espaço).
- **Não inclua** `.venv`, `db.sqlite3`, `.local/` nem o código do laboratório.
- Os arquivos `.md` são texto simples (Markdown); não precisa de formatação elaborada. Limites sugeridos de palavras estão no topo de cada arquivo.

## 7. Schema dos dois casos de teste (contrato 1.0)

O pacote tem `{"schema_version": "1.0", "cases": [...]}` com **exatamente dois** casos. Cada caso tem os campos `identifier`, `requirement_id`, `description`, `scenario_type`, `operation`, `inputs` e `expected` (todos obrigatórios, sem campos extras). A tabela completa, um exemplo **válido** e exemplos **inválidos** estão no critério 4 da [RUBRICA.md](RUBRICA.md#critério-4--casos-de-teste-com-ia-80). As entradas permitidas e as chaves observáveis estão em [docs/REQUISITOS.md](docs/REQUISITOS.md). O schema formal está em `schemas/test-package-v1.json` (também pode ser baixado em *Visão geral → Materiais*).

Regras dos casos:
- Os dois casos cobrem **exatamente** os requisitos atribuídos a você (um cada).
- Use identificadores próprios com prefixo `IA-`. Casos iguais à suíte obrigatória (prefixo `T-`) não valem como casos próprios.
- O `expected` vem do **requisito**, nunca do que o sistema devolve.

## 8. Regras de uso de IA e autoria

**Permitido:** qualquer ferramenta de IA (chat, copiloto, agente), para gerar os casos, revisar redação e tirar dúvidas.

**Obrigatório declarar** (no `06_ia_etica.md` e em `00_identificacao.md`): nome da ferramenta; **versão** (modelo exibido na ferramenta); **data e hora**; o **prompt completo**; a **resposta bruta**; e as **verificações humanas** que você fez (o que conferiu e como).

**Autoria individual — exigências:**
1. **Casos de IA próprios:** gerados por você, sobre os **seus** requisitos, com prompt, resposta bruta e revisão anexados.
2. **Decisão de release e reflexão ética com argumentação própria:** a IA pode revisar a redação (declare), mas o raciocínio, as escolhas e as respostas a P1–P8 devem ser seus.
3. **Histórico de commits incrementais** com datas, mostrando o trabalho ao longo das etapas.
4. **Identificadores únicos da sua máquina** (`RUN-`, `GATE-`, `DATA-`) conferidos contra `evidencias.json`: identificadores copiados de colegas ou inventados serão detectados.
5. **Módulo e requisitos atribuídos** pela sua matrícula.

**Proibido:** enviar dado pessoal real (seu ou de terceiros) à IA; copiar a entrega de colega; fabricar ou editar evidências. A correção poderá incluir uma **arguição oral curta sobre a sua própria entrega**.

## 9. Tratamento de evidência ausente na entrega

- **No Gate:** uma regra sem dado suficiente é *evidência ausente*. Não é aprovação, nem 0%, nem 100%. Registre qual regra faltou e como supriu (etapa 6).
- **Na sua entrega:** se um arquivo ou evidência exigida estiver ausente, o item correspondente da rubrica recebe zero. **Não preencha com valores inventados nem copiados.** Exceção: falha de instalação documentada (seção 11).

## 10. LGPD e dados

- Todos os dados do laboratório são **fictícios**; o aplicativo roda **localmente** e não coleta CPF, cartão nem outros dados pessoais.
- Sua entrega contém nome e matrícula, que serão usados apenas para a avaliação.
- **Não envie à IA** nada além do pacote de contexto fictício e dos seus requisitos.
- Na pergunta P5 e na síntese de LGPD você explicará como o mesmo raciocínio se aplicaria a **dados reais** (finalidade, minimização, base legal, compartilhamento com terceiros e transferência internacional, retenção e direitos do titular).

## 11. Política para falha de instalação

Vale **somente** para quem **documentar** a falha. Ela não vale para quem não tentou resolver com as instruções acima.

**O que registrar** (modelo: `entrega_modelo/OPCIONAL_falha_instalacao.md`; copie para `entrega/falha_instalacao.md`):
sistema operacional e versão; arquitetura; versão do Python (`PY --version`); caminho completo da pasta; **todos os comandos executados, com data e hora**; **mensagem de erro completa** (texto, não só captura de tela); saída de `PY setup_lab.py doctor`; **cada tentativa de correção** com seu resultado (siga a seção 12); até onde conseguiu chegar.

**Requisitos para ativar a política:**
1. o registro completo, com ao menos **duas tentativas de correção** da seção 12 e a primeira tentativa dentro da janela de execução (10/12);
2. a entrega no prazo, com o que foi possível fazer;
3. o histórico Git continua obrigatório; se **o próprio Git** não puder ser instalado, registre isso na falha e use o que estiver disponível (a política cobre esse caso).

**Como os critérios são avaliados nesse caso:**
- **Critério 1:** o item de ambiente e identificação (1,5) é avaliado pelo registro de falha; as evidências dos candidatos (4,5) usam o pacote de evidências de referência (abaixo).
- **Pacote de referência:** após o prazo, o professor envia a quem ativou a política um pacote com evidências geradas na máquina do professor (mesma semente). O aluno tem **72 horas** para concluir **as etapas de análise** (critérios 2, 3, 5, 6 e 7) com esse pacote, sem desconto de atraso. Os identificadores citados serão os do pacote.
- **Critério 4:** o professor executa os dois casos entregues (`casos.json`) e devolve os resultados; o aluno interpreta o resultado no mesmo prazo. Os itens 4.1 a 4.3 não dependem da instalação e são avaliados normalmente.
- O histórico de commits e a arguição oral continuam valendo quando possível.
- Se o professor concluir que a falha **era evitável** com as instruções (por exemplo, a mensagem de erro era resolvida pela seção 12), a política não se aplica e a correção segue a regra geral.

## 12. Solução de problemas

| Sintoma | Causa provável | O que fazer |
|---|---|---|
| `py` não é reconhecido (Windows) | Python sem o *py launcher* ou fora do PATH | Reinstale marcando "Add python.exe to PATH" e *py launcher*; abra um **novo** terminal |
| `preparar.bat` "não é reconhecido" no PowerShell | PowerShell não executa arquivos da pasta atual | Use `.\preparar.bat` |
| "A execução de scripts foi desabilitada" | Política de execução do PowerShell | Você não deve ativar o venv. Use `.\preparar.bat` ou o cmd. Não altere a política |
| `python` abre a Microsoft Store | Alias de execução do Windows | Use `py -3.13` ou desative o alias (seção 4.2) |
| "Python 3.xx é mais novo que o testado" | Python 3.15+ | Instale 3.14, 3.13 ou 3.12 |
| "Python 3.12, 3.13 ou 3.14 é necessário" | Python antigo (3.9 do macOS, 3.10/3.11) | Instale uma versão suportada |
| Erro ao criar `.venv` (Linux) | Falta `python3-venv` | `sudo apt install python3-venv`; apague a pasta `.venv` e repita |
| Erro no `pip` / "Could not find a version" / timeout | Sem internet, VPN ou proxy; Python incompatível | Verifique a internet; tente fora da VPN; repita `preparar` (é retomável) |
| "Tempo limite excedido" | Computador lento ou antivírus | Defina `LAB_TIMEOUT_FACTOR=3` (PowerShell: `$env:LAB_TIMEOUT_FACTOR=3`; cmd: `set LAB_TIMEOUT_FACTOR=3`; bash: `export LAB_TIMEOUT_FACTOR=3`) e repita |
| Erros estranhos em pasta com acento/espaço, OneDrive ou caminho longo | Limite de 260 caracteres, sincronização de arquivos | Mova a pasta para `C:\lab` e repita |
| `Permission denied` em `preparar.sh` | O ZIP perdeu a permissão de execução | `sh preparar.sh` |
| Porta 8000 ocupada | Outro programa usa a porta | `PY setup_lab.py start --port 8010` e abra `http://127.0.0.1:8010/` |
| Página não abre | Servidor não iniciou ou terminal fechado | Veja a mensagem do terminal do `iniciar`; use `http://127.0.0.1:8000/` (não `localhost` em redes com proxy) |
| `Usuario nao encontrado` ao exportar | Preparação incompleta | `PY setup_lab.py prepare` |
| O Gate mostra "desatualizada" | Execuções novas depois da avaliação | Avalie de novo (etapa 5.2) |
| `EVIDENCIAS_INSUFICIENTES` depois do reset | Reset apaga as execuções | É o esperado da etapa 6; rode a suíte obrigatória do candidato |
| Modelo ausente/corrompido | Falha na preparação | `PY setup_lab.py manage train_risk_model --force` |
| Preciso recomeçar do zero | — | Apague a pasta, descompacte o ZIP de novo e repita a preparação (**perde tudo**; exporte antes o que precisar) |

Se nada resolver, use a política da seção 11.

## 13. FAQ

**Preciso saber programar?** Para as etapas 2 e 3 você usa planilha ou código para calcular as leituras. Não precisa editar o laboratório.

**Posso usar outra IA diferente para outras partes?** Sim, desde que declare (nome, versão, data, prompt, resposta bruta) em `evidencias/` e em `06_ia_etica.md`.

**A IA gerou um caso inválido.** Corrija o JSON ou peça outra resposta; guarde **todas** as tentativas.

**O caso que a IA gerou reprovou. Está errado?** Não necessariamente: compare o `expected` com o **requisito**. O resultado reprovado pode ser o sistema ou o oráculo.

**Posso alterar o `expected` depois de executar?** Pode, mas a revisão sobe (`vN`) e você deve justificar em `revisao_humana.md`. Ajustar o esperado ao observado sem checar o requisito é o erro mais comum do critério 4.

**Posso editar `evidencias.json`?** Não. O validador confere a impressão digital.

**Qual cobertura devo citar?** A do aplicativo (telas *Cobertura* e *Execuções*), da execução completa de cada candidato. Não use o percentual de nenhuma ferramenta externa.

**Posso usar o código de `loja/` para saber a resposta?** Ele não substitui o requisito, e a rubrica verifica a derivação do `expected` a partir dos requisitos.

**Quanto tempo posso gastar?** O plano é de 3h40 a 4h. Se a instalação consumir mais de 60 minutos, documente a falha.
