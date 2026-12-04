"""Conteudo do guia do aluno (pagina "Comece aqui").

Fica em dados para a pagina ser coerente com a rubrica e ser testavel.
Texto escrito para o aluno: nao descreve o que ha de errado em nenhum candidato.
"""
import hashlib
import re
from pathlib import Path

from django.conf import settings

# Mesma regra de tools/validar_entrega.py (assignment). Nada e armazenado nem registrado.
REQUIREMENT_IDS = [
    "REQ-CAT-001", "REQ-CAR-001", "REQ-CUP-001", "REQ-CUP-002",
    "REQ-EST-001", "REQ-PED-001", "REQ-PED-002", "REQ-PAG-001",
]
MODULE_IDS = ["checkout", "cupons", "carrinho", "estoque", "pagamento"]
MATRICULA = re.compile(r"^[0-9A-Za-z]{3,20}$")


def _requirement_texts():
    texts = {}
    path = Path(settings.BASE_DIR) / "docs" / "REQUISITOS.md"
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            match = re.match(r"^\|\s*(REQ-[A-Z]+-\d+)\s*\|\s*(.+?)\s*\|\s*$", line)
            if match:
                texts[match.group(1)] = match.group(2).replace("**", "").replace("`", "")
    return texts


def assign(matricula):
    digest = hashlib.sha256(f"PF2026:{matricula.strip().lower()}".encode("utf-8")).digest()
    first = digest[0] % len(REQUIREMENT_IDS)
    second = (first + 1 + digest[1] % (len(REQUIREMENT_IDS) - 1)) % len(REQUIREMENT_IDS)
    return REQUIREMENT_IDS[first], REQUIREMENT_IDS[second], MODULE_IDS[digest[2] % len(MODULE_IDS)]


def lookup_assignment(raw):
    """Devolve None (nada informado), {"error": ...} ou a atribuicao da matricula."""
    if raw is None or not raw.strip():
        return None
    matricula = raw.strip()
    if not MATRICULA.match(matricula):
        return {"error": "Use somente letras e números da sua matrícula (3 a 20 caracteres)."}
    r1, r2, module = assign(matricula)
    texts = _requirement_texts()
    return {"matricula": matricula, "module": module, "requirements": [(r, texts.get(r, "")) for r in (r1, r2)]}


OBJECTIVES = [
    ("Investigar", "examinar dados brutos, quantificar problemas e calcular indicadores de um módulo.", "Critério 2"),
    ("Interpretar", "ler um modelo de risco além do número: o que ele acerta, o que erra e por quê.", "Critério 3"),
    ("Testar com IA", "usar a IA como assistente, derivar o resultado esperado do requisito e revisar criticamente.", "Critérios 4 e 7"),
    ("Medir", "obter cobertura real e avaliar o Quality Gate dos três candidatos.", "Critérios 1 e 5"),
    ("Decidir", "recomendar uma release com argumentos e identificadores de evidência.", "Critério 6"),
]

PIPELINE = [
    ("Dados", "o que aconteceu no passado"),
    ("Modelo", "onde o risco tende a estar"),
    ("Testes", "o que o sistema faz de fato"),
    ("Cobertura", "o quanto foi exercitado"),
    ("Gate", "regras objetivas de liberação"),
    ("Decisão", "sua recomendação"),
]

PRINCIPLES = [
    ("O esperado nasce do requisito", "Nunca do que o sistema devolve. Se você copia a saída como esperada, o teste só confirma o que já existe."),
    ("Evidência tem identificador", "Toda afirmação sua cita um RUN-, GATE- ou DATA-. Sem identificador, é opinião."),
    ("Passou não significa correto", "Um teste aprovado pode ter um esperado errado; um reprovado pode apontar o sistema ou o seu oráculo."),
    ("Cobertura não é qualidade", "Ela diz o que foi executado, não se foi verificado com o critério certo."),
    ("IA propõe, você dispõe", "Toda resposta de IA é uma hipótese a revisar. Você responde pelo que entrega."),
    ("Não edite o código", "O laboratório é o objeto de estudo. Você usa o aplicativo e escreve a entrega."),
]

STEPS = [
    {
        "num": 0, "title": "Instalação", "time": "25 min", "criterion": "Critério 1", "link": None,
        "goal": "Ter o laboratório rodando na sua máquina.",
        "do": [
            "Instale o <strong>Git</strong> (<code>git-scm.com/downloads</code>), o <strong>Python 3.12, 3.13 ou 3.14</strong> (<code>python.org/downloads</code>; no Windows marque “Add python.exe to PATH”) e o <strong>VS Code</strong> (<code>code.visualstudio.com</code>). Feche e abra o VS Code depois de instalar.",
            "No VS Code, abra uma pasta <strong>vazia e curta</strong>, fora de OneDrive/Dropbox/iCloud (ex.: <code>C:\\lab</code> ou <code>~/lab</code>): menu <em>File → Open Folder</em>.",
            "Abra o terminal do VS Code (<em>Terminal → New Terminal</em>, ou <code>Ctrl+'</code>) e clone o repositório <strong>dentro</strong> dessa pasta, trazendo só a versão atual (histórico limpo, para o seu histórico conter apenas o seu trabalho):<br><code>git clone --depth 1 https://github.com/rodrygofesantos/loja_qualidade_puc-aluno.git .</code> (note o ponto no final).",
            "Se o VS Code perguntar se confia nos autores da pasta, escolha <em>Yes, I trust the authors</em>. Não precisa entrar no GitHub: o repositório é público.",
            "No mesmo terminal: <code>git remote remove origin</code> (você não vai publicar nada no repositório do professor).",
            "Prepare e inicie: Windows <code>.\\preparar.bat</code> e <code>.\\iniciar.bat</code> (no cmd, sem <code>.\\</code>); macOS/Linux <code>./preparar.sh</code> e <code>./iniciar.sh</code>. Deixe o terminal do servidor aberto e use <strong>outro</strong> terminal (ícone <em>+</em>) para os demais comandos.",
            "Abra <code>http://127.0.0.1:8000/</code> e entre com <code>aluno</code> / <code>Qualidade2026!</code> (credenciais locais).",
        ],
        "deliver": "Anote a hora de início (vai para <code>00_identificacao.md</code>).",
        "think": "Antes de rodar: o que você espera que o preparo faça com os seus dados e o seu progresso?",
        "tip": "Prefere o ZIP? Descompacte-o em uma pasta curta e abra essa pasta no VS Code (File → Open Folder); o restante é igual. Falhou? Rode o diagnóstico e leia a seção 12 do AVALIACAO.md. Se não resolver, siga a política de falha de instalação (seção 11).",
    },
    {
        "num": 1, "title": "Identificação e atribuição", "time": "10 min", "criterion": "Critério 1", "link": None,
        "goal": "Descobrir os seus 2 requisitos e o seu módulo, e iniciar o histórico Git.",
        "do": [
            "Crie a pasta de entrega e consulte a atribuição pela sua matrícula (comandos abaixo).",
            "Preencha <code>entrega/00_identificacao.md</code>.",
            "Se você clonou o repositório, o Git já está pronto: não rode <code>git init</code>. Se usou o ZIP, rode <code>git init</code>. Em seguida faça o primeiro commit (<em>Source Control</em> do VS Code ou <code>git add -A</code> e <code>git commit -m \"base: laboratório instalado\"</code>).",
        ],
        "deliver": "<code>00_identificacao.md</code> + commit 1.",
        "think": "Por que cada aluno recebe requisitos e módulos diferentes? O que isso protege?",
        "tip": "Seus requisitos e módulo são só seus. Não reaproveite os de um colega.",
    },
    {
        "num": 2, "title": "Dados e quatro leituras", "time": "30 min", "criterion": "Critério 2 · 6 pts", "link": "laboratorio:data_quality",
        "goal": "Transformar dados brutos em indicadores confiáveis do seu módulo.",
        "do": [
            "Na tela <strong>Dados</strong>, procure problemas nos dados brutos e <strong>quantifique</strong> cada um (quantas linhas, qual proporção).",
            "Registre uma decisão de tratamento justificada e anote o <code>DATA-…</code>.",
            "Na tela <strong>Métricas</strong>, filtre o seu módulo e faça as quatro leituras; compare valores brutos e tratados.",
        ],
        "deliver": "<code>01_dados_indicadores.md</code> + commit.",
        "think": "Se você tratar os dados de outro jeito, o indicador muda? Isso muda a sua conclusão?",
        "tip": "Definições oficiais de cada indicador estão no glossário da RUBRICA.md. Use-as.",
    },
    {
        "num": 3, "title": "Modelo de risco", "time": "20 min", "criterion": "Critério 3 · 4 pts", "link": "laboratorio:prediction",
        "goal": "Interpretar o modelo com senso crítico, comparando-o com uma linha de base.",
        "do": [
            "Na tela <strong>Predição</strong>, leia a matriz de confusão, a precisão, o recall e o F1.",
            "Compare com a linha de base (<code>artifacts/model/metadata.json</code>) e leia <code>docs/MODELO.md</code>.",
            "Em <strong>Cenários</strong>, escolha cada candidato e anote os escores de risco.",
        ],
        "deliver": "<code>02_modelo_risco.md</code> + commit.",
        "think": "Preveja: o modelo erra mais por alarme falso ou por risco que passou despercebido? Qual erro custa mais numa release?",
        "tip": "Um bom modelo não é o de maior número, e sim o que você consegue explicar e usar para decidir.",
    },
    {
        "num": 4, "title": "Dois casos de teste com IA", "time": "45 min", "criterion": "Critérios 4 e 7 · 8 + 4 pts", "link": "laboratorio:test_cases",
        "goal": "Usar a IA para gerar casos e, principalmente, revisá-los como um engenheiro de qualidade.",
        "do": [
            "Em <strong>Casos de teste</strong>, clique em <em>Copiar prompt</em> e envie à IA com a instrução da seção 5 do AVALIACAO.md, trocando pelos seus requisitos.",
            "Salve o prompt completo e a resposta bruta, sem editar.",
            "Importe só o JSON. Revise cada caso: derive o <code>expected</code> do requisito <strong>antes</strong> de executar.",
            "Execute os dois casos em candidatos de cenários diferentes e anote cada <code>RUN-…</code>.",
        ],
        "deliver": "<code>03_casos_ia/</code> (prompt, resposta bruta, casos.json, revisão humana) + commit.",
        "think": "Método Prever–Observar–Explicar: escreva o resultado que você prevê, execute, e explique qualquer diferença. Quem estava errado: o sistema, o caso ou você?",
        "tip": "Um caso aprovado não prova que o esperado estava certo. A IA costuma ser convincente e errada ao mesmo tempo.",
    },
    {
        "num": 5, "title": "Cobertura e Quality Gate", "time": "30 min", "criterion": "Critérios 1 e 5 · 6 + 6 pts", "link": "laboratorio:gate",
        "goal": "Reunir as evidências dos três candidatos e avaliar cada um pelo Gate.",
        "do": [
            "Para cada candidato (CAND-A, CAND-B, CAND-C): selecione em <em>Cenários</em>, aplique o contexto e localize a execução <strong>completa</strong> (suíte obrigatória).",
            "Anote <code>RUN-…</code>, linhas cobertas/consideradas e percentual.",
            "<strong>Termine todas as execuções</strong> e só então avalie o Gate de cada candidato; anote <code>GATE-…</code>, estado e regras.",
            "Exporte as evidências (comando abaixo) <strong>antes</strong> da etapa 6.",
        ],
        "deliver": "<code>04_cobertura_gate.md</code> + <code>evidencias.json</code> + commit.",
        "think": "Dois candidatos com cobertura parecida podem receber decisões opostas. O que o Gate considera além do percentual?",
        "tip": "Use o Assistente para entender o resultado, mas conclua com as suas próprias palavras.",
    },
    {
        "num": 6, "title": "Evidência ausente", "time": "15 min", "criterion": "Critério 5", "link": "laboratorio:reset",
        "goal": "Entender o que acontece com uma decisão quando falta evidência.",
        "do": [
            "<strong>Atenção:</strong> esta etapa apaga o progresso local. Só comece depois de exportar as evidências e fazer commit.",
            "Reinicie a atividade, avalie o CAND-A e observe quais regras ficam com evidência ausente.",
            "Supra a evidência, avalie de novo e repita até o resultado final. Se faltar algo, leia o detalhe da regra no Gate.",
            "Exporte as evidências pós-reinício.",
        ],
        "deliver": "Seção “Evidência ausente” de <code>04_cobertura_gate.md</code> + commit.",
        "think": "Por que “sem evidência” não pode ser tratado como “tudo certo”?",
        "tip": "O detalhe de cada regra no Gate diz exatamente o que falta.",
    },
    {
        "num": 7, "title": "Decisão de release", "time": "20 min", "criterion": "Critério 6 · 6 pts", "link": "laboratorio:report",
        "goal": "Recomendar o que liberar, com argumentos verificáveis.",
        "do": [
            "Para cada candidato, escreva a recomendação e a justificativa <strong>citando identificadores</strong>.",
            "Registre riscos residuais e limitações da sua análise.",
        ],
        "deliver": "<code>05_decisao_release.md</code> + commit.",
        "think": "Que evidência te faria mudar de opinião? Se não existe nenhuma, a decisão é fé, não engenharia.",
        "tip": "Uma boa decisão deixa claro o que se sabe, o que não se sabe e o que seria preciso para saber.",
    },
    {
        "num": 8, "title": "Uso de IA e reflexão ética", "time": "20 min", "criterion": "Critério 7 · 4 pts", "link": None,
        "goal": "Declarar com honestidade como usou a IA e refletir sobre limites e responsabilidade.",
        "do": [
            "Declare ferramenta, versão, data/hora, prompt, resposta bruta e verificações humanas.",
            "Responda às perguntas P1 a P8 com argumentação <strong>própria</strong>.",
        ],
        "deliver": "<code>06_ia_etica.md</code> + commit.",
        "think": "Que parte da sua entrega você não conseguiria defender oralmente sem a IA ao lado?",
        "tip": "A correção pode incluir uma arguição oral curta sobre a sua entrega.",
    },
    {
        "num": 9, "title": "Fechamento e entrega", "time": "10 min", "criterion": "Todos", "link": None,
        "goal": "Validar o formato, gerar o pacote e enviar pelo Canvas.",
        "do": [
            "Gere o histórico Git e rode o validador; corrija todos os <strong>ERROS</strong> (o validador não dá nota).",
            "Gere o ZIP e envie pelo Canvas. Confirme que o arquivo aparece anexado com status “Enviado”.",
        ],
        "deliver": "<code>PF-MATRICULA-sobrenome.zip</code> no Canvas.",
        "think": "Releia a rubrica com a sua entrega aberta: você consegue apontar onde cada item é atendido?",
        "tip": "Entregue com folga. Depois do prazo há desconto diário.",
    },
]

CRITERIA = [
    ("1", "Execução e registro das evidências", "6,0"),
    ("2", "Análise de dados e indicadores", "6,0"),
    ("3", "Interpretação do modelo de risco", "4,0"),
    ("4", "Casos de teste com IA", "8,0"),
    ("5", "Cobertura e Quality Gate", "6,0"),
    ("6", "Decisão de release justificada", "6,0"),
    ("7", "Uso responsável da IA e reflexão ética", "4,0"),
]

COMMANDS = [
    ("Preparar (uma vez)", "Windows: preparar.bat · macOS/Linux: ./preparar.sh"),
    ("Iniciar", "Windows: iniciar.bat · macOS/Linux: ./iniciar.sh"),
    ("Criar pasta de entrega", "PY tools/validar_entrega.py --iniciar"),
    ("Ver minha atribuição", "PY tools/validar_entrega.py --atribuicao SUA_MATRICULA"),
    ("Exportar evidências", "PY setup_lab.py manage exportar_evidencias"),
    ("Exportar após reinício", "PY setup_lab.py manage exportar_evidencias --saida entrega/evidencias/evidencias_pos_reset.json"),
    ("Reiniciar a atividade", "PY setup_lab.py reset --confirm"),
    ("Gerar histórico Git", "PY tools/validar_entrega.py --historico"),
    ("Validar a entrega", "PY tools/validar_entrega.py"),
    ("Gerar o ZIP", "PY tools/validar_entrega.py --zip SUA_MATRICULA seu_sobrenome"),
    ("Diagnóstico", "PY setup_lab.py doctor"),
]

DELIVERABLES = [
    "00_identificacao.md", "01_dados_indicadores.md", "02_modelo_risco.md",
    "03_casos_ia/prompt_completo.txt", "03_casos_ia/resposta_bruta.txt", "03_casos_ia/casos.json", "03_casos_ia/revisao_humana.md",
    "04_cobertura_gate.md", "05_decisao_release.md", "06_ia_etica.md",
    "evidencias/evidencias.json", "evidencias/evidencias_pos_reset.json", "evidencias/historico_git.txt",
]

STUDY_TECHNIQUES = [
    ("Preveja antes de ver", "Escreva o que espera antes de abrir um resultado. A diferença entre previsão e realidade é onde você aprende."),
    ("Explique com as suas palavras", "Se você não consegue explicar um número sem olhar a tela, ainda não o entendeu."),
    ("Duvide da fluência", "Respostas bem escritas (da IA ou suas) não são necessariamente corretas. Confira contra o requisito."),
    ("Faça commits pequenos", "Um commit por etapa documenta o seu raciocínio e protege o seu trabalho."),
    ("Registre enquanto faz", "Anote identificadores e decisões na hora; reconstruir depois custa mais e erra mais."),
]
