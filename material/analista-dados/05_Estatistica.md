# 📊 ESTATÍSTICA — RESUMO FOCADO NA VAGA

> **Vaga:** Analista de Dados · Michelin · Manaus
> **Requisitos atendidos aqui:** análise e predição de dados · métricas de desempenho · qualidade de bases

---

## 📖 Conteúdo

### 1. Estatística descritiva — as medidas que mais caem

| Medida | Fórmula | Quando usar | Pegadinha |
|---|---|---|---|
| **Média** | x̄ = Σxᵢ / n | distribuição **sem** valores extremos; dado simétrico | um valor extremo **distorce** a média |
| **Mediana** | valor central (ou média dos 2 centrais) quando os dados são ordenados | dados com **outliers** (salário, preço de imóvel) | não usa a magnitude dos vizinhos |
| **Moda** | valor mais frequente | dado **categórico** ou para ver concentração | pode não existir ou ser múltipla |
| **Desvio padrão** | σ = √[ Σ(xᵢ − x̄)² / n ] (população); s com **n−1** (amostra) | medir **dispersão/volatilidade** dos dados | quanto maior, mais "espalhado" é o dado |
| **Amplitude** | max − min | ver a extensão total da variação | sensível a outliers |
| **Variância** | σ² (quadrado do desvio padrão) | mesma função do desvio, em unidades ao quadrado | unidade é "ao quadrado" (menos intuitiva) |

**Exemplo numérico:** dados `2, 4, 4, 4, 5, 5, 7, 9` → média = 5 · mediana = 4,5 · moda = 4 · s ≈ 2,14.
**Leitura de negócio:** "ticket médio R$ 120 com desvio padrão R$ 15" → a maioria dos pedidos está concentrada perto de R$ 120.

### 2. Distribuição
- **Normal (curva de sino):** simétrica, média = mediana = moda. Muitos fenômenos naturais se aproximam dela; permite prever % de dados dentro de ±1, ±2, ±3 desvios (68%–95%–99,7%).
- **Assimétrica à direita (positiva):** cauda longa à direita — ex.: salários. Média > mediana.
- **Assimétrica à esquerda (negativa):** cauda longa à esquerda. Média < mediana.
- **Por que importa:** se a distribuição é assimétrica, **mediana e desvio são mais confiáveis que a média**; isso evita conclusões erradas em relatórios.

### 3. Amostragem
- **População** = tudo. **Amostra** = parte representativa.
- **Amostragem aleatória simples** = todos têm mesma chance (mais usada e mais justa).
- **Amostragem estratificada** = sorteio dentro de subgrupos (por ex.: por região/loja) — garante representatividade.
- **Amostragem por conveniência** = o que dá na mão — **evitar**, enviesa o resultado.
- **Erro amostral:** quanto maior a amostra, menor o erro; amostra grande não corrige **viés** (erro sistemático de coleta).
- **Qualidade de bases ligada aqui:** se a base tem linhas duplicadas, nulos ou filtro errado, a amostra fica enviesada e a análise inteira cai.

### 4. Correlação × causalidade
- **Correlação:** duas variáveis andam juntas. Medida pelo **coeficiente r** de Pearson, de **−1 a +1**:
  - `r ≈ +1` forte positiva · `r ≈ 0` sem relação · `r ≈ −1` forte negativa.
- **Causalidade:** uma **causa** a outra.
- **Regra de ouro:** *correlação não implica causalidade*. Exemplo clássico: consumo de sorvete e afogamentos sobem juntos — a causa real é o **calor** (variável de confusão).
- Na prática: use correlação para **gerar hipóteses**, nunca para afirmar "X causa Y" sem estudo/controle.

### 5. Regressão linear simples (a vaga pede predição)
- Modelo: **ŷ = a + b·x**
  - **ŷ** = valor previsto (dependente)
  - **a** = intercepto (valor de ŷ quando x = 0)
  - **b** = coeficiente angular: quanto ŷ **muda a cada 1 unidade** de x
- **Interpretação de negócio:** se `b = 4,5` em "receita = a + 4,5 × visitas", cada visita extra traz em média R$ 4,50.
- **R² (0 a 1):** % da variação de ŷ explicado pelo modelo. R² = 0,72 → o modelo explica 72% da variação.
- **Cuidados:** extrapolar fora da faixa dos dados é perigoso; resíduos devem ser verificados; **não é garantia de futuro**.
- **Predição no dia a dia do analista:** tendência de vendas, estimativa de demanda, previsão de churn — sempre com margem de erro comunicada.

### 6. Métrica × dimensão
| Conceito | Definição | Exemplo |
|---|---|---|
| **Métrica (medida)** | número que se calcula — é o *quanto* | receita, ticket médio, tempo de ciclo |
| **Dimensão** | atributo por qual você **corta/filtra** a métrica — é o *por quê/de quem* | data, região, produto, canal, turno |
- Exemplo: **receita** (métrica) por **mês** e por **loja** (dimensões) → `SUM(receita) GROUP BY mes, loja`.
- Na modelagem (Power BI): métricas vão em **medidas**, dimensões em **tabelas de dimensão**.

### 7. KPI — como definir direito
**KPI ≠ qualquer número.** KPI é a métrica **crítica** para acompanhar uma meta de negócio.

**Critérios SMART:**
| Letra | Critério | Pergunta | Exemplo fraco → forte |
|---|---|---|---|
| **S** | Específico | Qual exatamente o resultado? | "melhorar vendas" → "aumentar vendas do canal X" |
| **M** | Mensurável | Como mede? Com qual número? | "vender mais" → "+10% de receita" |
| **A** | Alcançável | É realista com os recursos atuais? | meta de +500% em 3 meses |
| **R** | Relevante | Liga à estratégia da área? | KPI de RH numa meta de logística |
| **T** | Temporal | Prazo? | "até 31/12/2026" |

**Boas práticas:**
- Poucos KPIs (5–8 por painel); um KPI por objetivo.
- Definir **fórmula, fonte, granularidade e responsável** antes de montar o dashboard.
- Evitar **métricas de vaidade** (likes, pageviews) se não ligam a resultado.
- Combinar **métrica de resultado** (lagging: receita) com **métrica de processo** (leading: nº de follow-ups).

### 8. Quartis, percentis e detecção de outliers
- **Quartis (Q1, Q2, Q3):** dividem os dados ordenados em 4 partes iguais. **Q2 = mediana.**
- **Percentil:** percentual de dados **até** aquele valor (ex.: percentil 90 = 90% dos valores abaixo).
- **Intervalo interquartílico (IQR):** `IQR = Q3 − Q1`.
- **Regra do IQR para outliers (usada em qualidade de bases):**
  - limite inferior = `Q1 − 1,5 × IQR`
  - limite superior = `Q3 + 1,5 × IQR`
  - valores fora desse intervalo são **suspeitos** (não necessariamente erros — podem ser casos legítimos).
- **Uso prático:** antes de publicar um KPI, rode o IQR para detectar valores absurdos (ex.: pedido de R$ 999.999) que inflariam a média.

### 9. Qualidade de bases × estatística
- Nulos e duplicatas **inflam ou corroem** médias e contagens.
- Padronizar unidades e datas evita "métricas" que não batem entre relatórios.
- Documentar a **definição de cada métrica** evita a clássica briga: "a receita do meu relatório é diferente da sua".

---

## 🔗 Links para estudar

- [Khan Academy — Estatística e probabilidade](https://www.khanacademy.org/math/statistics-probability)
- [StatQuest (YouTube)](https://www.youtube.com/@StatQuest)
- [Investopedia](https://www.investopedia.com/)

---

## 📄 Modelos para copiar

### Modelo 1 — Cálculo de KPI passo a passo
```text
KPI: Ticket médio mensal da loja de Manaus (março/2026)

1. OBJETIVO     : monitorar o valor médio gasto por pedido (meta: ≥ R$ 120)
2. FÓRMULA      : Ticket médio = Σ valor dos pedidos / nº de pedidos distintos
3. FONTE        : tabela pedidos (colunas: id_pedido, valor, data, id_loja)
4. GRANULARIDADE: mês × loja
5. FILTROS      : loja = Manaus; status ≠ cancelado; data entre 01/03 e 31/03
6. QUALIDADE    : remover duplicatas de id_pedido; excluir valores nulos/negativos
7. CÁLCULO      : receita = 248.500,00 | pedidos = 2.104
                  ticket médio = 248500 / 2104 = R$ 118,11
8. LEITURA      : 1,6% abaixo da meta (R$ 120) — investigar queda dos pedidos > R$ 500
9. RESPONSÁVEL  : Analista de Dados | atualização: toda 1ª segunda-feira do mês
10. VISUALIZAÇÃO: card de KPI + tendência de 12 meses no painel
```

### Modelo 2 — Tabela "problema → métrica sugerida"
| Problema de negócio | Métrica sugerida (KPI) | Fórmula | Dimensões de corte |
|---|---|---|---|
| Vendas caindo | Receita e ticket médio | Σ valor / nº pedidos | mês, canal, produto |
| Processo lento | Lead time / tempo de ciclo | data fim − data início | etapa, equipe |
| Clientes indo embora | Taxa de churn | clientes perdidos / total no início | período, segmento |
| Base suja | % de nulos e duplicatas | (nulos / total) × 100 | tabela, coluna |
| Meta de produção | Atingimento da meta | realizado / meta × 100 | linha, turno, dia |
| Qualidade do atendimento | SLA cumprido | atendidas no prazo / total × 100 | fila, prioridade |
| Previsão de demanda | Erro de previsão (MAE) | Σ\|real − previsto\| / n | produto, semana |
| Engajamento do painel | Usuários ativos semanais | usuários únicos / semana | área, perfil |

### Modelo 3 — Interpretação de regressão (como escrever no relatório)
```text
Modelo: Receita_prevista = 1.250 + 4,5 × Visitas
- Intercepto (a = 1.250): base mínima mesmo sem visitas registradas
- Coeficiente (b = 4,5): cada visita adicional está associada a +R$ 4,50 de receita
- R² = 0,72: o modelo explica 72% da variação da receita
- Cuidado: "associado", não "causa" — faltou controlar preço e sazonalidade
```

---

## ✅ Checklist de revisão

- [ ] Sei calcular média, mediana, moda e desvio padrão e explicar a fórmula
- [ ] Sei dizer quando usar mediana em vez de média (outliers)
- [ ] Sei descrever distribuição normal e assimetria (cauda à direita/esquerda)
- [ ] Sei diferenciar tipos de amostragem e o que é viés vs erro amostral
- [ ] Sei explicar correlação × causalidade com um exemplo
- [ ] Sei interpretar regressão linear (a, b, R²) em linguagem de negócio
- [ ] Sei diferenciar métrica de dimensão e aplicar em GROUP BY
- [ ] Sei montar um KPI SMART com fórmula, fonte, granularidade e prazo
