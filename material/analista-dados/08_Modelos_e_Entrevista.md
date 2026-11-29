# 🎯 MODELOS E ENTREVISTA — ANALISTA DE DADOS (MICHELIN)

> **Vaga:** Analista de Dados · Michelin · Manaus (AM)
> **Ferramentas-chave:** SQL · Power BI (Power Query, Power Pivot, DAX) · Excel · Scrum/Kanban · Inglês (B1)
> **Competências valorizadas:** visão estratégica, liderança influenciadora, comunicação, capacidade analítica, perfil proativo, foco no cliente

---

## 1. COMO É O PROCESSO SELETIVO DE VAGA DE DADOS EM MULTINACIONAL

Etapas prováveis (ordem pode variar):

| Etapa | O que esperar | Como se preparar |
|---|---|---|
| **1. Candidatura** | Envio de currículo (1 página) + LinkedIn | Use as palavras-chave: SQL, Power BI, DAX, KPI, Scrum |
| **2. Teste online** | Raciocínio lógico/numérico + inglês (SHL/TAF) + às vezes SQL | Pratique com simulados; inglês: ver [07_Ingles_Tecnico.md](07_Ingles_Tecnico.md) |
| **3. Entrevista RH** | Perfil, disponibilidade, salarioário, competências comportamentais | Prepare 5 respostas STAR |
| **4. Entrevista técnica** | SQL, Power BI, modelagem, case prático (dashboard) | Reveja WHERE×HAVING, LEFT×INNER, DAX×M |
| **5. Entrevista cultural / gestor** | Valores da Michelin, fit cultural, liderança | Estude as competências da vaga (abaixo) |
| **6. Proposta** | Oferta e alinhamento de início | Tenha disponibilidade de início clara (vaga em Manaus) |

---

## 2. MÉTODO STAR (para perguntas comportamentais)

| Letra | Inglês | Português | O que escrever/falar |
|---|---|---|---|
| **S** | Situation | **Situação** | Contexto: onde, quando, com quem |
| **T** | Task | **Tarefa** | Qual era a sua missão / o que era esperado de você |
| **A** | Action | **Ação** | O que **VOCÊ** fez (não "nós") — verbos de ação |
| **R** | Result | **Resultado** | Resultado quantificado: %, prazo, ganho. Se der errado, o que aprendeu |

> **Regra de ouro:** 70% do tempo em **Ação** e **Resultado**. Sem número, não convence.

---

## 3. PERGUNTAS TÉCNICAS PROVÁVEIS

### 3.1 SQL

| Tema | Pergunta provável | O que responder (resumo) |
|---|---|---|
| **WHERE × HAVING** | Qual a diferença? | `WHERE` filtra **linhas** antes do agrupamento; `HAVING` filtra **grupos** depois do `GROUP BY` |
| **LEFT × INNER JOIN** | Quando usar cada? | `INNER` só traz quem casa nos dois lados; `LEFT` traz tudo da esquerda mesmo sem correspondência |
| **CTE** | O que é uma CTE? | Tabela temporária definida com `WITH`; deixa a consulta mais legível e permite reaproveitar |
| **NULL** | Como tratar nulos? | `IS NULL`, `COALESCE(coluna, valor)`, `ISNULL` — nunca comparar com `=` |
| **Duplicatas** | Como remover? | `GROUP BY` todas as colunas + `HAVING COUNT(*) > 1`, ou `ROW_NUMBER() OVER (...)` |
| **CASE WHEN** | Para que serve? | Classificações / colunas calculadas condicionais |

### 3.2 Power BI

| Tema | Pergunta provável | O que responder (resumo) |
|---|---|---|
| **DAX × M** | São a mesma coisa? | **M** (Power Query) transforma dados **no carregamento** (ETL); **DAX** calcula **na visualização** (medidas e colunas) |
| **Cardinalidade** | O que é? | Relacionamento 1-*, 1-1, *-*; *-* exige tabela ponte; evitar filtros cruzados que eram resultados |
| **ETL × ELT** | Diferença? | ETL transforma antes de carregar; ELT carrega cru e transforma no destino (data warehouse moderno) |
| **Tabela fato × dimensão** | Por que modelar assim? | **Fato** = eventos/números (vendas); **Dimensão** = contexto (produto, cliente, data). Modelo estrela melhora performance |
| **Medida × coluna calculada** | Diferença? | Medida é calculada sob demanda (leve); coluna calculada ocupa memória — prefira medidas |

### 3.3 Dados (qualidade e métricas)

| Tema | Pergunta provável | O que responder (resumo) |
|---|---|---|
| **Qualidade de dados** | Como garante? | Regras de validação, checagem de nulos/duplicatas, padronização, dicionário de dados |
| **Nulos** | O que faz? | Identifica a causa (não coleta × não aplicável), trata com `COALESCE` ou isola em categoria "Não informado" |
| **KPI** | Como define um KPI? | Ligado a objetivo de negócio, mensurável, com meta e fonte clara. Ex.: taxa de conversão = conversões ÷ visitas |
| **Dashboard ruim** | O que evita? | Gráficos decorativos, falta de pergunta de negócio, sem hierarquia, sem filtro |

---

## 4. PERGUNTAS COMPORTAMENTAIS × COMPETÊNCIAS DA VAGA

| Competência | Pergunta provável |
|---|---|
| **Visão estratégica** | *Como você conecta uma análise de dados a uma decisão de negócio?* |
| **Liderança influenciadora** | *Conte uma vez em que você liderou um projeto sem ser o chefe.* |
| **Comunicação** | *Como você explica um dado técnico para um público não técnico?* |
| **Capacidade analítica** | *Descreva uma situação em que você tomou decisão com dados incompletos.* |
| **Perfil proativo** | *Quando você foi além do que foi pedido no trabalho?* |
| **Foco no cliente** | *Como você lida com um stakeholder que não confia na sua análise?* |

---

## 🔗 LINKS PARA ESTUDAR

- [Job Test Prep](https://www.jobtestprep.com/) — simulados de testes psicométricos
- [Glassdoor Brasil](https://www.glassdoor.com.br/) — experiências de entrevista e salários
- [Microsoft Learn — Power BI](https://learn.microsoft.com/en-us/power-bi/) — documentação oficial
- [SQLZoo](https://sqlzoo.net/) — exercícios de SQL interativos

---

## 📄 MODELOS PARA COPIAR

### Modelo 1 — Currículo de 1 página (estrutura com placeholders)

```markdown
# [SEU NOME COMPLETO]
[Telefone] · [e-mail] · [cidade/UF] · [linkedin.com/in/seu-perfil] · [github.com/seu-usuario]

## OBJETIVO
Analista de Dados com experiência em SQL, Power BI e Excel, buscando
aplicar capacidade analítica e comunicação clara para transformar dados
em decisões de negócio em ambiente multinacional.

## COMPETÊNCIAS TÉCNICAS
SQL (JOINs, CTE, HAVING, janelas) · Power BI (Power Query, Power Pivot, DAX)
· Excel avançado (PROCV, SOMASE, tabelas dinâmicas) · Git/GitHub
· Metodologias ágeis (Scrum, Kanban) · Inglês (B1)

## EXPERIÊNCIA PROFISSIONAL
### [CARGO] — [Empresa] | [mês/ano] a [mês/ano]
- Desenvolvi dashboards em Power BI que acompanharam [KPI] e reduzir em
  [X]% o tempo de relatórios manuais.
- Escrevi consultas SQL (CTE, JOINs, HAVING) para apoiar [área de negócio].
- Tratei bases com nulos e duplicatas, elevando a qualidade dos dados em [X]%.

### [CARGO] — [Empresa] | [mês/ano] a [mês/ano]
- Automatizei rotina de consolidação com Power Query, ganhando [X] horas/semana.
- Apoiei o time de [área] na definição de [KPI] e no acompanhamento de metas.

## PROJETOS / PORTFÓLIO
- [Projeto 1] — Dashboard de vendas (Power BI + SQL): [github.com/...]
- [Projeto 2] — Análise de qualidade de dados (Excel + Power Query): [github.com/...]

## FORMAÇÃO
[Título/Curso] — [Instituição] | [ano]

## IDIOMAS
Português (nativo) · Inglês (B1 — em evolução)
```

> **Palavras-chave da vaga a espalhar no currículo:** SQL, Power BI, DAX, Power Query, KPI, métricas de desempenho, ETL, dashboard, Scrum, transformação digital, análise de dados.

### Modelo 2 — README de projeto no GitHub

```markdown
# Project: [Nome do projeto — ex: Sales Dashboard]

## 🎯 Problem / Problema
[Área de negócio] precisava acompanhar [KPI] sem depender de relatórios
manuais, o que consumia [X] horas por semana.

## 📊 Data / Dados
- Source / Fonte: [Kaggle / IBGE / CSV interno]
- Period / Período: [jan/2023 – dez/2024]
- Rows / Linhas: [ex: 50.000]
- Columns / Colunas: [ex: 12]

## 🛠️ Tools / Ferramentas
SQL · Power BI (Power Query + DAX) · Excel · Git

## ▶️ How to run / Como rodar
1. Abra o [arquivo .pbix / script.sql] no Power BI Desktop / MySQL.
2. Ajuste o caminho da fonte de dados.
3. Atualize os dados (Refresh) e explore os filtros.

## 💡 Insights
1. [Insight 1 com número: ex: A região Norte cresceu 12%.]
2. [Insight 2: ex: 30% das vendas vêm de 5 produtos.]
3. [Insight 3: ex: Outliers de dezembro distorceram a média — tratados.]

## ✅ Quality checks / Qualidade
- Nulos tratados com [COALESCE / categoria "Não informado"]
- Duplicatas removidas com [ROW_NUMBER]
- Dicionário de dados no arquivo [DATA_DICTIONARY.md]
```

### Modelo 3 — Dicionário de dados

| Coluna | Tipo | Descrição | Regra de qualidade |
|---|---|---|---|
| `order_id` | INT (PK) | Identificador único do pedido | Não nulo; único (sem duplicatas) |
| `order_date` | DATE | Data do pedido | Não nulo; entre [data início] e [data fim] |
| `customer_id` | INT (FK) | Código do cliente | Não nulo; deve existir em `dim_customer` |
| `product_id` | INT (FK) | Código do produto | Não nulo; deve existir em `dim_product` |
| `region` | VARCHAR(50) | Região da venda | Não nulo; valor em lista padronizada (N/S/NE/CO/SE) |
| `quantity` | INT | Quantidade vendida | Não nulo; > 0 |
| `unit_price` | DECIMAL(10,2) | Preço unitário | Não nulo; > 0 |
| `revenue` | DECIMAL(12,2) | Receita (= quantity × unit_price) | Calculada; bater com o cálculo manual |
| `discount_pct` | DECIMAL(5,2) | Percentual de desconto | Entre 0 e 100; nulo = 0 |
| `status` | VARCHAR(20) | Status do pedido | Em: pending / shipped / cancelled |

### Modelo 4 — 5 respostas STAR completas (exemplo)

**1) Liderar um projeto**

> **S:** Na [empresa], os relatórios de vendas eram montados manualmente em Excel por três pessoas. **T:** Eu fui responsável por liderar a criação de um dashboard automatizado no Power BI. **A:** Mapeei as necessidades das áreas, organizei as tarefas em um quadro Kanban, escrevi as consultas SQL e capacitei dois colegas a atualizarem o painel. **R:** O painel foi entregue em 4 semanas e reduziu em 60% o tempo gasto em relatórios, além de ser adotado pela diretoria nas reuniões semanais.

**2) Prazo curto com várias entregas**

> **S:** Na semana do fechamento mensal, recebi três pedidos de análise com prazo de 2 dias. **T:** Entregar tudo no prazo sem prejudicar a qualidade. **A:** Classifiquei as tarefas por impacto no negócio, negociei o prazo de uma demanda menos urgente, automatizei a base com Power Query e trabalhei em blocos de foco. **R:** Entreguei os três relatórios no prazo; a principal análise revelou uma queda de 8% no ticket médio, que foi tratada pela área comercial.

**3) Decisão com dados incompletos**

> **S:** Estávamos sem histórico completo de uma nova linha de produto, com apenas 2 meses de dados. **T:** Precisava recomendar ações de estoque para a próxima sprint. **A:** Documentei as lacunas, usei a média da categoria parecida como proxy, sinalizei a margem de incerteza na apresentação e definii um gatilho de revisão semanal. **R:** A decisão evitou ruptura de estoque; quando os dados completos chegaram, minha estimativa estava dentro de 5% do real — e passei a sempre expor a confiança da análise.

**4) Erro cometido e aprendizado**

> **S:** Enviei um relatório em que usei `INNER JOIN` e acabei excluindo pedidos sem cliente vinculado. **T:** Corrigir a análise e garantir a confiança da área. **A:** Identifiquei o erro ao comparar totais com o financeiro, refiz a consulta com `LEFT JOIN`, apliquei uma checagem de totais no routine e documentei a regra no dicionário de dados. **R:** O relatório foi reemitido no mesmo dia, o total passou a bater em 100% e criei um checklist de validação que a equipe adotou — hoje erro de junção não sai mais sem conferência.

**5) Atendimento ao cliente/stakeholder**

> **S:** Um gestor do comercial desconfiava dos números do meu dashboard de churn. **T:** Reestabelecer a confiança e alinhar a métrica. **A:** Marquei uma reunião, escutei a dúvida dele, reconstruí o cálculo passo a passo na frente dele e ajustei a definição de churn conforme a regra do negócio. **R:** Alinhamos um único KPI oficial, o painel foi aprovado e passou a ser usado nas reuniões comerciais — e eu adotei a prática de validar definições com o stakeholder antes de publicar.

### Modelo 5 — 8 perguntas técnicas com RESPOSTA-MODELO

**1. Qual a diferença entre WHERE e HAVING?**
`WHERE` filtra **linhas** antes do agrupamento; `HAVING` filtra **grupos** depois do `GROUP BY`.
Ex.: `SELECT region, SUM(revenue) FROM sales GROUP BY region HAVING SUM(revenue) > 10000;`

**2. Quando usar LEFT JOIN em vez de INNER JOIN?**
Use `LEFT JOIN` quando precisa manter **todas** as linhas da tabela da esquerda mesmo sem correspondência (ex.: clientes sem pedidos).
`INNER JOIN` traz apenas quem casa nos dois lados.

**3. O que é uma CTE e por que usá-la?**
CTE é uma tabela temporária definida com `WITH`, usada para dividir consultas complexas em partes legíveis e reaproveitar o resultado.
Ex.: `WITH vendas_por_mes AS (SELECT ...) SELECT * FROM vendas_por_mes WHERE ...`

**4. DAX e M fazem a mesma coisa?**
Não. **M** (Power Query) transforma dados **no carregamento** (limpar, juntar, tipar); **DAX** faz cálculos **na visualização** (medidas como `CALCULATE`).
M = ETL; DAX = métrica.

**5. O que são cardinalidade e modelo estrela?**
Cardinalidade é o tipo de relacionamento entre tabelas (1-*, 1-1, *-*). Modelo estrela = tabela **fato** (números) no centro ligada a **dimensões** (produto, cliente, data), o que melhora performance e clareza.

**6. Como trata nulos e duplicatas em uma base?**
Nulos: identifico a causa, uso `COALESCE(col, valor)` ou crio categoria "Não informado".
Duplicatas: `ROW_NUMBER() OVER (PARTITION BY ... ORDER BY ...)` ou `GROUP BY ... HAVING COUNT(*) > 1`.

**7. Como você define um KPI?**
KPI precisa estar ligado a um **objetivo de negócio**, ser **mensurável**, ter **meta** e **fonte** clara.
Ex.: taxa de conversão = conversões ÷ visitas; meta 3%, fonte: tabela de pedidos.

**8. Qual a diferença entre ETL e ELT?**
**ETL:** extrai, **transforma** e depois **carrega** (transformação antes).
**ELT:** extrai e **carrega** cru, **transforma** dentro do destino (data warehouse) — mais comum hoje.

### Modelo 6 — Checklist final de candidatura

- [ ] Currículo de 1 página com palavras-chave da vaga (SQL, Power BI, DAX, KPI, Scrum)
- [ ] LinkedIn atualizado (título, resumo e competências técnicas)
- [ ] GitHub com 2+ projetos e README completo (problema, dados, ferramentas, insights)
- [ ] 2 dashboards no Power BI (.pbix) + 3 consultas SQL documentadas
- [ ] Dicionário de dados de um projeto pronto
- [ ] 5 respostas STAR escritas e ensaiadas em voz alta
- [ ] 8 perguntas técnicas (SQL + Power BI) respondidas sem consulta
- [ ] Simulado de teste online feito (raciocínio + inglês)
- [ ] "Tell me about yourself" em inglês pronto (ver arquivo 07)
- [ ] Candidatura enviada + disponibilidade de início definida (Manaus)

---

## ✅ CHECKLIST DE REVISÃO (final do material)

- [ ] Sei descrever as etapas prováveis do processo seletivo
- [ ] Escrevi 5 respostas STAR com resultado quantificado
- [ ] Sei explicar WHERE×HAVING, LEFT×INNER, CTE, DAX×M, ETL×ELT
- [ ] Sei definir KPI, qualidade de dados, nulos e duplicatas
- [ ] Tenho currículo de 1 página pronto
- [ ] Tenho README de projeto e dicionário de dados prontos
- [ ] Fiz pelo menos 1 simulado de teste online
- [ ] Revi o material de inglês (arquivo 07) junto com este

---

**Voltar:** [07_Ingles_Tecnico.md](07_Ingles_Tecnico.md) · **Plano de 30 dias:** `C:\concurso\planos\analista-dados-30-dias.md`
