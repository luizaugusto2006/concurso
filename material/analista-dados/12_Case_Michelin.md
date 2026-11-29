# Case Prático — Estilo Michelin (Transformação Digital)

> **Objetivo:** simular a entrevista técnica/case da vaga de Analista de Dados.
> **Formato:** leia o cenário, responda as perguntas, depois compare com o roteiro-modelo.
> **Tempo:** 60–90 minutos.

---

## Cenário

A Michelin Manaus quer melhorar a visibilidade da operação de distribuição de pneus para atacadistas. Hoje, os relatórios são feitos manualmente em Excel, chegam com 3 dias de atraso e cada área usa uma planilha diferente.

**Problemas relatados:**
- Pedidos atrasados não são detectados a tempo.
- A diretoria não sabe quais regiões/clientes têm maior margem.
- Há retrabalho: 2 analistas gastam 8h/semana consolidando planilhas.
- As bases têm duplicatas, códigos de cliente diferentes entre sistemas e datas em formatos distintos.

**Dados disponíveis (fictícios):**

| Tabela | Colunas principais | Linhas |
|---|---|---|
| `pedidos` | pedido_id, data_pedido, data_entrega_prev, data_entrega_real, cliente_id, status | 50.000 |
| `itens_pedido` | pedido_id, produto_id, qtd, preco_unit, custo_unit | 180.000 |
| `clientes` | cliente_id, nome, regiao, canal (atacado/varejo) | 1.200 |
| `produtos` | produto_id, categoria, modelo | 350 |

**Sua missão:** propor uma solução de dados (da análise ao dashboard) e responder às perguntas abaixo.

---

## Perguntas do case

### A. Entendimento de negócio (10 min)
1. Qual é o problema principal e qual o impacto para o negócio?
2. Quais 3 perguntas de negócio o dashboard deve responder primeiro?

### B. Dados e qualidade (15 min)
3. Quais problemas de qualidade você espera encontrar e como trataria cada um?
4. Como você garantiria que "cliente_id" de sistemas diferentes represente o mesmo cliente?

### C. Modelagem e métricas (15 min)
5. Quais tabelas são fato e quais são dimensão? Como ficaria o modelo estrela?
6. Defina 5 KPIs com fórmula e frequência.

### D. Solução técnica (15 min)
7. Qual ferramenta você usaria para cada etapa (ingestão, limpeza, modelagem, visualização)? Justifique.
8. Escreva uma consulta SQL para calcular OTIF (On Time In Full) por região no mês. Assuma que "no prazo" = `data_entrega_real <= data_entrega_prev` e status não cancelado.

### E. Gestão e comunicação (10 min)
9. Como você priorizaria as entregas em 4 semanas usando Scrum/Kanban?
10. Como você apresentaria o resultado para um stakeholder não técnico?

---

## Roteiro-modelo de resposta

### A. Negócio
1. **Problema principal:** falta de visibilidade confiável e tempestiva da operação logística/comercial, gerando atrasos não detectados, decisões sem margem e retrabalho manual. **Impacto:** custo operacional (16h/semana), risco de nível de serviço e perda de margem.
2. **Perguntas:** (a) Qual o OTIF por região/canal e onde estão os atrasos? (b) Quais regiões/clientes/produtos geram maior receita e margem? (c) Como os indicadores evoluem por semana/mês (tendência)?

### B. Qualidade
3. **Tratamento:**
   - **Duplicatas:** identificar por chave natural (pedido_id + produto_id); remover mantendo registro mais completo; logar quantidade removida.
   - **Datas inconsistentes:** padronizar para ISO (YYYY-MM-DD) no Power Query; tratar datas inválidas como nulo e reportar.
   - **Códigos de cliente diferentes:** criar tabela de de-para (mapeamento) e chave surrogate.
   - **Nulos:** definir regra por campo (ex.: entrega real nula = pedido em aberto, não "zero").
4. **Matching de cliente:** tabela de referência/de-para, regra de matching (CNPJ/nome normalizado), validação com área de negócio e documentação no dicionário de dados.

### C. Modelagem e KPIs
5. **Modelo estrela:**
   - **Fato:** `Fato_Pedidos` (ou `Fato_Itens`) com chaves, qtd, receita, custo, datas, flag no prazo.
   - **Dimensões:** `Dim_Cliente`, `Dim_Produto`, `Dim_Data`, `Dim_Status`.
   - Relações 1:* da dimensão para o fato, filtro single direction.

6. **KPIs:**

| KPI | Fórmula | Frequência | Meta exemplo |
|---|---|---|---|
| OTIF | Pedidos no prazo e completos / pedidos totais | Semanal | ≥ 95% |
| Receita | Σ qtd * preco_unit | Diário/Mensal | Orçamento |
| Margem % | (Receita - Custo) / Receita | Mensal | ≥ 20% |
| Ticket médio | Receita / Nº pedidos | Mensal | Acompanhamento |
| Tempo médio de entrega | Média(data_entrega_real - data_pedido) | Semanal | Redução |

### D. Solução técnica
7. **Ferramentas:**
   - **Ingestão:** Power Query/Power BI (arquivos/BD) ou pipeline simples; para escala, SQL/ETL.
   - **Limpeza:** Power Query (M) — tipagem, de-para, duplicatas.
   - **Modelagem:** Power BI (modelo estrela + DAX) ou SQL views.
   - **Visualização:** Power BI Desktop/Service (requisito da vaga).
   - **Justificativa:** atende stack da vaga, tempo de entrega rápido e atualização agendada.

8. **SQL OTIF por região:**

```sql
SELECT
  c.regiao,
  strftime('%Y-%m', p.data_pedido) AS mes,
  COUNT(*) AS total_pedidos,
  SUM(CASE
        WHEN p.status <> 'Cancelado'
         AND p.data_entrega_real IS NOT NULL
         AND p.data_entrega_real <= p.data_entrega_prev
        THEN 1 ELSE 0
      END) AS pedidos_no_prazo,
  ROUND(
    100.0 * SUM(CASE
        WHEN p.status <> 'Cancelado'
         AND p.data_entrega_real IS NOT NULL
         AND p.data_entrega_real <= p.data_entrega_prev
        THEN 1 ELSE 0
      END) / NULLIF(COUNT(*), 0)
  , 2) AS otif_pct
FROM pedidos p
JOIN clientes c ON c.cliente_id = p.cliente_id
WHERE p.status <> 'Cancelado'
GROUP BY c.regiao, mes
ORDER BY mes, otif_pct DESC;
```

### E. Gestão e comunicação
9. **4 semanas (Kanban/Scrum):**
   - **S1:** levantamento, acesso a dados, dicionário, regras de qualidade.
   - **S2:** ETL/limpeza, modelo estrela, validação com negócio.
   - **S3:** dashboard v1 (KPIs + OTIF + margem), testes com usuários.
   - **S4:** ajustes, publicação no Service, atualização agendada, handover/documentação.
   - Use Kanban com WIP limit; daily de 15 min; review semanal com stakeholders.

10. **Comunicação não técnica:** comece pelo impacto ("reduzimos 3 dias de atraso para visão diária"), mostre 3 KPIs no topo, use cores simples (vermelho/amarelo/verde), evite jargão técnico, termine com "próxima ação recomendada".

---

## Como se avaliar

| Critério | O que observar |
|---|---|
| Clareza de negócio | Conectou dados a impacto (custo, atraso, margem)? |
| Qualidade de dados | Citou duplicata, tipo, nulo, de-para? |
| Modelagem | Fato/dimensão e KPIs corretos? |
| Técnica | SQL correto, ferramenta justificada pela vaga? |
| Comunicação | Resposta objetiva, estruturada, sem jargão excessivo? |

## 🔗 Links

- [Power BI Desktop](https://powerbi.microsoft.com/desktop/)
- [SQLZoo](https://sqlzoo.net/)
- [Kaggle Datasets](https://www.kaggle.com/datasets)
- [Scrum Guide](https://scrumguides.org/)
