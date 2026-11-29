# Projeto Guiado de Portfólio — Analista de Dados

> **Objetivo:** sair com 1 projeto completo para mostrar na entrevista e no GitHub.
> **Prazo sugerido:** 3–5 dias (ou 1 semana no plano de 30 dias).
> **Ferramentas:** Excel/Power Query, SQL (SQLite/SQLiteOnline), Power BI Desktop.

---

## O que você vai entregar

1. **Pergunta de negócio** clara (1 frase).
2. **Base tratada** (CSV limpo + dicionário de dados).
3. **Análise SQL** (5 consultas que respondem perguntas).
4. **Dashboard Power BI** (1 página com KPIs, tendência e detalhe).
5. **Repositório GitHub** com README.

---

## Passo 1 — Escolha o dataset (30 min)

Use um dataset público e simples (1–3 arquivos CSV):

| Fonte | Sugestão | Link |
|---|---|---|
| Kaggle | Vendas/retail, logística, RH, e-commerce | [kaggle.com/datasets](https://www.kaggle.com/datasets) |
| dados.gov.br | Dados públicos brasileiros | [dados.gov.br](https://dados.gov.br/) |
| IBGE | Indicadores e tabelas | [ibge.gov.br](https://www.ibge.gov.br/) |
| Google Dataset Search | Busca geral | [datasetsearch.research.google.com](https://datasetsearch.research.google.com/) |

**Critério de escolha:** ter colunas de data, categoria/região, valor/quantidade e pelo menos 1.000 linhas. Exemplo bom: "Brazilian E-Commerce" (Kaggle) ou qualquer base de vendas.

## Passo 2 — Defina a pergunta de negócio (20 min)

Escolha 1 pergunta principal e 3 secundárias. Modelo:

- **Principal:** "Quais categorias/regiões geram mais receita e onde estamos perdendo desempenho?"
- **Secundárias:** "Como a receita evolui mês a mês?" "Qual é o ticket médio por categoria?" "Quais clientes/produtos estão no top 10?"

Escreva isso no README antes de mexer nos dados.

## Passo 3 — Limpeza e dicionário (1–2 h)

No Excel/Power Query ou Python/pandas:

- [ ] Remover duplicatas
- [ ] Tratar nulos (preencher, remover ou sinalizar — documente a decisão)
- [ ] Corrigir tipos (data como data, valor como número)
- [ ] Padronizar texto (maiúsculas/minúsculas, espaços)
- [ ] Criar colunas úteis (Ano, Mês, Receita = qtd * preço)

**Modelo de dicionário de dados:**

| Coluna | Tipo | Descrição | Exemplo | Regra de qualidade |
|---|---|---|---|---|
| order_id | Texto | Identificador do pedido | ORD001 | Único, não nulo |
| order_date | Data | Data do pedido | 2026-03-10 | Formato ISO, não nulo |
| category | Texto | Categoria do produto | Eletrônicos | Lista válida |
| revenue | Decimal | Receita do pedido | 1299.90 | >= 0 |

## Passo 4 — Análise SQL (1–2 h)

Carregue o CSV em [SQLite Online](https://sqliteonline.com/) ou DB Browser for SQLite. Crie 5 consultas:

```sql
-- 1) Receita total por mês
SELECT strftime('%Y-%m', order_date) AS mes,
       SUM(revenue) AS receita
FROM vendas
GROUP BY mes
ORDER BY mes;

-- 2) Top 10 categorias por receita
SELECT category, SUM(revenue) AS receita
FROM vendas
GROUP BY category
ORDER BY receita DESC
LIMIT 10;

-- 3) Ticket médio por região
SELECT region, ROUND(AVG(revenue), 2) AS ticket_medio
FROM vendas
GROUP BY region;

-- 4) Clientes sem compra no último período (exemplo)
SELECT c.cliente_id, c.nome
FROM clientes c
LEFT JOIN vendas v ON c.cliente_id = v.cliente_id
  AND v.order_date >= '2026-01-01'
WHERE v.order_id IS NULL;

-- 5) Classificação de receita
SELECT order_id, revenue,
       CASE WHEN revenue >= 1000 THEN 'Alto'
            WHEN revenue >= 300  THEN 'Médio'
            ELSE 'Baixo' END AS faixa
FROM vendas;
```

Adapte nomes de colunas ao seu dataset. Salve as consultas em `sql/analysis.sql`.

## Passo 5 — Dashboard Power BI (2–3 h)

Monte 1 página:

- **Faixa 1 (KPIs):** Receita, Nº Pedidos, Ticket Médio, Variação % (se houver período).
- **Faixa 2:** Linha (receita por mês) + Barras (top categorias).
- **Faixa 3:** Tabela detalhada + slicers (Ano, Região/Categoria).
- **Medidas DAX mínimas:**

```dax
Receita = SUM(Vendas[revenue])
Pedidos = DISTINCTCOUNT(Vendas[order_id])
Ticket Médio = DIVIDE([Receita], [Pedidos])
```

Exporte print do dashboard para o README (`images/dashboard.png`).

## Passo 6 — Publique no GitHub (30–60 min)

Estrutura da pasta:

```text
projeto-analise-vendas/
├── README.md
├── data/
│   ├── raw/              # CSV original (ou link no README se for grande)
│   └── processed/        # CSV limpo
├── sql/
│   └── analysis.sql
├── dashboard/
│   └── dashboard.pbix
├── images/
│   └── dashboard.png
└── docs/
    └── dicionario-dados.md
```

## 📄 Modelo de README (copie e preencha)

```markdown
# Análise de Vendas — [Nome do Dataset]

## Pergunta de negócio
[Qual problema você investigou?]

## Dados
- Fonte: [link]
- Período: [ex.: 2023–2024]
- Volume: [N linhas, N colunas]

## Ferramentas
- Excel/Power Query (limpeza)
- SQL/SQLite (análise)
- Power BI (dashboard)

## Principais insights
1. [Insight com número — ex.: categoria X representa 42% da receita]
2. [Insight]
3. [Insight]

## Dashboard
![Dashboard](images/dashboard.png)

## Como reproduzir
1. Baixe os dados em `data/raw`
2. Execute `sql/analysis.sql` no SQLite
3. Abra `dashboard/dashboard.pbix` no Power BI Desktop
```

## ✅ Checklist final

- [ ] Dataset público escolhido e citado
- [ ] Pergunta de negócio escrita
- [ ] Base limpa + dicionário de dados
- [ ] 5 consultas SQL salvas
- [ ] Dashboard com KPIs, tendência e detalhe
- [ ] Repositório GitHub com README e print
- [ ] Consigo explicar o projeto em 2 minutos (problema → dados → análise → insight)

## 🔗 Links úteis

- [Kaggle Datasets](https://www.kaggle.com/datasets)
- [SQLite Online](https://sqliteonline.com/)
- [Power BI Desktop](https://powerbi.microsoft.com/desktop/)
- [GitHub](https://github.com/) — crie o repositório e publique
- [Guia de README](https://www.makeareadme.com/) — boas práticas de README
