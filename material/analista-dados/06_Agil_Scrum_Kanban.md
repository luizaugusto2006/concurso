# 🏃 ÁGIL: SCRUM, KANBAN E FLUXO DE TRABALHO — RESUMO FOCADO NA VAGA

> **Vaga:** Analista de Dados · Michelin · Manaus
> **Requisitos atendidos aqui:** processos de gestão de projetos ágeis (Scrum, Kanban) · métricas de desempenho

---

## 📖 Conteúdo

### 1. Por que ágil na vaga de analista
- Empresas usam ágil para **entregar valor em ciclos curtos**, em vez de um gigante no fim.
- O analista trabalha em **times multidisciplinares** (dados + negócios + TI) e precisa falar a linguagem de PO, SM e stakeholders.
- "Ágil" também aparece como **métrica de desempenho do time** (lead time, vazão, cumprimento de meta) — algo que o analista pode medir.

### 2. Scrum — os 3 papéis

| Papel | Responsabilidade | No dia a dia do analista |
|---|---|---|
| **Product Owner (PO)** | Define **o que** e **por quê**; cuida do Product Backlog e do valor do produto | Ele prioriza os relatórios/painéis que você entrega |
| **Scrum Master (SM)** | Facilita o processo, remove impedimentos, protege o time | Ajuda quando a entrega trava (ex.: acesso ao banco) |
| **Time de Desenvolvimento** | Multifuncional e autoorganizado; entrega o Incremento | **Você** executa, estima, discute e entrega |

> Nota: o Scrum Guide diz que **o time é dono de como** executar; o PO é dono do **quê**; o SM é guardião do processo.

### 3. Scrum — os 4 eventos (em tabela)

| Evento | Quem participa | Tempo/caixa | Objetivo |
|---|---|---|---|
| **Sprint Planning** | Time inteiro | limite da Sprint (ex.: 2h em Sprint de 1 semana) | Definir a **meta da Sprint** e escolher itens do backlog para trabalhar |
| **Daily (Daily Scrum)** | Time, máx. 15 min | todo dia, mesmo horário | Sincronizar: ontem, hoje, impedimentos |
| **Sprint Review** | Time + stakeholders | ao fim da Sprint (ex.: 1h) | **Demonstrar** o Incremento e coletar feedback |
| **Retrospectiva** | Só o Time Scrum | ao fim da Sprint (ex.: 1h) | Melhorar o **processo**: o que manter, melhorar, parar |

**Sprint** = janela fixa (1 a 4 semanas) em que se cria algo concreto e utilizável. Ao final, o Incremento deve estar **Pronto**.

### 4. Scrum — os 3 artefatos (em tabela)

| Artefato | O que é | Quem cuida | Regra-chave |
|---|---|---|---|
| **Product Backlog** | Lista **ordenada** de tudo que o produto precisa (features, correções, melhorias) | PO | Itens no topo são mais claros e detalhados |
| **Sprint Backlog** | Subconjunto do Product Backlog escolhido para a Sprint + plano de execução | Time | É o compromisso da Sprint |
| **Incremento** | O produto pronto e utilizável ao fim da Sprint | Time | Só soma valor se atender à **Definição de Pronto** |

**Transparência, inspeção e adaptação** são os 3 pilares que sustentam tudo (Scrum Guide).

### 5. Definição de Pronto (Definition of Done)
Critério objetivo e **compartilhado** que um item precisa ter para ser considerado terminado. Sem ela, "pronto" vira opinião.

**Exemplo para relatório/painel:**
- [ ] Testado com dados reais e amostra conferida
- [ ] Sem nulos/duplicatas não tratados (qualidade de bases)
- [ ] Métricas validadas com o stakeholders (fórmula aprovada)
- [ ] Código/consulta versionado e documentado
- [ ] Publicado no ambiente combinado (Power BI Service / repositório)
- [ ] Feedback do PO coletado na Review

### 6. Kanban — princípios e funcionamento
**Princípios (mais cobrados):**
1. **Comece pelo estado atual** (fluxo existente) e mude o mínimo possível.
2. **Fluência**: limite o trabalho em progresso para **maximizar o fluxo** (não a ocupação).
3. **Gerenciar o fluxo**: medir e otimizar o caminho das coisas até a entrega.
4. **Tornar políticas explícitas**: regras do quadro escritas e visíveis.
5. **Melhoria contínua** (kaizen) com base em dados históricos.
6. **Colaboração em ciclos curtos**: sync frequente com base em números.

**WIP limit (limite de trabalho em progresso):** número máximo de cartões por coluna. Ex.: coluna "Em análise" com **WIP = 3** → se está cheia, nada entra até liberar. Evita multitarefa e reduz lead time.

**Métricas do Kanban:**
| Métrica | Definição | Fórmula |
|---|---|---|
| **Lead time** | do pedido até a entrega ao cliente | data de entrega − data de entrada da demanda |
| **Cycle time (tempo de ciclo)** | do início real do trabalho até a entrega | data de entrega − data de início |
| **Vazão (throughput)** | itens **concluídos** por período | nº de itens entregues / período |

> Lead time ≥ cycle time (o pedido pode esperar na fila antes de começar). Reduzir filas (WIP baixo) reduz os dois.

**Colunas típicas:** `Backlog → A fazer → Em análise → Em execução → Em revisão → Concluído`.

### 7. Scrum × Kanban (tabela comparativa — cai em entrevista)

| Aspecto | Scrum | Kanban |
|---|---|---|
| **Cadência** | Sprints fixas (time-boxed) | Fluxo contínuo, sem sprints obrigatórios |
| **Papéis** | PO, Scrum Master, Time | Sem papéis fixos (há funções, não obrigações) |
| **Artefatos** | Product Backlog, Sprint Backlog, Incremento | Colunas do quadro, cartões, WIP limit |
| **Compromisso** | Meta da Sprint + Incremento | Continuidade do fluxo e limites de WIP |
| **Mudança** | Itens novos entram na próxima Sprint | Pode entrar a qualquer momento (dentro do WIP) |
| **Métricas típicas** | velocidade, burndown | lead time, cycle time, vazão |
| **Ritmo** | eventos fixos (planning, daily, review, retro) | eventos opcionais (ex.: replenishment, review de fluxo) |
| **Quando usar** | produto com entregas em ciclos e prioridades claras | demandas variáveis e contínuas (suporte, manutenção) |
| **Em comum** | transparência, inspeção, adaptação, melhoria contínua, trabalho visível | idem |

**Atenção:** as duas **podem coexistir** (ex.: sprints de 2 semanas + quadro Kanban com WIP limit dentro da sprint).

### 8. Como isso aparece em entrevistas e no dia a dia do analista
**Perguntas prováveis:**
- Qual a diferença entre Scrum e Kanban?
- O que é WIP limit e qual problema ele resolve?
- Explique o Product Backlog e quem o prioriza.
- O que acontece na Sprint Retrospectiva?
- O que significa "Definição de Pronto" para você?
- Como você mediria a performance do nosso time?

**No dia a dia do analista:**
- Participar da **Daily** falando em 3 frases: o que entregou, o que vai entregar, o que trava.
- Trazer **dados para a Retrospectiva** (lead time, nº de requisições, SLA) — o analista é quem transforma fluxo em número.
- Escrever **histórias de usuário** com critérios de aceite claros:
  *"Como gestor de logística, quero um painel de entregas atrasadas por dia, para agir antes do pico."*
- Atualizar o quadro e avisar quando um item muda de coluna (**radar de transparência**).
- Priorizar com o PO usando critérios de valor, esforço e risco.

---

## 🔗 Links para estudar

- [Scrum Guide (oficial)](https://scrumguides.org/)
- [Atlassian — Scrum](https://www.atlassian.com/agile/scrum)
- [Atlassian — Kanban](https://www.atlassian.com/agile/kanban)
- [Scrum.org](https://www.scrum.org/)

---

## 📄 Modelos para copiar

### Modelo 1 — Board Kanban em texto (colunas com cartões-exemplo)
```text
KANBAN — Demandas do time de Dados (WIP: 3 por coluna ativa)

| BACKLOG | A FAZER | EM ANÁLISE (WIP 3) | EM EXECUÇÃO (WIP 2) | EM REVISÃO (WIP 2) | CONCLUÍDO |
|---|---|---|---|---|---|
| Painel de absenteísmo | — | D-128 KPI de SLA da fila | D-121 Dashboard de vendas AM | D-119 Base de nulos (QA) | D-110 Relatório semanal (OK) |
| Automação de e-mail diário | — | D-127 Tratamento duplicatas | D-122 Previsão de demanda | D-118 Query de receita | D-105 Ranking de lojas (OK) |
| Cruzar base RH × ponto | — | (vaga) | — | — | D-101 Carga mensal (OK) |

POLÍTICAS EXPLÍCITAS:
- Cartão só avança de coluna se o critério de aceite estiver cumprido.
- Coluna "Em execução" cheia? Nada novo entra até sair um item.
- Itens parados > 5 dias viram assunto na daily (gerenciamento de fluxo).
```

### Modelo 2 — Cerimônica daily (o que cada um fala) — 15 min
```text
DAILY (09:10, em pé, só o time de Dados)

Scrum Master abre o timer (15 min) e acompanha o quadro.

ANALISTA A (ontem → hoje → impedimento):
  "Ontem fechei a query de receita por loja (D-119 em revisão).
   Hoje valido os números com o financeiro.
   Nenhum impedimento."

ANALISTA B (ontem → hoje → impedimento):
  "Ontem tratei os nulos da base de pedidos (D-127).
   Hoje sigo para a rotina de duplicatas e publico o CSV.
   Travado no acesso de leitura à tabela X — preciso do SM."

DESENVOLVEDOR:
  "Ontem ajustei o job de carga das 6h.
   Hoje deixo a automatização notificando falhas por e-mail."

SM (após as falas, fora da hora do time):
  "Anoto o impedimento do acesso e resolvo com a TI hoje.
   D-121 está em execução: precisa de ajuda? Fora da daily."
```

### Modelo 3 — Roteiro de priorização de backlog (critérios em tabela)
| Critério | Pergunta-chave | Nota (1–5) | Peso | Ponderado |
|---|---|---|---|---|
| **Valor de negócio** | Quanto impacta receita, custo ou cliente? | 5 | ×3 | 15 |
| **Urgência / prazo** | Tem data comprometida (legal, operacional)? | 4 | ×3 | 12 |
| **Esforço** | Quanto tempo/ferramenta gasta? (quanto **menor**, melhor) | 2 | ×2 | 4 (esforço baixo = nota alta) |
| **Risco / dependência** | Depende de acesso, base ou pessoa? | 3 | ×2 | 6 |
| **Alinhamento estratégico** | Liga aos objetivos do ano da área? | 5 | ×2 | 10 |
| **Qualidade de dados** | Base está pronta/confiável? | 2 | ×1 | 2 |
| **TOTAL** | — | — | — | **49** |

**Como usar:**
1. Escreva cada item do Product Backlog como história de usuário + critérios de aceite.
2. Atribua notas (1–5) e pesos com o PO — pesos são **política explícita** do time.
3. Ordene do maior para o menor total → é a **ordem do Product Backlog**.
4. Reavalie a cada Sprint Planning (prioridade pode mudar com novo dado).
5. Itens grandes ("epics") quebrados em itens de ≤ 2 dias de esforço.

**Fórmula de peso usada acima:** (Valor×3) + (Urgência×3) + (Esforço×2) + (Risco×2) + (Estratégico×2) + (Dados×1).

---

## ✅ Checklist de revisão

- [ ] Sei explicar os 3 papéis do Scrum (PO, SM, Time) com exemplos
- [ ] Sei listar os 4 eventos da Sprint com objetivo de cada um
- [ ] Sei explicar os 3 artefatos (Product Backlog, Sprint Backlog, Incremento)
- [ ] Sei definir uma Definição de Pronto para um relatório/painel
- [ ] Sei explicar Kanban: princípios, WIP limit, lead time, cycle time, vazão e colunas
- [ ] Sei montar a tabela comparativa Scrum × Kanban de cabeça
- [ ] Sei responder "como medir a performance do time" com métricas de fluxo
- [ ] Sei priorizar um backlog com critérios ponderados em tabela
