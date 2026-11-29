# Raciocínio Lógico — Exercícios Resolvidos (PF)

## Questão 1 — Tabela-verdade / Condicional
Se p é verdadeira e q é falsa, o valor lógico de `(p → q) ∨ (¬p ∧ q)` é:
A) Verdadeiro  
B) Falso  
C) Indeterminado  
D) Tautológico  
E) Contraditório

**Gabarito: B**  
**Comentário:** `p→q` com V→F é F. `¬p` é F, então `¬p∧q` é F. Logo `F ∨ F = F`.

---

## Questão 2 — Negação
A negação de "Se o suspeito fugiu, então a operação foi comprometida" é:
A) Se o suspeito não fugiu, então a operação não foi comprometida.  
B) Se a operação não foi comprometida, então o suspeito não fugiu.  
C) O suspeito fugiu e a operação não foi comprometida.  
D) O suspeito não fugiu ou a operação foi comprometida.  
E) O suspeito fugiu ou a operação não foi comprometida.

**Gabarito: C**  
**Comentário:** Negação de `p→q` é `p ∧ ¬q`: mantém antecedente e nega consequente.

---

## Questão 3 — Equivalência
A proposição "Se há indícios, então há investigação" é logicamente equivalente a:
A) Se há investigação, então há indícios.  
B) Se não há indícios, então não há investigação.  
C) Se não há investigação, então não há indícios.  
D) Há indícios e não há investigação.  
E) Não há indícios e há investigação.

**Gabarito: C**  
**Comentário:** Contrapositiva: `p→q ≡ ¬q→¬p`. "Não há investigação -> não há indícios" mantém o valor lógico.

---

## Questão 4 — Quantificadores
A negação de "Todo servidor cumpriu o prazo" é:
A) Nenhum servidor cumpriu o prazo.  
B) Todo servidor não cumpriu o prazo.  
C) Algum servidor não cumpriu o prazo.  
D) Algum servidor cumpriu o prazo.  
E) Nenhum servidor deixou de cumprir o prazo.

**Gabarito: C**  
**Comentário:** Negação de universal afirmativa: `¬(∀x P(x)) = ∃x ¬P(x)`. Basta um contraexemplo.

---

## Questão 5 — Argumentação
Premissas: "Se chove, a operação é adiada. A operação não foi adiada." Conclusão: "Não choveu."
A) Argumento inválido (negar antecedente).  
B) Argumento inválido (afirmar consequente).  
C) Argumento válido (Modus Ponens).  
D) Argumento válido (Modus Tollens).  
E) Argumento válido (silogismo disjuntivo).

**Gabarito: D**  
**Comentário:** Forma `p→q, ¬q ⊢ ¬p`, Modus Tollens, válida.

---

## Questão 6 — Conjuntos
Em um grupo de 100 servidores, 60 falam inglês, 45 falam espanhol e 25 falam ambos. Quantos não falam nenhum dos dois?
A) 10  
B) 15  
C) 20  
D) 25  
E) 30

**Gabarito: C**  
**Comentário:** `n(I∪E)=60+45-25=80`. Fora da união: `100-80=20`.

---

## Questão 7 — Porcentagem Sucessiva
Um equipamento sofreu aumento de 20% e, depois, desconto de 10%. A variação total foi:
A) +10%  
B) +8%  
C) +12%  
D) -8%  
E) 0%

**Gabarito: B**  
**Comentário:** Fator: `1,20 * 0,90 = 1,08`. Aumento de 8%.

---

## Questão 8 — Probabilidade
Em uma urna com 5 bolas vermelhas e 3 azuis, retira-se uma bola ao acaso. Qual a probabilidade de ser azul?
A) 3/5  
B) 5/8  
C) 3/8  
D) 1/3  
E) 1/8

**Gabarito: C**  
**Comentário:** Casos favoráveis 3, possíveis 8. `P = 3/8`.

---

## Questão 9 — Contagem
De quantas formas distintas 4 agentes podem ocupar 4 funções diferentes, um em cada função?
A) 4  
B) 8  
C) 16  
D) 24  
E) 64

**Gabarito: D**  
**Comentário:** Permutação de 4: `4! = 24`.

---

## Questão 10 — Sequência Lógica
A sequência 2, 6, 12, 20, 30, ... segue um padrão. O próximo termo é:
A) 40  
B) 42  
C) 44  
D) 48  
E) 56

**Gabarito: B**  
**Comentário:** Diferenças: +4, +6, +8, +10... próxima +12. `30+12=42`. Também equivale a `n(n+1)`.
