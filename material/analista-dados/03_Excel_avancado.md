# Excel Avançado e Power Query — Analista de Dados (Michelin)

> **Vaga:** Analista de Dados · Michelin · Manaus (AM)
> **Por que cai na vaga:** requisito explícito "Excel avançado" + "Power Query/Power Pivot" (que também rodam no Excel). Excel é base para automação e relatórios rápidos.

---

## 📖 Conteúdo

### 1) Fórmulas essenciais

| Situação | Fórmula | Observação |
|---|---|---|
| Buscar valor por chave | `=PROCV(chave; tabela; col; 0)` | 0 = correspondência exata |
| Busca moderna (esq/dir) | `=XLOOKUP(chave; onde_buscar; onde_retornar; "Não achado")` | Substitui PROCV |
| Somar com condição | `=SOMASE(intervalo; critério; soma)` | Uma condição |
| Somar com várias condições | `=SOMASES(soma; int1; crit1; int2; crit2)` | Múltiplos critérios |
| Contar com condição | `=CONT.SE(intervalo; critério)` | Ex.: `=CONT.SE(A:A;">100")` |
| Contar várias condições | `=CONT.SES(int1;crit1;int2;crit2)` |  |
| Posição + valor | `=ÍNDICE(retorno; CORRESP(chave; busca; 0))` | Flexível; padrão clássico |
| Condicional | `=SE(teste; se_sim; se_nao)` | Aninhe com cuidado |
| Múltiplas condições | `=SES(cond1;res1; cond2;res2; VERDADEIRO;"outro")` | Mais legível que SE aninhado |
| Tratar erro | `=SEERRO(fórmula; "valor padrão")` | Evita #N/D, #DIV/0! |
| Texto | `=CONCAT()`, `=ESQUERDA()`, `=DIREITA()`, `=EXT.TEXTO()`, `=ARRUMAR()` | Limpeza de texto |
| Data | `=HOJE()`, `=MÊS()`, `=ANO()`, `=DATADIF()` | Cálculos de período |

**Dica:** prefira `XLOOKUP` quando disponível; use `ÍNDICE+CORRESP` para compatibilidade.

### 2) Tabelas dinâmicas

1. Selecione os dados → **Inserir > Tabela Dinâmica**.
2. Arraste campos: **Linhas** (categorias), **Colunas** (quebras), **Valores** (soma/média/contagem), **Filtros** (slicers).
3. Formate valores: clique direito no valor → "Configurações do Campo de Valor" → Soma/Média/%.
4. Atualize quando os dados mudarem: **Analisar > Atualizar** (ou Atualizar Tudo).

**Usos típicos:** vendas por região/mês, ticket médio por produto, contagem de ocorrências por status.

### 3) Power Query no Excel

Mesma engine do Power BI (Dados > Obter Dados):

1. **Obter dados** de Excel/CSV/pasta/SQL.
2. **Transformar**: promover cabeçalhos, alterar tipos, remover linhas/colunas, filtrar, dividir, mesclar (join) e anexar (union).
3. **Fechar e Carregar** para tabela ou para o modelo de dados.

**Vantagem:** você grava os passos uma vez; quando a base muda, clica em "Atualizar" e o relatório se refaz. Isso é automação real.

### 4) Power Pivot no Excel

- Habilite em **Arquivo > Opções > Suplementos > COM > Power Pivot**.
- Carregue tabelas no Modelo de Dados (via Power Query: "Fechar e Carregar em..." → "Adicionar ao modelo de dados").
- Crie **relacionamentos** (Diagrama) entre fato e dimensões.
- Crie **medidas DAX** (como no Power BI): `Receita:=SUM(Fato[Valor])`, `Margem:=DIVIDE([Lucro],[Receita])`.
- Monte Tabela Dinâmica a partir do modelo de dados (com medidas reutilizáveis).

### 5) Boas práticas

- Mantenha **dados brutos** em aba separada (nunca edite na mão).
- Use **tabelas formatadas** (Ctrl+T) — fórmulas se expandem automaticamente.
- Nomes claros: abas, colunas, medidas.
- Documente premissas (o que é "ativo"? qual é o período?).
- Evite células mescladas em bases; evite fórmulas voláteis em excesso (`INDIRETO`, `DESLOC`).

---

## 🔗 Links para estudar

- [Excel Easy](https://exceleasy.com/) — tutoriais do básico ao avançado, com exemplos.
- [Microsoft Excel Support](https://support.microsoft.com/en-us/excel) — documentação oficial Microsoft.
- [ExcelJet](https://exceljet.net/) — referência rápida de fórmulas e atalhos.
- [Microsoft Learn Training](https://learn.microsoft.com/en-us/training/) — trilhas sobre Excel, Power Query e análise de dados.

---

## 📄 Modelos para copiar

### Modelo de fórmulas (situação → fórmula)

| Situação | Fórmula-modelo |
|---|---|
| Buscar preço do produto | `=PROCV([@Produto];Produtos!A:C;3;0)` |
| Buscar com XLOOKUP | `=XLOOKUP([@Produto];Produtos!A:A;Produtos!C:C;"Não encontrado")` |
| Receita total por região | `=SOMASE(Dados!B:B; "Sul"; Dados!E:E)` |
| Contar pedidos acima de 1000 | `=CONT.SE(Dados!E:E; ">1000")` |
| Margem segura | `=SEERRO(([@Receita]-[@Custo])/[@Receita]; 0)` |
| Classificar ticket | `=SES([@Valor]>=1000;"Alto";[@Valor]>=500;"Médio";VERDADEIRO;"Baixo")` |

### Passo a passo: relatório mensal automatizado (Power Query)

1. **Organize os arquivos:** pasta `dados/` com `vendas_jan.csv`, `vendas_fev.csv`... (mesma estrutura de colunas).
2. **Dados > Obter Dados > De Arquivo > Da Pasta** → selecione a pasta.
3. **Combinar e Transformar:** Power Query abre o preview; clique em "Combinar & Transformar".
4. **Limpeza:** promova cabeçalhos, defina tipos (Data, Número, Texto), remova linhas em branco, filtre status inválidos.
5. **Coluna calculada:** Adicionar Coluna > Coluna Personalizada → `Receita = [Quantidade] * [Preco]`.
6. **Fechar e Carregar em:** Tabela Dinâmica (ou Tabela + modelo de dados).
7. **Monte a TD:** Linhas=Mês, Colunas=Região, Valores=Soma de Receita.
8. **Formate:** moeda, gráfico de colunas, slicer de ano.
9. **Mês seguinte:** jogue o novo CSV na pasta → **Dados > Atualizar Tudo**. Pronto.

### Modelo de dicionário simples da planilha

| Aba/Tabela | Coluna | Tipo | Descrição | Fonte |
|---|---|---|---|---|
| Vendas | pedido_id | Texto | Identificador único do pedido | ERP |
| Vendas | data | Data | Data da venda | ERP |
| Vendas | valor | Moeda | Valor bruto do pedido | ERP |
| Clientes | cliente_id | Texto | Chave do cliente | CRM |

---

## ✅ Checklist de revisão

- [ ] Sei usar PROCV/XLOOKUP, SOMASE(S), CONT.SE(S), ÍNDICE+CORRESP, SEERRO
- [ ] Sei montar tabela dinâmica com filtros e % do total
- [ ] Sei importar e limpar dados no Power Query (tipos, nulos, mesclar)
- [ ] Sei criar relatório que atualiza com "Atualizar Tudo"
- [ ] Sei carregar no Power Pivot e criar medida DAX simples
- [ ] Sei separar dados brutos de relatório final
- [ ] Sei explicar para a entrevista como automatizei um relatório em Excel
