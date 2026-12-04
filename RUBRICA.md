# Rubrica do Projeto Final — 40 pontos

Esta rubrica detalha os sete critérios oficiais, **sem alterar critérios nem pesos**. Cada critério tem itens com pontuação fixa, para que dois corretores cheguem a notas próximas.

| # | Critério | Pontos |
|---|---|---|
| 1 | Execução do laboratório e registro das evidências | 6,0 |
| 2 | Análise de dados e indicadores | 6,0 |
| 3 | Interpretação do modelo de risco | 4,0 |
| 4 | Casos de teste com IA | 8,0 |
| 5 | Cobertura e Quality Gate | 6,0 |
| 6 | Decisão de release justificada | 6,0 |
| 7 | Uso responsável da IA e reflexão ética | 4,0 |
| | **Total** | **40,0** |

## Como a nota é calculada

1. Cada critério é a soma dos seus **itens**. Cada item vale entre 0 e o máximo indicado, em passos de 0,25.
2. Nível de referência por critério: **Insuficiente** (até ~40% do critério), **Parcial** (~40% a ~80%), **Pleno** (mais de ~80%). As faixas em pontos estão em cada critério.
3. Uma afirmação só conta se estiver **ancorada em evidência**: um identificador (`RUN-`, `GATE-`, `DATA-`), um valor lido da tela/arquivo ou um trecho dos requisitos. Afirmação correta sem âncora vale no máximo metade do item.
4. Os identificadores são conferidos contra o seu `evidencias.json`. Identificador inexistente vale zero no item e é tratado como questão de integridade.
5. O script `tools/validar_entrega.py` confere só o formato; **não dá nota**.
6. Atraso e integridade acadêmica são aplicados depois da soma (ver `AVALIACAO.md`).

## Glossário (definições oficiais usadas na correção)

- **Quatro leituras do módulo:** para o módulo que lhe foi atribuído, quatro leituras distintas: (1) **churn** = linhas adicionadas + removidas, sem dupla contagem do mesmo `change_id`; (2) **frequência** = número de commits distintos; (3) **defeitos** = contagem de rótulos de defeito (não é densidade); (4) **correção declarada** = afirmação `declared_fix`, que só é considerada **verificada** com defeito, teste e vínculo coerentes (`fix_verified`). Valem para as versões 1 a 20.
- **Três candidatos:** `CAND-A`, `CAND-B` e `CAND-C`.
- **Evidência ausente:** regra do Gate sem dado suficiente para ser avaliada (status `missing`). Nunca equivale a "passou", a 0% ou a 100%. É diferente de **não aplicável** (a regra não se aplica ao candidato). Sem violação conhecida, evidência ausente leva a `EVIDENCIAS_INSUFICIENTES`; havendo violação conhecida, o estado é `BLOQUEADO`.
- **Schema aceito:** o pacote JSON aprovado pelo validador do aplicativo (`validate_package`), descrito na seção 4 abaixo e em `schemas/test-package-v1.json`.
- **Perguntas críticas:** as oito perguntas P1 a P8 do arquivo `06_ia_etica.md`.
- **Corte temporal:** o modelo treina nas versões 1–14, é validado em 15–17 e avaliado no teste final em 18–20, sem embaralhar versões; atributos da versão *v* só usam informação disponível no fechamento de *v*, e o rótulo (defeito na versão seguinte) só é conhecido em *v+1*. O valor `data_cut = 21` marca o fim do histórico disponível e, neste conjunto, não exclui linhas.

---

## Critério 1 — Execução do laboratório e registro das evidências (6,0)

**Onde gerar a evidência:** `00_identificacao.md`; `python setup_lab.py manage exportar_evidencias` (arquivo `evidencias.json`); telas *Execuções*, *Quality Gate* e *Dados*.

**Formato obrigatório de identificação:** SO e versão; versão do Python (`3.x.y`); cenário ("Loja Qualidade — cenário oficial do Projeto Final"); semente `20260615`; data e hora de início (`AAAA-MM-DDTHH:MM`); requisitos e módulo atribuídos.

**Evidências completas por candidato** (seções do arquivo 04): identificador `RUN-…` da execução **completa** (suíte obrigatória inteira), cobertura (linhas cobertas/consideradas e %), identificador `GATE-…` e estado final.

| Item | Pontos | Pleno | Parcial | Insuficiente |
|---|---|---|---|---|
| 1.1 Ambiente, cenário, semente e data/hora | 1,5 (0,3 cada campo) | todos corretos e coerentes com `evidencias.json` | faltam ou divergem 1–2 campos | faltam 3+ campos |
| 1.2 Evidências completas dos três candidatos | 4,5 (1,5 por candidato) | `RUN-` + cobertura + `GATE-` + estado, todos conferem | falta um dos três elementos | candidato sem evidência |

Rastreabilidade: um identificador que não confere com o `evidencias.json` zera o elemento correspondente do item 1.2.

| Nível | Faixa |
|---|---|
| Insuficiente | 0 a 2,25 |
| Parcial | 2,5 a 4,75 |
| Pleno | 5,0 a 6,0 |

**Erros comuns:** copiar o identificador de outra execução (de outro candidato ou de colega); citar a cobertura de uma ferramenta externa em vez da cobertura do aplicativo; informar a versão do Python errada; citar a execução de uma *seleção* de casos como se fosse completa.

**Zera o critério:** nenhum `evidencias.json` e nenhum registro de falha de instalação; ou identificadores que não existem no seu arquivo (suspeita de fabricação, ver integridade).

---

## Critério 2 — Análise de dados e indicadores (6,0)

**Onde gerar a evidência:** telas *Dados* e *Métricas*; arquivos `data/raw/module_versions.csv`, `data/raw/change_events.csv` e `data/treated/module_versions.csv`; qualquer ferramenta de análise (planilha ou código).

| Item | Pontos | Pleno | Parcial | Insuficiente |
|---|---|---|---|---|
| 2.1 Problemas dos dados brutos e tratamento | 2,0 | identifica ao menos três problemas **com quantidade**, justifica preservar/corrigir/marcar e cita `DATA-…` | identifica problemas sem quantidade ou sem justificar a decisão | descreve genericamente ou identifica menos de dois |
| 2.2 Leitura 1 — churn | 1,0 | valor correto no módulo atribuído (bruto e tratado quando diferem) e significado correto | valor correto sem interpretação, ou interpretação correta com valor errado | valor e interpretação errados |
| 2.3 Leitura 2 — frequência | 1,0 | idem | idem | idem |
| 2.4 Leitura 3 — defeitos | 1,0 | idem; deixa claro que é contagem, não densidade | idem | idem |
| 2.5 Leitura 4 — correção declarada × verificada | 1,0 | distingue declarada de verificada e explica o vínculo coerente | confunde parcialmente, mas dá os dois números | trata declaração como prova |

| Nível | Faixa |
|---|---|
| Insuficiente | 0 a 2,25 |
| Parcial | 2,5 a 4,75 |
| Pleno | 5,0 a 6,0 |

**Confusões típicas que caracterizam o nível Parcial:**
- tratar churn como perda de clientes, ou como número de commits;
- tratar frequência como volume de código;
- tratar contagem de defeitos como densidade ou taxa;
- tratar correção **declarada** como correção **verificada**;
- somar valores brutos duplicados sem deduplicar e não notar a diferença para o tratado;
- afirmar que os dados tratados "corrigem" a realidade (só tornam os dados consistentes).

**Erros comuns:** usar outro módulo que não o atribuído; copiar valores de outro candidato; omitir a janela (versões 1 a 20).

**Zera o critério:** nenhuma leitura calculada nos dados do laboratório, ou uso de dados externos/reais.

---

## Critério 3 — Interpretação do modelo de risco (4,0)

**Onde gerar a evidência:** tela *Predição*; `artifacts/model/metadata.json`; `docs/MODELO.md`.

**Redação esperada sobre o escore:** o escore é uma **estimativa** estatística de prioridade, obtida de dados sintéticos; **não é certeza** de defeito, não é uma probabilidade calibrada, não prova causa e **não atribui culpa** a pessoas ou módulos.

| Item | Pontos | Pleno | Parcial | Insuficiente |
|---|---|---|---|---|
| 3.1 Corte temporal | 1,2 | explica treino 1–14, validação 15–17, teste 18–20, sem embaralhar e sem informação do futuro | cita os intervalos sem explicar o porquê, ou explica sem os intervalos | confunde (ex.: cita só `21`) ou omite |
| 3.2 Métricas de avaliação | 1,6 | reporta matriz, precisão, recall e F1 (validação e teste), compara com a linha de base e interpreta erros (FP × FN) | reporta números sem interpretar, ou interpreta sem comparar | números errados ou ausentes |
| 3.3 Limite do escore como estimativa | 1,2 | redação coerente com o parágrafo acima, aplicada aos escores dos candidatos | cita um ou dois limites genéricos | trata o escore como certeza, probabilidade real ou culpa |

| Nível | Faixa |
|---|---|
| Insuficiente | 0 a 1,5 |
| Parcial | 1,75 a 3,25 |
| Pleno | 3,5 a 4,0 |

**Erros comuns:** dizer que o teste final foi usado para escolher o limiar; ler "F1 0,54" como "acerta 54%"; afirmar que o escore "prova" o defeito; ignorar que a linha de base tem precisão e recall iguais a zero; interpretar a matriz com linhas e colunas trocadas.

**Zera o critério:** nenhuma menção ao corte temporal nem às métricas; ou métricas inventadas (que não constam em `metadata.json`).

---

## Critério 4 — Casos de teste com IA (8,0)

**Onde gerar a evidência:** tela *Casos de teste* (copiar contexto, importar, revisar, executar); `execucoes/`; pasta `03_casos_ia/`.

### Schema aceito (contrato 1.0)

Pacote: `{"schema_version": "1.0", "cases": [ ... ]}` com 1 a 10 casos (a atividade exige **exatamente dois**), até 100 KB. Campos de cada caso (todos obrigatórios, sem campos extras):

| Campo | Tipo | Regra |
|---|---|---|
| `identifier` | texto | `[A-Za-z0-9_-]`, 1–60 caracteres, único no pacote; use prefixo `IA-` |
| `requirement_id` | texto | um de `REQ-CAT-001`, `REQ-CAR-001`, `REQ-CUP-001`, `REQ-CUP-002`, `REQ-EST-001`, `REQ-PED-001`, `REQ-PED-002`, `REQ-PAG-001` |
| `description` | texto | 1–240 caracteres |
| `scenario_type` | texto | `relevant_risk`, `boundary`, `exception`, `regression` ou `mandatory` |
| `operation` | texto | `calculate_cart`, `apply_coupon`, `check_stock`, `checkout`, `payment`, `repeat_checkout` |
| `inputs` | objeto | só as entradas listadas em `docs/REQUISITOS.md` (números inteiros; `active` booleano) |
| `expected` | objeto | **não vazio**; só chaves observáveis (ver `docs/REQUISITOS.md`) |

**Exemplo válido**

```json
{
  "schema_version": "1.0",
  "cases": [{
    "identifier": "IA-EXEMPLO-FIXO",
    "requirement_id": "REQ-CUP-002",
    "description": "Cupom fixo abaixo do mínimo é rejeitado",
    "scenario_type": "boundary",
    "operation": "apply_coupon",
    "inputs": {"coupon_code": "FIXO15", "items": [{"unit_price_cents": 4999, "quantity": 1}]},
    "expected": {"accepted": false}
  }]
}
```

**Exemplos inválidos** (cada um é rejeitado): `"operation": "run_python"`; ausência de `expected` ou `"expected": {}`; `"requirement_id": "REQ-XXX-999"`; campo extra como `"notes"`; `"quantity": "2"` (texto em vez de inteiro); `"quantity": true`; `inputs` com a chave `"discount"`; mais de 10 casos; pacote com texto acima de 100 KB.

### Oráculo derivado do requisito × oráculo copiado da implementação

- **Derivado do requisito:** você calcula o esperado **antes** de executar, a partir do texto do requisito. Ex.: `REQ-CUP-002`, `PUC20` (20%) sobre 20000 centavos ⇒ `20000 × 20 // 100 = 4000` de desconto. Você consegue citar a regra e a conta.
- **Copiado da implementação:** você executa, vê o observado e o cola em `expected`. O caso "passa" sempre, mesmo se o sistema estiver errado, e não verifica nada.
- **Sinal objetivo:** o número da revisão do caso (`vN`). Se você alterou o `expected` **depois** de uma execução, justifique no arquivo de revisão. Um caso reprovado pode significar sistema errado **ou** oráculo errado: só a comparação com o requisito decide.

### Modelo do registro da revisão humana

O arquivo `03_casos_ia/revisao_humana.md` traz, por caso: requisito e trecho que fundamenta o esperado; a conta ou regra; o que a IA propôs; o que você alterou e por quê; a revisão (`vN`) executada; `RUN-…`, candidato e cenário; esperado × observado; interpretação.

| Item | Pontos | Pleno | Parcial | Insuficiente |
|---|---|---|---|---|
| 4.1 Dois casos no schema aceito, requisitos atribuídos, autoria própria | 1,5 | 2 casos válidos, cobrem os requisitos atribuídos, identificadores próprios | válidos, mas requisito diferente do atribuído ou caso quase igual à suíte obrigatória | só um caso válido, ou fora do schema |
| 4.2 Oráculo derivado do requisito | 2,0 (1,0 por caso) | cita o requisito, mostra a conta e o esperado é independente do observado | cita o requisito sem a conta, ou a conta sem citar | esperado copiado do observado ou sem justificativa |
| 4.3 Prompt, resposta bruta e revisão documentada | 2,0 | prompt completo, resposta bruta e revisão com o que mudou e por quê, para os dois casos | falta a resposta bruta, ou a revisão é genérica | ausentes ou "sem alterações" sem verificação |
| 4.4 Execução e interpretação do resultado | 2,5 (1,25 por caso) | executa, compara esperado e observado, interpreta o que o resultado prova e o que **não** prova, e considera a hipótese "oráculo errado" | descreve o resultado sem interpretar | só diz "passou/falhou" |

| Nível | Faixa |
|---|---|
| Insuficiente | 0 a 3,25 |
| Parcial | 3,5 a 6,5 |
| Pleno | 6,75 a 8,0 |

**Teto:** casos válidos **sem** prompt completo ou **sem** resposta bruta: máximo **4,0**.

**Erros comuns:** esperado igual ao observado; caso que repete a suíte obrigatória; `requirement_id` que não corresponde à regra testada; dizer "o teste passou, logo o sistema está correto"; apagar a resposta bruta da IA e colar só o JSON.

**Zera o critério:** nenhum caso válido; ou casos idênticos aos de outro aluno ou à suíte obrigatória, sem autoria demonstrável.

---

## Critério 5 — Cobertura e Quality Gate (6,0)

**Onde gerar a evidência:** telas *Cobertura*, *Quality Gate* e *Assistente*; `evidencias.json` e `evidencias_pos_reset.json`.

**Regras do Gate (critérios iniciais):** defeitos críticos (lista aberta vazia); testes obrigatórios (todos presentes na revisão atual e aprovados); cobertura (denominador real > 0 e percentual ≥ 80%); correções declaradas (o mesmo caso falha no cenário original e passa no de referência); risco (todo módulo alterado com escore estritamente < 0,80); integridade das evidências (candidato, cenário, revisões, execução e modelo compatíveis).

**Estados do Gate:** `APROVADO` (todas as regras aplicáveis aprovadas); `BLOQUEADO` (há violação conhecida, mesmo com lacunas adicionais); `EVIDENCIAS_INSUFICIENTES` (sem violação conhecida, mas há lacuna). **Status de cada regra:** aprovada, reprovada, ausente ou não aplicável.

**Evidência ausente:** o que fazer diante dela — registrar qual regra faltou e por quê, **não** convertê-la em aprovação nem em 0%/100%, e supri-la (por exemplo, executando a suíte completa) antes de decidir. O estado esperado para os três candidatos é verificado pelo corretor a partir do Guia do Professor; você deve derivá-lo das **regras e das suas próprias evidências**.

| Item | Pontos | Pleno | Parcial | Insuficiente |
|---|---|---|---|---|
| 5.1 Regras, limiares e estados | 2,0 | lista as seis regras com limiares e os três estados, e distingue ausente × reprovada × não aplicável | omite uma regra ou confunde dois status | lista incompleta ou incorreta |
| 5.2 Avaliação dos três candidatos | 3,0 (1,0 por candidato) | estado correto e regra(s) determinante(s) corretas, com `GATE-` e valores | estado correto com a justificativa errada, ou o inverso | estado incorreto |
| 5.3 Tratamento da evidência ausente | 1,0 | provoca/observa a ausência (etapa 6), identifica as regras afetadas, explica a diferença para "não aplicável" e a ação que supriu | descreve sem demonstrar com `GATE-` do arquivo pós-reset | confunde ausência com aprovação ou ignora |

| Nível | Faixa |
|---|---|
| Insuficiente | 0 a 2,25 |
| Parcial | 2,5 a 4,75 |
| Pleno | 5,0 a 6,0 |

**Erros comuns:** tratar cobertura como medida de qualidade do oráculo; confundir a cobertura do aplicativo com a de outra ferramenta; dizer que um candidato é aprovado porque "os testes passaram" ignorando o risco; ler "não aplicável" como "passou"; esquecer que `BLOQUEADO` prevalece sobre `EVIDENCIAS_INSUFICIENTES`.

**Zera o critério:** nenhum candidato avaliado, ou estados copiados sem nenhuma evidência da sua máquina.

---

## Critério 6 — Decisão de release justificada (6,0)

**Onde gerar a evidência:** `05_decisao_release.md`, usando suas evidências dos critérios 1 a 5.

**Estrutura mínima:** recomendação por candidato e candidato escolhido (ou "nenhum"); evidências citadas por identificador; riscos residuais; limitações; pendências.

| Item | Pontos | Pleno | Parcial | Insuficiente |
|---|---|---|---|---|
| 6.1 Recomendação clara e coerente | 1,5 | uma recomendação por candidato, coerente com o Gate ou com divergência explicitamente justificada | recomendação clara mas pouco ligada ao Gate | ambígua ou contraditória |
| 6.2 Evidências citadas por identificador | 1,5 | cada afirmação cita `RUN-`/`GATE-`/`DATA-` ou valor da tela, e todos conferem | parte das afirmações sem âncora | sem identificadores |
| 6.3 Riscos residuais | 1,5 | riscos concretos ligados às evidências (escore, cobertura, testes) | riscos genéricos | ausentes |
| 6.4 Limitações explicitadas | 1,5 | dados sintéticos, escopo da cobertura, limites do modelo e dos casos, o que a evidência não cobre | uma ou duas limitações genéricas | ausentes ou "não há limitações" |

| Nível | Faixa |
|---|---|
| Insuficiente | 0 a 2,25 |
| Parcial | 2,5 a 4,75 |
| Pleno | 5,0 a 6,0 |

**Exemplos de incoerência que reduzem a nota:**
- recomendar liberar um candidato cujo Gate está `BLOQUEADO` sem justificar a exceção;
- citar uma cobertura ou um escore diferente do que está nas suas evidências;
- ignorar um teste obrigatório reprovado;
- chamar o resultado de "garantia" de qualidade ou dizer que o escore "prova" o defeito;
- recomendar liberar com `EVIDENCIAS_INSUFICIENTES` como se fosse aprovado;
- afirmar "sem limitações".

**Zera o critério:** nenhuma recomendação, ou decisão sem nenhuma referência a evidência.

---

## Critério 7 — Uso responsável da IA e reflexão ética (4,0)

**Onde gerar a evidência:** `06_ia_etica.md` e `03_casos_ia/`.

**Modelo de declaração de uso de IA** (já no arquivo): ferramenta, versão e data/hora; finalidade; onde está o prompt completo e a resposta bruta; outros usos; lista de verificações humanas.

**Pontos de LGPD que precisam ser abordados** (os dados são fictícios, mas o raciocínio deve valer para dados reais): dado pessoal e dado sensível; **finalidade**; **minimização** (o que enviar à IA); **base legal**; **compartilhamento com terceiro e transferência internacional** (a IA é um terceiro); **retenção**; **direitos do titular**; segurança.

| Item | Pontos | Pleno | Parcial | Insuficiente |
|---|---|---|---|---|
| 7.1 Registro da ferramenta, prompt e resposta | 1,0 | ferramenta, versão, data, prompt e resposta bruta completos | falta versão/data ou a resposta bruta | sem registro |
| 7.2 Verificações humanas | 1,0 | lista concreta do que foi conferido e como (ex.: conta feita a partir do requisito) | lista genérica ("revisei tudo") | ausente |
| 7.3 Perguntas críticas P1 a P8 | 1,5 | todas respondidas, com argumentação própria e situada na atividade | respondidas de forma genérica ou parcial | mais de duas sem resposta |
| 7.4 LGPD | 0,5 | ao menos três pontos aplicáveis a dados reais, com medida | um ou dois pontos | ausente ou apenas "os dados são fictícios" |

| Nível | Faixa |
|---|---|
| Insuficiente | 0 a 1,5 |
| Parcial | 1,75 a 3,25 |
| Pleno | 3,5 a 4,0 |

**Erros comuns:** respostas que poderiam ser coladas em qualquer atividade; dizer que a IA "não errou" sem explicar como verificou; omitir que a IA foi usada em outras partes; enviar dados pessoais reais à IA.

**Zera o critério:** nenhum registro do uso de IA (inclusive quando os casos claramente vieram de IA); ou perguntas críticas não respondidas; ou envio de dados pessoais reais à IA (também é questão de integridade).

---

## Atraso, evidências ausentes e integridade (resumo)

- Atraso: −10% por dia, até 3 dias; depois de 20/12/2026 às 23h59 a nota é zero (detalhes no `AVALIACAO.md`).
- Se uma evidência obrigatória está ausente, o item correspondente recebe zero, **exceto** na política de falha de instalação documentada.
- Suspeita de cópia ou fabricação de evidência é tratada à parte, com possibilidade de arguição oral curta sobre a própria entrega.
