# Raciocínio Lógico — Resumo Completo (PF)

> Foco: lógica proposicional, tabelas-verdade, equivalências, negações, argumentação, quantificadores, conjuntos, probabilidade e problemas aritméticos.

---

## 1. Proposições e Conectivos

**Proposição**: sentença declarativa que pode ser V ou F. Não são proposições: perguntas, ordens, exclamações, sentenças abertas (`x > 2`).

| Conectivo | Símbolo | Nome | Verdadeiro quando |
|---|:---:|---|---|
| e | ∧ | Conjunção | ambas V |
| ou | ∨ | Disjunção inclusiva | ao menos uma V |
| ou...ou | ⊻ | Disjunção exclusiva | exatamente uma V |
| se..., então | → | Condicional | falso só em V→F |
| se e somente se | ↔ | Bicondicional | valores iguais |

### Tabela-verdade base
| p | q | p∧q | p∨q | p⊻q | p→q | p↔q |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| V | V | V | V | F | V | V |
| V | F | F | V | V | F | F |
| F | V | F | V | V | V | F |
| F | F | F | F | F | V | V |

**Negação (¬p)**: inverte o valor lógico.

---

## 2. Negação de Proposições Compostas (Leis de De Morgan)

| Proposição | Negação |
|---|---|
| ¬(p ∧ q) | ¬p ∨ ¬q |
| ¬(p ∨ q) | ¬p ∧ ¬q |
| ¬(p → q) | p ∧ ¬q |
| ¬(p ↔ q) | p ⊻ q (ou (p∧¬q)∨(¬p∧q)) |
| ¬(p ⊻ q) | p ↔ q |

**Essencial**: negar condicional NÃO é inverter; é manter antecedente e negar consequente.

---

## 3. Equivalências Lógicas

| Equivalência | Forma |
|---|---|
| Contrapositiva | p→q ≡ ¬q→¬p |
| Condicional por disjunção | p→q ≡ ¬p∨q |
| Dupla negação | ¬(¬p) ≡ p |
| Comutativa | p∧q≡q∧p; p∨q≡q∨p |
| Associativa | (p∧q)∧r≡p∧(q∧r) |
| Distributiva | p∧(q∨r)≡(p∧q)∨(p∧r) |
| Bicondicional | p↔q ≡ (p→q)∧(q→p) |

**Pegadinha**: p→q NÃO é equivalente a q→p (recíproca) nem a ¬p→¬q (inversa).

---

## 4. Tabela-Verdade, Tautologia, Contradição e Contingência

- **Tautologia**: sempre V (ex.: p∨¬p).
- **Contradição**: sempre F (ex.: p∧¬p).
- **Contingência**: V em alguns casos, F em outros.

Número de linhas: `2^n`, onde `n` é o número de proposições simples.

### Precedência (usual)
1. ¬
2. ∧
3. ∨ / ⊻
4. →
5. ↔

Use parênteses quando houver ambiguidade.

---

## 5. Argumentação Lógica

**Argumento válido**: se premissas verdadeiras, conclusão necessariamente verdadeira. Validade não depende da verdade real, mas da forma.

### Formas válidas clássicas
| Nome | Forma |
|---|---|
| Modus Ponens | p→q, p ⊢ q |
| Modus Tollens | p→q, ¬q ⊢ ¬p |
| Silogismo hipotético | p→q, q→r ⊢ p→r |
| Silogismo disjuntivo | p∨q, ¬p ⊢ q |
| Dilema construtivo | p→r, q→s, p∨q ⊢ r∨s |

### Falácias comuns
- Afirmar o consequente: p→q, q ⊢ p (inválido).
- Negar o antecedente: p→q, ¬p ⊢ ¬q (inválido).

**Método prático**: para testar validade, tente tornar premissas V e conclusão F. Se conseguir, argumento inválido.

---

## 6. Lógica de Primeira Ordem (Quantificadores)

| Quantificador | Símbolo | Leitura | Negação |
|---|:---:|---|---|
| Universal | ∀ | todo/qualquer | ¬(∀x P(x)) ≡ ∃x ¬P(x) |
| Existencial | ∃ | existe/algum | ¬(∃x P(x)) ≡ ∀x ¬P(x) |

### Proposições categóricas
| Forma | Exemplo | Negação típica |
|---|---|---|
| Todo A é B | Todo policial é servidor | Algum A não é B |
| Nenhum A é B | Nenhum suspeito é testemunha | Algum A é B |
| Algum A é B | Algum agente é perito | Nenhum A é B |
| Algum A não é B | Algum documento não é válido | Todo A é B |

**Atenção**: "Algum" significa pelo menos um (pode ser todos, em lógica geral, mas em prova categórica costuma tratar-se como particular; siga o padrão da banca/questão).

---

## 7. Diagramas Lógicos e Conjuntos

### Operações
| Operação | Símbolo | Significado |
|---|:---:|---|
| União | A ∪ B | elementos em A ou B |
| Interseção | A ∩ B | elementos em A e B |
| Diferença | A − B | em A e não em B |
| Complementar | Aᶜ | fora de A no universo |

### Fórmulas úteis
- `n(A ∪ B) = n(A) + n(B) - n(A ∩ B)`
- `n(A ∪ B ∪ C) = n(A)+n(B)+n(C) - n(A∩B)-n(A∩C)-n(B∩C) + n(A∩B∩C)`

### Problemas de conjuntos
Monte diagrama de Venn de dentro para fora (interseção central primeiro). Confira total com universo.

---

## 8. Sequências, Padrões e Raciocínio Analítico

- **Aritmética**: diferença constante. `a_n = a1 + (n-1)r`.
- **Geométrica**: razão constante. `a_n = a1 * q^(n-1)`.
- **Padrões mistos**: alternância, soma de dígitos, Fibonacci, posições.
- **Matrizes/figuras**: observe linha, coluna, diagonais e transformações.

Dica: teste hipótese simples antes de fórmulas complexas.

---

## 9. Porcentagem, Razão, Proporção e Regra de Três

| Tema | Fórmula/Ideia |
|---|---|
| Porcentagem | `p% de V = V*p/100` |
| Aumento | `V*(1+i)` |
| Desconto | `V*(1-i)` |
| Aumentos sucessivos | multiplicar fatores, não somar % diretamente |
| Razão | `a:b = a/b` |
| Proporção | `a/b = c/d => a*d=b*c` |
| Regra de três direta | grandezas crescem juntas |
| Regra de três inversa | uma cresce, outra diminui |

**Exemplo**: aumento de 10% e depois 20%: `1,10*1,20=1,32` (+32%).

---

## 10. Probabilidade e Contagem (noções)

### Contagem
- **Princípio multiplicativo**: etapas independentes -> multiplicar.
- **Permutação**: `P_n = n!`
- **Arranjo**: `A_{n,p}=n!/(n-p)!` (ordem importa).
- **Combinação**: `C_{n,p}=n!/[p!(n-p)!]` (ordem não importa).

### Probabilidade
- `P(A)=casos favoráveis / casos possíveis` (espaço equiprovável).
- `0 <= P(A) <= 1`.
- `P(A ∪ B)=P(A)+P(B)-P(A∩B)`.
- Complementar: `P(A^c)=1-P(A)`.
- Eventos independentes: `P(A∩B)=P(A)*P(B)`.

---

## 11. Lógica de Situações (Verdades e Mentiras)

Método:
1. Identifique o tipo de cada pessoa (sempre diz verdade / sempre mente / alterna).
2. Monte hipóteses.
3. Teste consistência com todas as falas.
4. Elimine hipóteses contraditórias.

Dica: comece pela fala que gera restrição mais forte.

---

## 12. Raciocínio Matemático em Problemas

- **Trabalho/torneiras**: some taxas (`1/T = 1/t1 + 1/t2`).
- **Velocidade média**: total percorrido / total de tempo (não média simples quando tempos/distâncias diferentes).
- **MDC/MMC**: MDC para dividir em partes iguais máximas; MMC para encontros periódicos.
- **Equações**: traduza texto com cuidado; defina variável.

---

## 13. Pegadinhas Comuns em Prova

1. **Negar p→q como ¬p→¬q**: errado. Correto: `p ∧ ¬q`.
2. **Confundir recíproca com equivalente**: `p→q` não equivale a `q→p`.
3. **"Haviam" em lógica verbal?** Não é lógica, mas provas misturam; cuidado com português.
4. **"Algum" = "apenas um"**: errado; é pelo menos um.
5. **Somar porcentagens sucessivas**: 10%+20% não é 30% sobre base inicial em dois passos.
6. **Usar arranjo quando é combinação**: verifique se ordem importa.
7. **Probabilidade sem espaço equiprovável**: não usar casos favoráveis/possíveis diretamente.
8. **Validar argumento pelo conteúdo**: validade é formal.
9. **Negação de "todo"**: é "algum... não", nunca "nenhum".
10. **Conjunto universo ignorado**: erros em complementares e totais.

---

## 14. Resumo Relâmpago

- **V→F** é o único caso falso da condicional.
- **Negação da condicional**: mantém e nega (`p ∧ ¬q`).
- **Contrapositiva**: `p→q ≡ ¬q→¬p`.
- **De Morgan**: troca ∧/∨ e nega partes.
- **Todo/Algum**: negação inverte quantificador e nega predicado.
- **Conjuntos**: interseção primeiro no Venn.
- **Porcentagem sucessiva**: multiplique fatores.
- **Ordem importa?** Arranjo/permutação; não importa? Combinação.
- **Argumento válido**: impossível premissas V e conclusão F.
- **Sempre** teste alternativas com contraexemplo.
