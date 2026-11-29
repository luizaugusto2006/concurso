# Power BI e Power Pivot — Analista de Dados (Michelin)

> **Vaga:** Analista de Dados · Michelin · Manaus (AM)
> **Por que cai na vaga:** "Power BI / Power Pivot / Power Query / SQL" é requisito explícito. A vaga também fala em métricas, análise e predição de dados.

---

## 📖 Conteúdo

### 1) O que é o Power BI

- **Power BI Desktop** — aplicação local para construir relatórios e modelos (o que você mais usa).
- **Power BI Service** — nuvem para publicar, compartilhar e agendar atualização.
- **Power BI Gateway** — ponte para atualizar dados de fontes locais no Service.

**Fluxo típico:** `Obter dados → Transformar (Power Query) → Modelar (relações + DAX) → Visualizar → Publicar`.

### 2) Power Query (ETL no Power BI)

Power Query usa linguagem **M**. Você raramente escreve M na mão — usa a interface e ela grava os passos.

| Etapa | O que faz | Exemplo |
|---|---|---|
| Obter dados | Conecta Excel, CSV, SQL, Web, SharePoint | "Vendas.xlsx" + "Clientes.csv" |
| Promover cabeçalho | 1ª linha vira nome das colunas | `Use First Row as Headers` |
| Tipar colunas | Data, Número, Texto | `Data` como Date |
| Remover nulos | Remove/filtra linhas vazias | `Filter out null` em ID |
| Dividir/mesclar | Separa colunas ou junta | "Nome Sobrenome" → 2 colunas |
| Coluna condicional | IF em tabela | Receita ≥ 1000 → "Alto" |
| Mesclar consultas | JOIN entre tabelas (Left/Inner) | Vendas ↔ Clientes por `cliente_id` |
| Anexar consultas | UNION (empilha tabelas) | Vendas 2024 + Vendas 2025 |
| Fechar e aplicar | Envia para o modelo | `Close & Apply` |

**Boas práticas:** tipar tudo cedo, remover colunas desnecessárias (melhora performance), nomear passos de forma legível.

### 3) Modelagem (modelo estrela)

- **Tabela fato:** eventos/métricas (vendas, chamadas, pedidos). Colunas: chaves + valores numéricos + datas.
- **Tabela dimensão:** quem/onde/quando/o quê (Cliente, Produto, Data, Região). Colunas descritivas.
- **Esquema estrela:** 1 fato central, várias dimensões conectadas por relações 1:many (lado "1" na dimensão).

| Conceito | Regra prática |
|---|---|
| Cardinalidade | 1:* (mais comum); evite muitos-para-muitos |
| Direção do filtro | Única (da dimensão para o fato) — padrão seguro |
| Tabela de Data | Crie uma DateTable e marque como "Date table" |
| Chave | Use chave única na dimensão; evite campos texto para relacionar |

### 4) DAX — medidas e colunas

- **Coluna calculada:** calculada linha a linha ao atualizar, armazenada no modelo (usa espaço). Use para rótulos.
- **Medida:** calculada no momento da consulta, reage a filtros/slicers (leve). Use para KPIs.
- **Contexto de linha:** "a linha atual" (colunas calculadas/iteradores).
- **Contexto de filtro:** filtros do relatório, slicer, eixo visual.

| Função | O que faz | Exemplo |
|---|---|---|
| `SUM` / `AVERAGE` / `COUNTROWS` | Agregação | `SUM(Vendas[Valor])` |
| `DIVIDE` | Divisão segura (trata /0) | `DIVIDE([Lucro],[Receita])` |
| `CALCULATE` | Muda contexto de filtro | `CALCULATE([Receita], Ano[ano]=2026)` |
| `ALL` / `ALLEXCEPT` | Remove filtros | `CALCULATE([Receita], ALL(Produto))` |
| `FILTER` | Filtra tabela por condição | `CALCULATE([Receita], FILTER(Vendas, Vendas[Valor]>1000))` |
| `TOTALYTD` | Acumulado no ano | `TOTALYTD([Receita], Calendario[Data])` |
| `SAMEPERIODLASTYEAR` | Compara com ano anterior | `CALCULATE([Receita], SAMEPERIODLASTYEAR(Calendario[Data]))` |
| `IF` / `SWITCH` | Condicional | `SWITCH(TRUE(), [Margem]>0.2,"Alta","Baixa")` |

### 5) Boas práticas de visualização

- **Topo**: 3–5 KPIs (cartões) com comparativo (vs meta, vs ano anterior).
- **Meio**: tendência (linha) e composição (barras/colunas).
- **Base**: detalhe (tabela) com filtros.
- Menos é mais: 1 visual = 1 pergunta. Evite 3D e excesso de cores.
- Use rótulos claros, formate moeda/percentual, ordene categorias.
- Cores: destaque só no que importa (vermelho/verde com cuidado).

### 6) Publicação e atualização

- Publique com `Publish` → selecione workspace.
- No Service: configure **Scheduled refresh** (gateway para fonte local).
- Gerencie acesso (Viewer/Contributor) e crie app para consumo.

---

## 🔗 Links para estudar

- [Power BI Desktop](https://powerbi.microsoft.com/desktop/) — download oficial gratuito.
- [Microsoft Learn Power BI](https://learn.microsoft.com/en-us/power-bi/) — documentação oficial (fundamentos, modelagem, DAX).
- [Power Query docs](https://learn.microsoft.com/en-us/power-query/) — referência do Power Query/M.
- [DAX reference](https://learn.microsoft.com/en-us/dax/) — referência completa de funções DAX.
- [Microsoft Learn Training](https://learn.microsoft.com/en-us/training/) — trilhas guiadas (pesquise "Power BI Data Analyst").
- [SQLBI](https://sqlbi.com/) — artigos e vídeos avançados de DAX e modelagem (referência mundial).

---

## 📄 Modelos para copiar

### Modelo de layout de dashboard (3 faixas)

1. **Faixa 1 — KPIs (topo):** 4 cartões — Receita (R$), Crescimento % vs LY, Nº Pedidos, Ticket Médio. Cada cartão com indicador de seta ↑↓.
2. **Faixa 2 — Tendência e composição:** gráfico de linha (Receita por mês, 12 meses) à esquerda; gráfico de colunas (Receita por Categoria) à direita.
3. **Faixa 3 — Detalhe:** tabela com Produto, Região, Receita, Margem %, com slicers de Ano e Região no topo/lateral.

### Fórmulas DAX-modelo

```dax
-- 1) Receita total
Receita = SUM(FatoVendas[Valor])

-- 2) Lucro
Lucro = SUM(FatoVendas[Valor]) - SUM(FatoVendas[Custo])

-- 3) Margem % (divisão segura)
Margem % = DIVIDE([Lucro], [Receita])

-- 4) Receita Ano Anterior
Receita LY = CALCULATE([Receita], SAMEPERIODLASTYEAR(Calendario[Data]))

-- 5) Crescimento % vs Ano Anterior
Crescimento % = DIVIDE([Receita] - [Receita LY], [Receita LY])

-- 6) Receita acumulada no ano (YTD)
Receita YTD = TOTALYTD([Receita], Calendario[Data])
```

### Modelo de tabela de KPIs (para a vaga: "métricas de desempenho")

| KPI | Definição | Fórmula | Frequência |
|---|---|---|---|
| Receita | Total vendido | `SUM(Valor)` | Diário/Mensal |
| Ticket médio | Receita / pedidos | `DIVIDE([Receita],[N Pedidos])` | Mensal |
| % no prazo | Pedidos no prazo / total | `DIVIDE([No Prazo],[Total])` | Semanal |
| Crescimento | (Atual − Anterior) / Anterior | `DIVIDE([Rec]-[Rec LY],[Rec LY])` | Mensal |

---

## ✅ Checklist de revisão

- [ ] Sei explicar Power BI Desktop vs Service e o fluxo obter→transformar→modelar→visualizar
- [ ] Sei fazer 5 transformações no Power Query (tipo, nulo, mesclar, coluna condicional)
- [ ] Entendo modelo estrela (fato × dimensão) e cardinalidade 1:*
- [ ] Sei a diferença entre coluna calculada e medida
- [ ] Sei escrever `CALCULATE`, `DIVIDE`, `SAMEPERIODLASTYEAR`
- [ ] Sei montar um dashboard com KPI + tendência + detalhe
- [ ] Sei publicar e explicar atualização agendada
- [ ] Consigo explicar para um stakeholder "o que esse KPI diz"
