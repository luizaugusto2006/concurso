# 📓 SQL — RESUMO PARA ANALISTA DE DADOS

> **Vaga:** Analista de Dados · Michelin · Manaus (AM)
> **Requisito da vaga:** SQL (filtra, cruza e resume bases de dados)
> **Dialeto de referência:** SQL Server (comum em empresas BR) · equivalentes PostgreSQL/MySQL marcados

---

## 📖 Conteúdo

### 1. Fundamentos: SELECT, WHERE, ORDER BY, LIMIT

```sql
SELECT  coluna1, coluna2          -- o que você quer ver (ou * = tudo)
FROM    tabela                    -- de onde vem
WHERE   condicao                 -- filtra LINHAS (antes de agrupar)
ORDER BY coluna DESC             -- ordena o resultado
TOP 10                           -- limita (SQL Server) / LIMIT 10 (PostgreSQL)
```

| Operador | Significado | Exemplo |
|---|---|---|
| `=`, `<>`, `>`, `<`, `>=`, `<=` | comparação | `WHERE valor > 100` |
| `BETWEEN a AND b` | intervalo (inclusive) | `WHERE data BETWEEN '2026-01-01' AND '2026-06-30'` |
| `IN (lista)` | pertence à lista | `WHERE status IN ('Ativo','Pendente')` |
| `LIKE` | padrão de texto | `WHERE nome LIKE 'A%'` |
| `AND`, `OR`, `NOT` | lógica | `WHERE cidade = 'Manaus' AND valor > 500` |
| `IS NULL` / `IS NOT NULL` | vazio | `WHERE email IS NULL` |

**Curingas do LIKE:**

| Curinga | Significado | Exemplo |
|---|---|---|
| `%` | qualquer sequência (0 ou +) | `'An%'` → Ana, André, Amazonas |
| `_` | exatamente 1 caractere | `'A_o'` → Abo, Aço |

### 2. Funções de texto

| Tarefa | SQL Server | PostgreSQL | Exemplo |
|---|---|---|---|
| Maiúsculas/minúsculas | `UPPER()`, `LOWER()` | igual | `UPPER('ana')` → `ANA` |
| Tamanho | `LEN(col)` | `LENGTH(col)` | `LEN('Ana')` → 3 |
| Aparar espaços | `LTRIM()`, `RTRIM()`, `TRIM()` | `TRIM()` | `TRIM('  ana  ')` → `ana` |
| Subtexto | `SUBSTRING(s, 2, 3)` | `SUBSTRING(s, 2, 3)` | `'Analista'[2..3]` → `na` |
| Concatenar | `CONCAT(a, b)` ou `a + b` | `a \|\| b` ou `CONCAT()` | `CONCAT(nome, ' - ', cidade)` |
| Substituir | `REPLACE(s, 'a', 'b')` | igual | `REPLACE('2026-01','01','02')` |
| Posição | `CHARINDEX('x', s)` | `POSITION('x' IN s)` | `CHARERROR` — ver `CHARINDEX('ana','Analista')` → 1 |
| Início/fim | `LEFT(s, 3)`, `RIGHT(s, 3)` | `LEFT()`, `RIGHT()` | `LEFT('2026-01-15', 4)` → `2026` |

> 💡 Texto vem entre **aspas simples**: `'Analista'`. Número não leva aspas.

### 3. Funções de data

| Tarefa | SQL Server | PostgreSQL |
|---|---|---|
| Data/hora atual | `GETDATE()` | `NOW()`, `CURRENT_DATE` |
| Partes da data | `YEAR(d)`, `MONTH(d)`, `DATEPART(year, d)` | `EXTRACT(year FROM d)` |
| Somar/subtrair | `DATEADD(month, 3, d)` | `d + INTERVAL '3 months'` |
| Diferença | `DATEDIFF(day, d1, d2)` | `d2 - d1` |
| Início do mês | `DATEFROMPARTS(YEAR(d), MONTH(d), 1)` | `DATE_TRUNC('month', d)` |
| Fim do mês | `EOMONTH(d, 0)` | `(d + INTERVAL '1 month') - INTERVAL '1 day'` |
| Formatar | `FORMAT(d, 'yyyy-MM')`, `CONVERT(...)` | `TO_CHAR(d, 'YYYY-MM')` |

```sql
-- Exemplo comentado: ticket médio do mês corrente
SELECT ROUND(SUM(valor) / NULLIF(COUNT(*), 0), 2) AS ticket_medio
FROM pedidos
WHERE data_pedido >= DATEFROMPARTS(YEAR(GETDATE()), MONTH(GETDATE()), 1)
  AND data_pedido <  DATEADD(month, 1, DATEFROMPARTS(YEAR(GETDATE()), MONTH(GETDATE()), 1));
```

### 4. NULL (ausência de valor)

- `WHERE col = NULL` **nunca retorna linha** (NULL não é igual a nada). Use `IS NULL` / `IS NOT NULL`.
- `NULL` propagam: qualquer operação com NULL resulta em NULL.
- Agregações **ignoram** NULL: `COUNT(col)` não conta NULL; `COUNT(*)` conta linhas; `SUM/AVG/MIN/MAX` ignoram.
- `GROUP BY` reúne todos os NULLs **em um único grupo**.

| Função | O que faz | Exemplo |
|---|---|---|
| `ISNULL(a, b)` (SQL Server) / `IFNULL` (MySQL) | substitui NULL por b | `ISNULL(email, 'sem email')` |
| `COALESCE(a, b, c...)` | primeiro valor não nulo (funciona em todo banco) | `COALESCE(telefone, celular, '—')` |
| `NULLIF(a, b)` | devolve NULL se a = b | `NULLIF(COUNT(*), 0)` evita divisão por zero |

```sql
-- Exemplo comentado: e-mail alternativo sem quebrar em divisão
SELECT nome, COALESCE(email, 'sem_cadastro') AS contato,
       ROUND(valor / NULLIF(qtd, 0), 2) AS preco_unitario
FROM clientes;
```

### 5. Agregações, GROUP BY e HAVING

| Função | Retorna |
|---|---|
| `COUNT(*)` / `COUNT(col)` | nº de linhas / nº de valores não nulos |
| `SUM(col)` | soma |
| `AVG(col)` | média (ignora NULL) |
| `MIN(col)` / `MAX(col)` | menor / maior valor |

**Regra de ouro:** toda coluna do `SELECT` que **não** é agregada precisa estar no `GROUP BY`.

**WHERE × HAVING:**

| | `WHERE` | `HAVING` |
|---|---|---|
| Quando filtra | **antes** de agrupar (linhas) | **depois** de agrupar (grupos) |
| Aceita agregação? | **Não** (`WHERE COUNT(*) > 5` é erro) | **Sim** (`HAVING COUNT(*) > 5`) |
| Exemplo | `WHERE status = 'Concluído'` | `HAVING SUM(valor) > 10000` |

**Ordem de execução:** `FROM → WHERE → GROUP BY → HAVING → SELECT → DISTINCT → ORDER BY → LIMIT`.

```sql
-- Exemplo comentado: vendedores com mais de 30 pedidos concluídos e faturamento > 50 mil
SELECT id_vendedor, COUNT(*) AS qtd, SUM(valor) AS total
FROM pedidos
WHERE status = 'Concluído'          -- 1º: filtra linhas
GROUP BY id_vendedor                -- 2º: agrupa
HAVING COUNT(*) > 30 AND SUM(valor) > 50000   -- 3º: filtra grupos
ORDER BY total DESC;                -- 4º: ordena
```

### 6. JOINs (cruzar tabelas)

| Tipo | O que retorna | Quando usar |
|---|---|---|
| **INNER JOIN** | só linhas com par **nas duas** tabelas | pedidos que **têm** cliente válido; cruzar vendas × produtos vendidos |
| **LEFT JOIN** | **tudo** da tabela da esquerda + par da direita (NULL se não houver) | manter todos os clientes e ver se têm pedido; relatórios que não podem perder registros |
| **RIGHT JOIN** | tudo da tabela da direita + par da esquerda | equivalente a LEFT com as tabelas invertidas (evite: leia de trás pra frente) |
| **FULL OUTER JOIN** | tudo das **duas** tabelas (NULL onde falta par) | reconciliar duas bases (ex.: financeiro × logística) |
| **CROSS JOIN** | produto cartesiano (todas as combinações) | matrizes, calendários, simulações |
| **SELF JOIN** | tabela consigo mesma (com apelido) | comparar linhas entre si (gerente × subordinado) |

```sql
-- Padrão com apelidos: v = vendas, c = clientes
SELECT c.nome, v.data_pedido, v.valor
FROM clientes c
LEFT JOIN vendas v ON v.id_cliente = c.id_cliente;   -- ON define como casar
```

- **Chave composta:** `ON a.id1 = b.id1 AND a.id2 = b.id2`.
- **Muitos-para-muitos:** use tabela de junção (ex.: `pedidos_produtos`).
- Linhas sem par ficam com NULL na coluna da tabela que **não** participou — é assim que se detecta "quem não tem".

### 7. Subconsultas (consultas dentro de consultas)

| Tipo | Onde entra | Exemplo |
|---|---|---|
| **Escalar** (1 valor) | `WHERE` | `WHERE valor > (SELECT AVG(valor) FROM vendas)` |
| **Lista** | `WHERE ... IN` | `WHERE id_cliente IN (SELECT id_cliente FROM vendas WHERE valor > 1000)` |
| **Correlacionada / EXISTS** | `WHERE EXISTS(...)` | testa se existe pelo menos 1 registro relacionado |
| **Derivação** | `FROM (SELECT ...) AS t` | resulta intermediário que pode ser reaproveitado |

```sql
-- EXISTS: clientes que compraram pelo menos uma vez (roda por linha externa)
SELECT c.nome
FROM clientes c
WHERE EXISTS (SELECT 1 FROM vendas v WHERE v.id_cliente = c.id_cliente);

-- ⚠️ NOT IN: se a subconsulta retornar NULL, o resultado fica VAZIO → prefira NOT EXISTS
```

### 8. CASE WHEN (classificação condicional)

```sql
CASE
    WHEN condicao1 THEN valor1      -- avalia de cima pra baixo
    WHEN condicao2 THEN valor2      -- para no primeiro TRUE
    ELSE padrao                     -- se omitido, devolve NULL
END
```

- Funciona no `SELECT`, no `GROUP BY` e no `ORDER BY`.
- `CASE` **dentro** de agregação cria métrica: `SUM(CASE WHEN status='Cancelado' THEN 1 ELSE 0 END)`.

```sql
-- Exemplo comentado: faixa de ticket por pedido
SELECT id_pedido, valor,
       CASE WHEN valor >= 1000 THEN 'Alto'
            WHEN valor >= 300  THEN 'Médio'
            ELSE 'Baixo' END AS faixa
FROM pedidos;
```

### 9. CTE (Common Table Expression — `WITH`)

- Define um **resultado nomeado** usado na sequência; deixa a consulta legível e evita subconsultas aninhadas.
- Vários CTEs: separados por vírgula, todos depois de um único `WITH`.
- Visível apenas na própria consulta; pode ser citado **mais de uma vez** no `SELECT` final.
- `WITH RECURSIVE` (PostgreSQL) resolve hierarquias (categorias → subcategorias, organograma).

```sql
WITH resumo AS (            -- 1º: define
    SELECT id_cliente, SUM(valor) AS receita
    FROM vendas GROUP BY id_cliente
)
-- 2º: consome (pode usar resumo 2x, ex.: total geral e por cliente)
SELECT c.nome, r.receita
FROM resumo r JOIN clientes c ON c.id_cliente = r.id_cliente
WHERE r.receita > (SELECT AVG(receita) FROM resumo)
ORDER BY r.receita DESC;
```

### 10. Boas práticas e desempenho

- **Não use `SELECT *`** em produção: selecione só as colunas necessárias.
- **Não envolva a coluna filtrada em função** (quebra o índice): `WHERE YEAR(data) = 2026` ❌ → `WHERE data >= '2026-01-01' AND data < '2027-01-01'` ✅.
- Filtre **cedo** no `WHERE`; use `TOP/LIMIT` para conferir amostras.
- Padronize apelidos (`v`, `c`, `p`), comente consultas complexas e versione os scripts.
- Divisão por zero: sempre `NULLIF(denominador, 0)`.
- Desempenho: índices em colunas de `JOIN`/`WHERE`; diagnostique com `EXPLAIN` (PostgreSQL) ou `SET STATISTICS IO ON` (SQL Server).

---

## 🔗 Links para estudar

- [SQLZoo](https://sqlzoo.net/) — tutor interativo com lições passo a passo (SELECT, JOIN, agregações) e correção automática.
- [W3Schools SQL](https://www.w3schools.com/sql/) — referência rápida de sintaxe com exemplos executáveis e "try it yourself" no navegador.
- [Mode SQL Tutorial](https://mode.com/sql-tutorial/) — tutorial do básico ao avançado com datasets reais e explicações de raciocínio analítico.
- [LeetCode — Database](https://leetcode.com/problemset/database) — problemas de SQL ranqueados por dificuldade (easy → hard) para treinar entrevista técnica.
- [HackerRank — SQL](https://www.hackerrank.com/domains/sql) — desafios por tópico (agregações, JOINs, subqueries) com testes automáticos.
- [Kaggle — Learn](https://www.kaggle.com/learn) — microcursos gratuitos (SQL, Python, Pandas) com notebooks e certificados.

---

## 📄 Modelos para copiar

### Modelo 1 — Relatório de vendas por mês

```sql
-- Receita, pedidos e ticket médio por mês (apenas pedidos concluídos)
SELECT  YEAR(v.data_pedido)  AS ano,
        MONTH(v.data_pedido) AS mes,
        COUNT(DISTINCT v.id_pedido)      AS qtd_pedidos,
        SUM(v.valor_total)               AS receita,
        ROUND(AVG(v.valor_total), 2)     AS ticket_medio
FROM vendas v
WHERE v.status = 'Concluído'
  AND v.data_pedido >= '2026-01-01'
GROUP BY YEAR(v.data_pedido), MONTH(v.data_pedido)
ORDER BY ano, mes;
```

### Modelo 2 — Top 10 clientes por faturamento

```sql
-- Ranking dos 10 maiores clientes (INNER JOIN descarta quem não tem venda)
SELECT TOP 10
        c.nome AS cliente,
        SUM(v.valor_total)             AS receita_total,
        COUNT(DISTINCT v.id_pedido)    AS qtd_pedidos,
        ROUND(AVG(v.valor_total), 2)   AS ticket_medio
FROM clientes c
INNER JOIN vendas v ON v.id_cliente = c.id_cliente
GROUP BY c.nome
ORDER BY receita_total DESC;
-- PostgreSQL/MySQL: troque "TOP 10" por "LIMIT 10" no final
```

### Modelo 3 — Clientes sem pedido (anti-join)

```sql
-- LEFT JOIN + IS NULL = quem NÃO tem registro na outra tabela
SELECT  c.id_cliente, c.nome, c.cidade
FROM clientes c
LEFT JOIN vendas v ON v.id_cliente = c.id_cliente
WHERE v.id_pedido IS NULL
ORDER BY c.nome;
```

### Modelo 4 — Variação mês a mês com LAG + CASE

```sql
-- Variação % da receita vs mês anterior e classificação da tendência
WITH receita_mensal AS (
    SELECT YEAR(data_pedido) AS ano, MONTH(data_pedido) AS mes,
           SUM(valor_total)  AS receita
    FROM vendas
    WHERE status = 'Concluído'
    GROUP BY YEAR(data_pedido), MONTH(data_pedido)
)
SELECT  ano, mes, receita,
        LAG(receita) OVER (ORDER BY ano, mes) AS receita_mes_ant,
        ROUND(100.0 * (receita - LAG(receita) OVER (ORDER BY ano, mes))
              / NULLIF(LAG(receita) OVER (ORDER BY ano, mes), 0), 2) AS variacao_pct,
        CASE WHEN LAG(receita) OVER (ORDER BY ano, mes) IS NULL THEN 'Sem base'
             WHEN receita > LAG(receita) OVER (ORDER BY ano, mes) THEN 'Alta'
             WHEN receita < LAG(receita) OVER (ORDER BY ano, mes) THEN 'Queda'
             ELSE 'Estável' END AS tendencia
FROM receita_mensal
ORDER BY ano, mes;
```

### Modelo 5 — CTE + subconsulta: clientes acima da média

```sql
-- Receita por cliente, mantendo só quem fatura acima da média geral
WITH resumo_clientes AS (
    SELECT id_cliente, SUM(valor_total) AS receita, COUNT(*) AS qtd
    FROM vendas
    WHERE status = 'Concluído'
    GROUP BY id_cliente
)
SELECT  c.nome, c.cidade, r.receita, r.qtd
FROM resumo_clientes r
JOIN clientes c ON c.id_cliente = r.id_cliente
WHERE r.receita > (SELECT AVG(receita) FROM resumo_clientes)
ORDER BY r.receita DESC;
```

### Modelo 6 — EXISTS: clientes da categoria "Pneus"

```sql
-- Só clientes que compraram pelo menos um produto da categoria
SELECT c.nome, c.cidade
FROM clientes c
WHERE EXISTS (
    SELECT 1
    FROM vendas v
    JOIN produtos p ON p.id_produto = v.id_produto
    WHERE v.id_cliente = c.id_cliente
      AND p.categoria = 'Pneus'
)
ORDER BY c.nome;
```

---

## ✅ Checklist de revisão

- [ ] Monto `SELECT / WHERE / ORDER BY / TOP-LIMIT` do zero sem consultar material
- [ ] Sei a diferença entre `WHERE` e `HAVING` e explico quando usar cada um
- [ ] Escrevo `INNER`, `LEFT` e `FULL JOIN` e justifico quando usar cada tipo
- [ ] Trato `NULL` com `IS NULL`, `COALESCE` e `NULLIF` (inclusive em divisões)
- [ ] Uso `CASE WHEN` para classificar e para agregar (`SUM(CASE ...)`)
- [ ] Monto CTEs (`WITH`) para relatórios em etapas legíveis
- [ ] Reescrevi as 6 consultas-modelo acima do zero e rodei em um ambiente SQL
- [ ] Resolvi 10 exercícios no SQLZoo ou W3Schools e anotei os erros
