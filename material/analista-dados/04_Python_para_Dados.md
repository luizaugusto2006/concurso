# 🐍 PYTHON PARA DADOS — RESUMO FOCADO NA VAGA

> **Vaga:** Analista de Dados · Michelin · Manaus
> **Requisitos atendidos aqui:** desenvolvimento de software/automação · análise e predição de dados · métricas · qualidade de bases

---

## 📖 Conteúdo

### 1. Por que Python para dados
- **Gratuito e open source**, com enorme comunidade (vagas pedem Python junto com SQL e Power BI).
- **Linguagem de alto nível**: código próximo do inglês, fácil de ler — ideal para quem automatiza rotinas repetitivas (a vaga pede *automação*).
- **Ecossistema completo:** `pandas` (tabelas), `numpy` (cálculo), `matplotlib`/`seaborn` (gráficos), `scikit-learn` (predição).
- **Integra com tudo:** lê CSV, Excel, banco de dados (via SQLAlchemy) e devolve dados prontos para o Power BI.
- **Automação real:** rodar um relatório todo dia sem abrir a planilha.

### 2. Fundamentos rápidos (o suficiente para ler e escrever scripts)

| Conceito | O que é | Exemplo |
|---|---|---|
| **Variável** | caixa com nome para guardar valor | `idade = 30` |
| **Tipos** | `int` (inteiro), `float` (decimal), `str` (texto), `bool` (True/False) | `preco = 19.9` |
| **Lista** | coleção ordenada, mutável, entre `[ ]` | `vendas = [10, 20, 30]` |
| **Dicionário** | pares chave → valor, entre `{ }` | `{"produto": "pneu", "qtd": 5}` |
| **Função** | bloco reutilizável com `def` | `def ticket(total, qtd): return total/qtd` |
| **Laço `for`** | percorre uma coleção | `for v in vendas: print(v)` |
| **`if` / `else`** | condicional | `if v > 100: print("alta")` |

```python
# exemplos de uma linha
vendas = [10, 20, 30]          # lista
dados = {"loja": "MA", "uf": "AM"}  # dicionário
ticket_medio = sum(vendas) / len(vendas)  # função embutida
for v in vendas:               # laço
    if v > 15:
        print("destaque")
```

**Função própria:**
```python
def ticket(total, qtd):
    """Calcula o ticket médio tratando divisão por zero."""
    return total / qtd if qtd else 0
```

### 3. Pandas — a biblioteca central

- **`DataFrame`** = tabela (linhas e colunas), como uma planilha em memória. **`Series`** = uma única coluna.
- **Importação:** `pd.read_csv("arquivo.csv")` (separador `;` comum em exportações brasileiras: `sep=";"`).

| Operação | Código | Uso na vaga |
|---|---|---|
| Ler CSV | `df = pd.read_csv("vendas.csv")` | carregar a base |
| Ver início | `df.head()` | conferir se importou certo |
| Ver tipos/nulos | `df.info()` | **qualidade de bases** |
| Estatística | `df.describe()` | média, min, max |
| Selecionar colunas | `df[["data", "valor"]]` | montar relatório |
| Filtro | `df[df["uf"] == "AM"]` | recortar por região/loja |
| Filtro combinado | `df[(df["valor"] > 100) & (df["uf"] == "AM")]` | recorte duplo |
| Nova coluna | `df["ticket"] = df["valor"] / df["qtd"]` | criar métrica |
| Agrupar | `df.groupby("mes")["valor"].sum()` | **vendas por mês** |
| Ordenar | `df.sort_values("valor", ascending=False)` | ranking |
| Contar valores | `df["produto"].value_counts()` | frequência |
| Unir bases | `pd.merge(a, b, on="id", how="left")` | enriquecer dados |

**Tratamento de nulos e duplicatas (qualidade de bases):**
```python
df.isnull().sum()              # conta nulos por coluna
df = df.dropna(subset=["valor"])      # remove linhas sem valor
df["regiao"] = df["regiao"].fillna("Não informado")  # imputa valor padrão
df = df.drop_duplicates()      # remove duplicatas exatas
df = df.drop_duplicates(subset=["id_pedido"], keep="last")  # mantém a mais recente
```

**`groupby` (o coração das métricas):** separa por categoria → aplica agregação (`sum`, `mean`, `count`) → reagrupa. Equivale ao `GROUP BY` do SQL.

**`merge` (como JOIN):** `how="inner"` (só os que batem), `"left"` (tudo da base esquerda), `"outer"` (tudo). Cuidado: merge mal feito **duplica linhas** — sempre confira `len(df)` antes e depois.

### 4. Matplotlib básico
- `import matplotlib.pyplot as plt`
- `plt.bar(x, y)` barras · `plt.plot(x, y)` linhas (tendência) · `plt.hist(valores)` distribuição.
- Sempre: `plt.title()`, `plt.xlabel()`, `plt.ylabel()`, `plt.tight_layout()`, `plt.show()`.

### 5. Python × SQL × Power BI — quando usar cada um

| Ferramenta | Melhor para | Exemplo |
|---|---|---|
| **SQL** | extrair e agregar dados **no banco** | trazer vendas do mês com JOIN |
| **Python** | automação, tratamento sujo, predição, gráficos customizados | limpar CSV todo dia, regressão, laço de relatórios |
| **Power BI** | dashboards interativos e publicação para stakeholders | painel de KPIs atualizado |

**Regra prática (vai cair em entrevista):**
1. Precisa só de números consolidados do banco → **SQL**.
2. Precisa automatizar/limpar/modelar/predizer → **Python**.
3. Precisa mostrar e compartilhar com a área de negócio → **Power BI**.
4. Na prática, eles se complementam: **SQL extrai → Python trata → Power BI apresenta**.

### 6. Predição (a vaga pede "análise e predição")
- **Regressão linear** (scikit-learn ou statsmodels) estima uma variável a partir de outra(s): `y = a + b·x`.
- Fluxo: separar treino/teste → treinar (`fit`) → prever (`predict`) → avaliar (R², MAE).
- **Cuidado ético-técnico:** predição é *estimativa*, não garantia; sempre informe a margem de erro.

### 7. Qualidade de bases com Python (checklist do analista)
- [ ] `df.info()` — tipos corretos (datas como `datetime`, números como `float`)?
- [ ] Nulos: remover, imputar ou sinalizar? (decisão documentada)
- [ ] Duplicatas removidas com critério explícito
- [ ] Padronização de texto (`str.strip().str.lower()`) e de moeda (trocar vírgula decimal)
- [ ] Outliers verificados (valores absurdos distorcem média)
- [ ] Dicionário de dados atualizado

---

## 🔗 Links para estudar

- [Curso em Vídeo (Python)](https://cursoemvideo.com/)
- [Kaggle Learn](https://www.kaggle.com/learn)
- [Documentação do pandas](https://pandas.pydata.org/docs/)
- [NumPy](https://numpy.org/)
- [Matplotlib](https://matplotlib.org/)
- [freeCodeCamp](https://www.freecodecamp.org/)

---

## 📄 Modelos para copiar

### Modelo 1 — Ler CSV e inspecionar
```python
import pandas as pd

# Exportações brasileiras costumam usar ";" e vírgula decimal
df = pd.read_csv("vendas.csv", sep=";", decimal=",", encoding="utf-8")

print(df.head(10))   # primeiras linhas
print(df.shape)      # (linhas, colunas)
print(df.info())     # tipos e nulos
print(df.describe()) # média, desvio, min, max das colunas numéricas
```

### Modelo 2 — Tratar nulos e duplicatas (qualidade de bases)
```python
# 1) duplicatas
print("duplicatas:", df.duplicated().sum())
df = df.drop_duplicates(subset=["id_pedido"], keep="last")

# 2) nulos
print(df.isnull().sum())
df = df.dropna(subset=["valor"])                 # remove sem valor
df["regiao"] = df["regiao"].fillna("Não informado")  # imputa rótulo

# 3) tipos e padronização
df["data"] = pd.to_datetime(df["data"], dayfirst=True)
df["produto"] = df["produto"].str.strip().str.lower()
```

### Modelo 3 — Vendas por mês com groupby
```python
df["mes"] = df["data"].dt.to_period("M")   # cria coluna de mês (ex.: 2026-03)

vendas_mes = (
    df.groupby("mes")
      .agg(  # agrega
          receita=("valor", "sum"),
          pedidos=("id_pedido", "nunique"),
          ticket_medio=("valor", "mean")
      )
      .reset_index()   # volta "mes" para coluna
      .sort_values("mes")
)

print(vendas_mes)
```

### Modelo 4 — Merge de bases (como um LEFT JOIN)
```python
# base de vendas + dimensão de lojas
df_lojas = pd.read_csv("lojas.csv", sep=";")

base = pd.merge(
    df, df_lojas,
    on="id_loja",          # chave de junção
    how="left",            # mantém todas as vendas (mesmo sem loja cadastrada)
    validate="many_to_one" # garante que não duplica linhas
)

print(len(df), len(base))  # sempre confira se o tamanho não explodiu
print(base.isnull().sum())
```

### Modelo 5 — Gráfico de barras com matplotlib
```python
import matplotlib.pyplot as plt

receita = df.groupby(df["data"].dt.month)["valor"].sum()

plt.figure(figsize=(10, 5))
plt.bar(receita.index, receita.values, color="steelblue")
plt.title("Receita por mês")
plt.xlabel("Mês")
plt.ylabel("Receita (R$)")
plt.xticks(receita.index)
plt.tight_layout()
plt.savefig("receita_por_mes.png", dpi=150)  # salva para o relatório
plt.show()
```

### Modelo 6 — Mini-automação (relatório simples)
```python
# roda todo dia: filtra, calcula KPI e salva CSV resumido
df_hoje = df[df["data"] == pd.Timestamp.today().normalize()]

resumo = df_hoje.groupby("regiao")["valor"].agg(["sum", "count", "mean"])
resumo.columns = ["receita", "pedidos", "ticket_medio"]
resumo.to_csv("resumo_diario.csv", sep=";")

print(resumo)
```

---

## ✅ Checklist de revisão

- [ ] Sei explicar por que Python é usado em automação e análise de dados
- [ ] Sei ler um CSV com `read_csv`, usar `head`, `info` e `describe`
- [ ] Sei filtrar linhas e criar colunas novas no pandas
- [ ] Sei agrupar com `groupby` e calcular métricas (`sum`, `mean`, `count`)
- [ ] Sei unir bases com `merge` e verificar se não dupliquei linhas
- [ ] Sei tratar nulos (`isnull`, `dropna`, `fillna`) e duplicatas (`drop_duplicates`)
- [ ] Sei montar um gráfico de barras no matplotlib com título e eixos
- [ ] Sei justificar quando usar Python × SQL × Power BI
