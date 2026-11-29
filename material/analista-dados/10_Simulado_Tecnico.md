# Simulado Técnico — Analista de Dados

> **Objetivo:** treinar o estilo de testes online (raciocínio, SQL, Excel/Power BI, inglês).
> **Tempo sugerido:** 45 minutos · **Questões:** 24 · **Regra:** marque A, B, C ou D; confira o gabarito no final.

---

## Instruções

- Simule sem consultar material. Anote o tempo.
- Nota alvo: ≥ 18/24 (75%).
- Depois, revise cada erro no material correspondente.

---

## Bloco 1 — SQL (6 questões)

**1.** Qual consulta retorna o total de vendas por região, apenas regiões com total acima de 10.000?

A) `SELECT regiao, SUM(valor) FROM vendas WHERE SUM(valor) > 10000 GROUP BY regiao;`  
B) `SELECT regiao, SUM(valor) FROM vendas GROUP BY regiao HAVING SUM(valor) > 10000;`  
C) `SELECT regiao, SUM(valor) FROM vendas GROUP BY regiao WHERE total > 10000;`  
D) `SELECT regiao, COUNT(valor) FROM vendas HAVING valor > 10000;`

**2.** Você quer listar todos os clientes, inclusive os que nunca fizeram pedido. A tabela `pedidos` tem `cliente_id`. Qual JOIN usar?

A) `INNER JOIN`  
B) `RIGHT JOIN` apenas  
C) `LEFT JOIN` de `clientes` para `pedidos`  
D) `CROSS JOIN`

**3.** Qual é o resultado de `COUNT(coluna)` quando existem valores NULL nessa coluna?

A) Conta todas as linhas, incluindo NULL  
B) Conta apenas valores não nulos  
C) Retorna erro  
D) Conta NULL como zero

**4.** Em SQL, qual cláusula filtra linhas **antes** da agregação?

A) `HAVING`  
B) `ORDER BY`  
C) `WHERE`  
D) `GROUP BY`

**5.** O que uma CTE (`WITH ... AS (...)`) faz?

A) Cria uma tabela permanente no banco  
B) Cria um resultado temporário nomeado, legível dentro da consulta  
C) Substitui obrigatoriamente todo `JOIN`  
D) Apaga dados duplicados da tabela

**6.** Qual consulta classifica vendas como "Alto" (>=1000) ou "Baixo"?

A) `SELECT valor, IF valor >= 1000 THEN 'Alto' ELSE 'Baixo' END FROM vendas;`  
B) `SELECT valor, CASE WHEN valor >= 1000 THEN 'Alto' ELSE 'Baixo' END AS faixa FROM vendas;`  
C) `SELECT valor, SWITCH(valor>=1000,'Alto','Baixo') FROM vendas;`  
D) `SELECT valor, CLASS(valor,1000) FROM vendas;`

## Bloco 2 — Power BI / DAX (5 questões)

**7.** No Power BI, a principal diferença entre **coluna calculada** e **medida** é:

A) Medida é armazenada linha a linha; coluna é calculada na consulta  
B) Coluna calculada é avaliada por linha e armazenada; medida é calculada no contexto do visual/filtro  
C) Não há diferença, são sinônimos  
D) Medida só funciona no Power Query

**8.** Qual função DAX evita erro de divisão por zero?

A) `SUM()`  
B) `CALCULATE()`  
C) `DIVIDE()`  
D) `AVERAGE()`

**9.** Você quer calcular a receita do ano anterior. Qual padrão é mais adequado?

A) `CALCULATE([Receita], SAMEPERIODLASTYEAR(Calendario[Data]))`  
B) `SUM(Vendas[Valor]) - 1`  
C) `FILTER(Vendas, Vendas[Ano] = "anterior")`  
D) `TOTALYTD([Receita], Calendario[Data])`

**10.** Em modelagem estrela, a tabela que contém eventos/valores numéricos (vendas, pedidos) é:

A) Tabela dimensão  
B) Tabela fato  
C) Tabela calendário apenas  
D) Tabela ponte

**11.** No Power Query, qual ação combina duas tabelas com as mesmas colunas, empilhando linhas?

A) Mesclar consultas (Merge)  
B) Anexar consultas (Append)  
C) Agrupar por  
D) Coluna dinâmica

## Bloco 3 — Excel (3 questões)

**12.** Qual fórmula soma valores da coluna C apenas quando a região na coluna B é "Sul"?

A) `=CONT.SE(B:B;"Sul")`  
B) `=SOMA(C:C;"Sul")`  
C) `=SOMASE(B:B;"Sul";C:C)`  
D) `=PROCV("Sul";B:C;2;0)`

**13.** Você quer que o relatório atualize automaticamente quando novos CSVs chegarem na pasta. A melhor abordagem no Excel é:

A) Copiar e colar manualmente todo mês  
B) Usar Power Query (Obter Dados > Da Pasta) e clicar em Atualizar Tudo  
C) Usar apenas `=SOMA()`  
D) Salvar como PDF

**14.** `=SEERRO(PROCV(A2;Tabela;3;0);"Não encontrado")` faz o quê?

A) Retorna erro sempre  
B) Procura A2 e, se não encontrar, exibe "Não encontrado" em vez de #N/D  
C) Apaga a tabela  
D) Converte texto em número

## Bloco 4 — Raciocínio lógico e numérico (6 questões)

**15.** Uma base tinha 2.000 registros. Após limpeza, 15% foram removidos por duplicidade. Quantos registros restaram?

A) 300  
B) 1.700  
C) 1.850  
D) 1.985

**16.** O ticket médio de uma loja é R$ 80. Após uma campanha, subiu para R$ 92. Qual foi o aumento percentual?

A) 12%  
B) 15%  
C) 13,04%  
D) 10%

**17.** Sequência: 2, 6, 12, 20, 30, __. Qual o próximo número?

A) 40  
B) 42  
C) 44  
D) 36

**18.** Em um dashboard, o KPI "OTIF" caiu de 96% para 88% em um mês, enquanto o volume de entregas subiu 30%. A leitura mais cuidadosa é:

A) O desempenho melhorou, pois houve mais entregas  
B) Pode haver perda de qualidade operacional com o aumento de volume; investigar causas  
C) OTIF não tem relação com entregas  
D) O KPI deve ser ignorado

**19.** Se 3 analistas montam 12 relatórios em 4 dias, quantos relatórios 5 analistas montam em 4 dias (mesmo ritmo)?

A) 15  
B) 20  
C) 24  
D) 18

**20.** Em uma tabela, 60% dos chamados são "Resolvidos", 25% "Em andamento" e o resto "Abertos". Qual a porcentagem de "Abertos"?

A) 10%  
B) 15%  
C) 20%  
D) 35%

## Bloco 5 — Inglês técnico (4 questões)

**21.** No contexto de dados, "dashboard" significa:

A) Banco de dados  
B) Painel visual com indicadores e gráficos  
C) Consulta SQL  
D) Erro de sistema

**22.** "The stakeholder requested a weekly report." significa:

A) O banco de dados falhou  
B) A parte interessada solicitou um relatório semanal  
C) O desenvolvedor apagou o relatório  
D) O sistema gerou um erro semanal

**23.** Qual termo descreve um valor muito fora do padrão em um conjunto de dados?

A) Pipeline  
B) Outlier  
C) Backlog  
D) Sprint

**24.** "We need to clean the dataset before building the dashboard." O que deve ser feito primeiro?

A) Publicar o dashboard  
B) Limpar o conjunto de dados  
C) Apagar o dashboard  
D) Traduzir o relatório

---

## Gabarito e justificativas

| Q | Resp. | Justificativa |
|---|---|---|
| 1 | **B** | Filtro em agregação usa `HAVING`; `WHERE` não filtra `SUM()` agregado. |
| 2 | **C** | `LEFT JOIN` a partir de clientes mantém todos os clientes, mesmo sem pedido. |
| 3 | **B** | `COUNT(coluna)` ignora NULL; `COUNT(*)` conta linhas. |
| 4 | **C** | `WHERE` filtra linhas antes do `GROUP BY`; `HAVING` filtra depois. |
| 5 | **B** | CTE é resultado temporário nomeado, melhora legibilidade e reutilização na consulta. |
| 6 | **B** | `CASE WHEN ... THEN ... ELSE ... END` é a sintaxe SQL padrão. |
| 7 | **B** | Coluna calculada = linha a linha/armazenada; medida = contexto de filtro/visual. |
| 8 | **C** | `DIVIDE(numerador, denominador)` trata divisão por zero com segurança. |
| 9 | **A** | `SAMEPERIODLASTYEAR` dentro de `CALCULATE` compara com o mesmo período do ano anterior. |
| 10 | **B** | Fato armazena eventos/métricas; dimensão armazena atributos descritivos. |
| 11 | **B** | Append/anexar empilha linhas; Merge/mesclar junta colunas por chave. |
| 12 | **C** | `SOMASE(intervalo_criterio; criterio; intervalo_soma)`. |
| 13 | **B** | Power Query "Da Pasta" + Atualizar Tudo automatiza ingestão recorrente. |
| 14 | **B** | `SEERRO` captura erro (ex.: #N/D) e retorna valor alternativo. |
| 15 | **B** | 15% de 2000 = 300; 2000 - 300 = 1700. |
| 16 | **B** | (92-80)/80 = 12/80 = 0,15 = 15%. |
| 17 | **B** | Diferenças: +4,+6,+8,+10... próximo +12; 30+12=42. |
| 18 | **B** | Queda de OTIF com aumento de volume sugere pressão operacional; investigar causa raiz. |
| 19 | **B** | 3 analistas→12 em 4 dias = 4 por analista; 5 analistas→20. |
| 20 | **B** | 100% - 60% - 25% = 15%. |
| 21 | **B** | Dashboard = painel visual de indicadores/gráficos. |
| 22 | **B** | Stakeholder = parte interessada; requested a weekly report = solicitou relatório semanal. |
| 23 | **B** | Outlier = valor atípico/fora do padrão. |
| 24 | **B** | "Clean the dataset..." = limpar o conjunto de dados antes de construir o dashboard. |

---

## Como usar o resultado

- **≥ 21:** bom nível; foque em velocidade e casos de entrevista.
- **16–20:** bom, mas revise os blocos com erro (SQL e DAX costumam ser decisivos).
- **< 16:** volte ao [Material de estudo](/material/analista-dados/) e refaça em 3 dias.

## 🔗 Prática extra

- [SQLZoo](https://sqlzoo.net/) — exercícios SQL interativos
- [HackerRank SQL](https://www.hackerrank.com/domains/sql) — desafios por nível
- [LeetCode Database](https://leetcode.com/problemset/database/) — questões de entrevista
- [Microsoft Learn Power BI](https://learn.microsoft.com/en-us/training/powerplatform/power-bi) — trilhas gratuitas
- [Khan Academy](https://www.khanacademy.org/math/statistics-probability) — estatística e raciocínio numérico
