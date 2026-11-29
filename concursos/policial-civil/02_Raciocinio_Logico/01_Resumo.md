# 🧠 Raciocínio Lógico — Resumo Completo

> Material para concursos da Polícia Civil (nível médio/superior).  
> Foco: lógica proposicional, argumentos, conjuntos, sequências, porcentagem e problemas.

---

## 1. Proposições e Conectivos

### 1.1 Proposição
Proposição é uma sentença declarativa que pode ser classificada como **verdadeira (V)** ou **falsa (F)**.

| É proposição | Não é proposição |
|---|---|
| “A prova foi anulada.” | “Estude agora!” (ordem) |
| “2 + 2 = 4.” | “Que horas são?” (pergunta) |
| “Todo policial é servidor.” | “x + 1 = 5” (aberta, sem valor definido) |

### 1.2 Princípios básicos
- **Identidade:** uma proposição é o que é.
- **Não contradição:** não pode ser V e F ao mesmo tempo.
- **Terceiro excluído:** ou é V ou é F, sem terceira opção.

### 1.3 Conectivos lógicos
| Conectivo | Símbolo | Leitura | Verdadeiro quando |
|---|---|---:|---|
| Negação | ~ ¬ | não p | inverte valor de p |
| Conjunção | ∧ | p e q | ambos V |
| Disjunção inclusiva | ∨ | p ou q | pelo menos um V |
| Disjunção exclusiva | ⊻ | ou p ou q | apenas um V |
| Condicional | → | se p então q | falso só em V→F |
| Bicondicional | ↔ | p se e somente se q | valores iguais |

### 1.4 Tabela-verdade essencial
| p | q | p∧q | p∨q | p⊻q | p→q | p↔q |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| V | V | V | V | F | V | V |
| V | F | F | V | V | F | F |
| F | V | F | V | V | V | F |
| F | F | F | F | F | V | V |

**Pegadinha:** condicional só é falsa quando antecedente é V e consequente é F.

---

## 2. Negação, Equivalências e Leis de De Morgan

### 2.1 Negações importantes
| Proposição | Negação |
|---|---|
| p e q | ~p ou ~q |
| p ou q | ~p e ~q |
| Se p então q | p e ~q |
| p se e somente se q | (p e ~q) ou (~p e q) |
| Todo A é B | Algum A não é B |
| Algum A é B | Nenhum A é B |
| Nenhum A é B | Algum A é B |

### 2.2 Equivalências da condicional
- **Contrapositiva:** `p → q ≡ ~q → ~p` (sempre equivalente).
- **Disjunção:** `p → q ≡ ~p ∨ q`.
- **Negação:** `~(p → q) ≡ p ∧ ~q`.

### 2.3 Quantificadores
| Quantificador | Símbolo | Exemplo | Negação |
|---|---:|---|---|
| Universal | ∀ | Todo suspeito tem direito à defesa | Existe suspeito que não tem... |
| Existencial | ∃ | Algum caso foi arquivado | Nenhum caso foi arquivado |
| Nenhum | — | Nenhuma prova foi colhida | Alguma prova foi colhida |

---

## 3. Argumentos, Validade e Inferência

### 3.1 Argumento válido
Um argumento é válido quando, assumindo premissas verdadeiras, a conclusão **não pode** ser falsa. Validade não depende de conteúdo ser real, mas da forma lógica.

### 3.2 Formas clássicas
| Nome | Forma | Exemplo |
|---|---|---|
| Modus Ponens | p→q, p ⊢ q | Se chove, molha. Choveu. Logo, molhou. |
| Modus Tollens | p→q, ~q ⊢ ~p | Se chove, molha. Não molhou. Logo, não choveu. |
| Silogismo hipotético | p→q, q→r ⊢ p→r | Cadeia de condicionais |
| Silogismo disjuntivo | p∨q, ~p ⊢ q | Um ou outro; exclui um |

### 3.3 Falácias comuns
- **Afirmar o consequente:** p→q, q ⊢ p (inválido).
- **Negar o antecedente:** p→q, ~p ⊢ ~q (inválido).

---

## 4. Diagramas Lógicos e Conjuntos

### 4.1 Relações entre conjuntos
| Afirmação | Leitura |
|---|---|
| Todo A é B | A está contido em B |
| Nenhum A é B | A e B disjuntos |
| Algum A é B | Interseção não vazia |
| Algum A não é B | Existe elemento em A fora de B |

### 4.2 Operações com conjuntos
| Operação | Símbolo | Ideia |
|---|---:|---|
| União | A ∪ B | elementos em A ou B |
| Interseção | A ∩ B | elementos em A e B |
| Diferença | A − B | em A, mas não em B |
| Complementar | Aᶜ | fora de A no universo |

**Fórmula:** `n(A∪B)=n(A)+n(B)-n(A∩B)`.

Para três conjuntos:
`n(A∪B∪C)=n(A)+n(B)+n(C)-n(A∩B)-n(A∩C)-n(B∩C)+n(A∩B∩C)`.

---

## 5. Sequências, Padrões e Raciocínio Analítico

### 5.1 Sequências numéricas
Verifique: diferença constante (PA), razão constante (PG), quadrados, cubos, Fibonacci, alternância, soma de dígitos.

| Tipo | Exemplo | Próximo |
|---|---|---|
| PA (+3) | 2,5,8,11 | 14 |
| PG (×2) | 3,6,12,24 | 48 |
| Quadrados | 1,4,9,16 | 25 |
| Fibonacci | 1,1,2,3,5,8 | 13 |
| Alternada | 2,10,4,20,6,40 | 8 |

### 5.2 Sequências alfanuméricas
Converta letras em posições (A=1...Z=26) e busque padrão numérico paralelo.

### 5.3 Problemas de associação
Use tabela de dupla entrada: pessoas × atributos. Marque “sim/não” e elimine possibilidades.

---

## 6. Matemática Básica Aplicada

### 6.1 Porcentagem
- `x% de V = (x/100)*V`.
- Aumento de p%: multiplicar por `(1+p/100)`.
- Desconto de p%: multiplicar por `(1-p/100)`.
- Aumentos sucessivos não se somam diretamente: `1,20*1,10=1,32` (+32%).

### 6.2 Razão, proporção e regra de três
- **Razão:** a/b.
- **Proporção:** a/b=c/d.
- **Direta:** grandezas crescem juntas.
- **Inversa:** uma cresce, outra diminui.

### 6.3 Média, frações e equações
| Tema | Fórmula/ideia |
|---|---|
| Média simples | soma/n |
| Média ponderada | Σ(peso*valor)/Σpesos |
| Fração de quantidade | (parte/total)*valor |
| Equação 1º grau | isolar incógnita |

---

## 7. Análise Combinatória e Probabilidade (noções)

### 7.1 Contagem
| Técnica | Quando usar | Fórmula |
|---|---|---|
| Princípio multiplicativo | etapas sucessivas | n1*n2*... |
| Permutação | ordenar todos | n! |
| Arranjo | ordem importa, escolhe p | n!/(n-p)! |
| Combinação | ordem não importa | n!/[p!(n-p)!] |

### 7.2 Probabilidade
`P(A)=casos favoráveis/casos possíveis`, com espaço equiprovável.

- Complementar: `P(não A)=1-P(A)`.
- União: `P(A∪B)=P(A)+P(B)-P(A∩B)`.
- Eventos independentes: `P(A∩B)=P(A)*P(B)`.

---

## 8. Verdades, Mentiras e Restrições

### 8.1 Método
1. Identifique o que cada pessoa diz.
2. Assuma uma hipótese (“A fala verdade”).
3. Teste consistência com as regras.
4. Se houver contradição, descarte hipótese.

### 8.2 Exemplo típico
“Se João diz que Pedro mente e Pedro diz que João mente”, não podem ambos falar verdade; analise as combinações possíveis.

---

## 9. Tabelas, Gráficos e Interpretação de Dados

- Leia título, eixos, legenda e unidade.
- Cuidado com base de cálculo: percentual sobre total diferente.
- Verifique se gráfico mostra valor absoluto ou percentual.
- Em tabelas, confira soma, média e comparação entre períodos.

| Erro comum | Como evitar |
|---|---|
| Somar percentuais de bases diferentes | Recalcular sobre base comum |
| Confundir crescimento percentual com pontos percentuais | 10% para 12% = +2 p.p., não +2% |
| Ler valor errado no eixo | Conferir escala |

---

## 10. Pegadinhas Comuns

- Condicional `p→q`: só é falsa em `V→F`.
- “Todo A é B” não implica “Todo B é A”.
- Negação de “todo” é “algum não”, não “nenhum”.
- “Ou” em prova geralmente é inclusivo, salvo indicação de exclusividade.
- Em conjuntos, não conte interseção duas vezes.
- Aumento seguido de desconto igual não volta ao valor original: 100 → +20% = 120 → -20% = 96.
- Validade lógica ≠ verdade factual.

---

## 11. Resumo Relâmpago

- Condicional: falsa só em `V→F`; contrapositiva é equivalente.
- De Morgan: negue conectivo e negue componentes.
- `Todo A é B` → negue com `Algum A não é B`.
- Conjuntos: use `n(A∪B)=n(A)+n(B)-n(A∩B)`.
- Porcentagem sucessiva: multiplique fatores.
- Probabilidade: favoráveis/possíveis; complementar ajuda muito.
- Em argumentos, teste forma, não opinião.
- Em sequências, procure padrão simples antes do complexo.

---

## 12. Checklist Final

- [ ] Domino tabela-verdade dos conectivos.
- [ ] Sei negar proposições compostas e quantificadas.
- [ ] Reconheço Modus Ponens e Modus Tollens.
- [ ] Resolvo problemas com 2 e 3 conjuntos.
- [ ] Calculo porcentagens e variações sucessivas.
- [ ] Diferencio arranjo, permutação e combinação.
- [ ] Interpreto tabelas e gráficos com atenção à base.
