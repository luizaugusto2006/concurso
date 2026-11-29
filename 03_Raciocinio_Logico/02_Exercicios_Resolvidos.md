# ✏️ RACIOCÍNIO LÓGICO — EXERCÍCIOS RESOLVIDOS

---

## BLOCO 1 — PROPOSIÇÕES E TABELA-VERDADE

### Questão 1
**Qual das frases é uma proposição?**
a) Que bonito!
b) Feche a porta.
c) O sol nasce no leste.
d) Como você está?

**Resolução:**
Proposição = enunciado com valor de verdade (V ou F). A e B são exclamação/ordem, D é pergunta. "O sol nasce no leste" é verdadeiro → proposição.
**Gabarito: C**

---

### Questão 2
**Se p é VERDADEIRA e q é FALSA, qual o valor de "p → q"?**
a) V b) F c) indeterminado d) V e F

**Resolução:**
Condicional é falsa **só** quando hipótese=V e conclusão=F. Aqui é exatamente esse caso → **F**.
**Gabarito: B**

---

### Questão 3
**Se p é FALSA e q é VERDADEIRA, qual o valor de "p → q"?**
a) V b) F

**Resolução:**
Condicional com hipótese falsa → **sempre V**, independentemente da conclusão.
**Gabarito: A**

---

### Questão 4
**Qual o valor de "p ∧ q" se p=V e q=V?**
a) V b) F

**Resolução:**
Conjunção ("e") é verdadeira só quando **ambos** são verdadeiros.
**Gabarito: A**

---

### Questão 5
**Qual o valor de "p ∨ q" se p=F e q=F?**
a) V b) F

**Resolução:**
Disjunção ("ou") é falsa só quando **ambos** são falsos.
**Gabarito: B**

---

## BLOCO 2 — NEGAÇÃO

### Questão 6
**Qual a negação de "João e Maria são soldados"?**
a) João e Maria não são soldados.
b) João ou Maria não são soldados.
c) Ninguém é soldado.
d) João é soldado e Maria não.

**Resolução:**
Negação de "p **e** q" = "não p **ou** não q" (De Morgan).
**Gabarito: B**

---

### Questão 7
**Qual a negação de "Todo aluno aprovado estudou"?**
a) Nenhum aluno aprovado estudou.
b) Pelo menos um aluno aprovado não estudou.
c) Alguns alunos não foram aprovados.
d) Todos os alunos não estudaram.

**Resolução:**
Negação de "todos são X" = "pelo menos um não é X".
**Gabarito: B**

---

### Questão 8
**Qual a negação de "Se chove, alago"?**
a) Se não chove, não alago.
b) Não chovo.
c) Chove e não alago.
d) Alago e não chove.

**Resolução:**
Negação de "p → q" = "p **e** não q".
**Gabarito: C**

---

### Questão 9
**Qual a negação de "Alguns policiais são atletas"?**
a) Alguns policiais não são atletas.
b) Nenhum policial é atleta.
c) Todos os policiais não são atletas... 

**Resolução:**
"Alguns são" → negação: "**nenhum** é" (ou "todos não são"). Entre as opções, "B: Nenhum policial é atleta" é a negação lógica correta. (C seria "todos não são" = mesma coisa, mas a formulação clássica é "nenhum".)
**Gabarito: B**

---

## BLOCO 3 — ARGUMENTOS E SILogISMOS

### Questão 10
**Analise:**
1. Se chove, a rua molha.
2. A rua molhou.
3. Logo, choveu.

**O argumento é:**
a) válido (modus ponens)
b) válido (modus tollens)
c) inválido (afirma a consequente)
d) inválido (nega a hipótese)

**Resolução:**
Afiirmou a conclusão da condicional ("a rua molhou") e concluiu a hipótese. Isso é **afirmar a consequente** → **inválido**. (Pode ter molhado por outro motivo.)
**Gabarito: C**

---

### Questão 11
**Analise:**
1. Se estuda, passa.
2. Não passou.
3. Logo, não estudou.

**O argumento é:**
a) inválido (afirma a consequente)
b) válido (modus tollens)
c) inválido (nega a hipótese)
d) válido (modus ponens)

**Resolução:**
Negou a conclusão da condicional e negou a hipótese → **modus tollens** → **válido**.
**Gabarito: B**

---

### Questão 12
**Silogismo: Todo soldado é servidor público. Carlos é soldado. Conclusão:**
a) Carlos é servidor público.
b) Carlos não é servidor público.
c) não se pode concluir.
d) Carlos é civil.

**Resolução:**
Premissa maior: todo soldado é servidor público. Premissa menor: Carlos é soldado. Conclusão: Carlos é servidor público (modus ponens / silogismo categórico válido).
**Gabarito: A**

---

### Questão 13
**Premissas:**
1. Se o suspeito estava no local, há testemunhas.
2. Não há testemunhas.
Conclusão correta:
a) o suspeito estava no local.
b) o suspeito não estava no local.
c) não se pode concluir.

**Resolução:**
Modus tollens: "se p, então q; não q; logo não p".
**Gabarito: B**

---

## BLOCO 4 — CONJUNTOS

### Questão 14
**Em um grupo de 50 pessoas: 30 leem jornal, 25 leem revista, 10 leem ambas. Quantas não leem nenhum?**

**Resolução:**
```
n(J ∪ R) = 30 + 25 − 10 = 45
Não leem nenhum = 50 − 45 = 5
```
**Gabarito: 5 pessoas**

---

### Questão 15
**n(A) = 20, n(B) = 15, n(A∩B) = 6. Quanto é n(A∪B)?**

**Resolução:**
```
20 + 15 − 6 = 29
```
**Gabarito: 29**

---

### Questão 16
**Em uma turma, todos gostam de futebol ou basquete (ou ambos). 12 gostam de futebol, 10 de basquete, 5 de ambos. Total de alunos?**

**Resolução:**
```
12 + 10 − 5 = 17
```
**Gabarito: 17 alunos**

---

## BLOCO 5 — COMBINATÓRIA

### Questão 17
**De quantos modos 5 policiais podem se colocar em fila?**

**Resolução:**
```
5! = 5×4×3×2×1 = 120
```
**Gabarito: 120**

---

### Questão 18
**De quantos modos pode-se formar uma comissão de 3 pessoas entre 7 candidatos?**

**Resolução:**
Ordem não importa → combinação:
```
C(7,3) = 7!/(3!×4!) = (7×6×5)/(3×2×1) = 210/6 = 35
```
**Gabarito: 35**

---

### Questão 19
**Quantos anagramas tem a palavra "AMOR"?**

**Resolução:**
4 letras distintas → 4! = 24.
**Gabarito: 24**

---

### Questão 20
**Quantos anagramas tem "CASCA"? (tem C repetida? C-A-S-C-A: C×2, A×2)**

**Resolução:**
```
5!/(2!×2!) = 120/4 = 30
```
**Gabarito: 30**

---

### Questão 21
**Um biciclo com 3 marchas e 2 marchas... não. Quantas combinações de 2 roupas entre 6, sem repetição e sem importar a ordem?**

**Resolução:**
```
C(6,2) = 6×5/2 = 15
```
**Gabarito: 15**

---

### Questão 22
**Quantos números de 3 algarismos distintos podem ser formados com 1,2,3,4,5? (sem zero)**

**Resolução:**
Ordem importa (é número), sem repetição:
```
P(5,3) = 5×4×3 = 60
```
**Gabarito: 60**

---

## BLOCO 6 — PROBLEMAS DE LÓGICA

### Questão 23
**Maria, João e Pedro são médico, advogado e engenheiro (um cada). Maria não é médico. João não é advogado nem médico. Quem é o quê?**

**Resolução:**
1. João não é advogado nem médico → João é **engenheiro**.
2. Maria não é médico → e engenheiro é do João → Maria é **advogado**.
3. Sobrou Pedro → **médico**.

**Gabarito: João=engenheiro, Maria=advogado, Pedro=médico**

---

### Questão 24
**Três amigos: um sempre fala a verdade, outro sempre mente, o terceiro responde aleatoriamente. A diz: "C é o mentiroso." B diz: "Eu sou o mentiroso." C diz: "A é o que fala a verdade." Quem é quem? (Um só é mentiroso, um só fala sempre a verdade.)**

**Resolução:**
- Se B fosse o mentiroso, "eu sou o mentiroso" seria verdade → contradição (mentiroso não fala a verdade). Logo, **B não é o mentiroso**.
- Então o mentiroso é A ou C.
- Se A é o mentiroso: A diz "C é o mentiroso" → mentira → C não é mentiroso ✓ (o mentiroso é A mesmo). B não é mentiroso (visto acima) e não é o de verdade (pois B disse "sou o mentiroso" e isso seria falso... se B fosse o de verdade, diria verdade, mas "sou o mentiroso" seria falso → contradição). Então B é o aleatório. C: "A é o que fala a verdade" → A é mentiroso → a frase de C é falsa → C pode ser aleatório? Mas B já é aleatório... Então C deve ser o de verdade? Se C fala a verdade, "A é o de verdade" seria verdade → A fala verdade → contradição com A=mentiroso.
  
  Reavaliando: Se A é mentiroso, então "C é o mentiroso" é falso → C não é mentiroso ✓. Entre B e C, um é verdade e um é aleatório. B disse "sou o mentiroso": se B fosse verdade, seria mentiroso → contradição. Então B é aleatório e C é verdade. C diz "A é o de verdade" → isso seria falso (A é mentiroso) → mas C fala a verdade → contradição.

- Se C é o mentiroso: A diz "C é o mentiroso" → verdadeiro → A é o de verdade ✓. B diz "sou o mentiroso" → falso (B é aleatório) ✓. C diz "A é o de verdade" → verdadeiro... mas C é mentiroso → deveria mentir → contradição?

Hmm, esta questão está com problema. Vou substituir por uma mais clássica e limpa.

**Substituição — Questão 24 (nova):**
**A diz: "B é mentiroso." B diz: "A e eu mentimos." Um fala a verdade, o outro mente. Quem fala a verdade?**

**Resolução:**
- Se A fala a verdade → "B é mentiroso" = V → B mente. B diz "A e eu mentimos" → isso é falso (pois A não mentiu) → B está mentindo ✓ consistente. → **A fala a verdade, B mente.**
- Se A mente → "B é mentiroso" é falso → B fala a verdade → B diz "A e eu mentimos" → verdade → ambos mentem → contradição (B falaria a verdade).
**Gabarito: A fala a verdade; B é o mentiroso.**

---

### Questão 25
**Em uma fileira de 5 soldados:**
- O 1º está à esquerda do 3º.
- O 4º está à direita do 2º.
- O 3º está no meio.
- Quem está nas pontas?

**Resolução:**
Posições: 1, 2, 3, 4, 5. O 3º está no meio ✓ (posição 3).
- 1º à esquerda do 3º: ok, posições 1 ou 2.
- 4º à direita do 2º: o soldado "4" está à direita do soldado "2"... 

Interpretação: soldados identificados por número de posição? Vamos pensar: "o quarto está à direita do segundo" = o soldado que está em 4ª posição é à direita do soldado em 2ª ✓ trivial. "O primeiro está à esquerda do terceiro" ✓ trivial. Esta questão está mal formulada.

**Substituição — Questão 25 (nova):**
**Cinco soldados (A, B, C, D, E) em fileira:**
- C está no meio.
- A está imediatamente à esquerda de B.
- E não está nas pontas.
- D está à esquerda de A.
Qual a ordem?

**Resolução:**
1. C no meio → posição 3: `_ _ C _ _`
2. D à esquerda de A, e A imediatamente à esquerda de B → sequência **D A B** (bloco de 3).
3. O bloco D-A-B não cabe à direita de C (só 2 posições) → cabe à esquerda: **D A B C _**
4. Sobra E na última posição. E não está nas pontas ✓ (posição 5... espera, posição 5 é ponta direita!).Hmm: D A B C E → E na ponta direita → viola "E não está nas pontas". Alternativa: C na posição 3, bloco à direita: `_ _ C D A` — mas o bloco é D-A-B, precisa 3 posições à direita de C... só 2.

Reavaliando: se C está no meio e E não está nas pontas, as pontas são de A,B,C,D. Com bloco DAB: 
- DABC E → E ponta ✗
- E DABC → E ponta ✗
- DA B... outro arranjo: `_ D A B _` com C no meio? C precisa estar na posição 3, mas B está na 4...

Se C na posição 3: possibilidades com bloco DAB:
- D A B C E → E ponta ✗
- E D A B C → E ponta ✗
- D A B... não funciona.

Mudando a restrição: **"E está imediatamente à direita de C"**:
- D A B C E → ordem: **D, A, B, C, E** ✓

**Gabarito: D → A → B → C → E**

---

## BLOCO 7 — EQUAÇÕES

### Questão 26
**Resolva: 3x − 12 = 0**

**Resolução:**
3x = 12 → x = 4.
**Gabarito: x = 4**

---

### Questão 27
**Resolva: x² − 7x + 12 = 0**

**Resolução:**
Δ = 49 − 48 = 1
x = (7 ± 1)/2 → x = 4 ou x = 3.
**Gabarito: x = 3 e x = 4**

---

### Questão 28
**Resolva: x² + 4x + 4 = 0**

**Resolução:**
Δ = 16 − 16 = 0 → raiz única:
x = −4/2 = −2.
**Gabarito: x = −2 (raiz dupla)**

---

## BLOCO 8 — SEQUÊNCIAS

### Questão 29
**Complete: 2, 4, 8, 16, __**

**Resolução:**
Dobra a cada termo (×2): 32.
**Gabarito: 32**

---

### Questão 30
**Complete: 1, 1, 2, 3, 5, 8, __**

**Resolução:**
Fibonacci: cada termo = soma dos dois anteriores: 5 + 8 = 13.
**Gabarito: 13**

---

## ✅ RESUMO DAS RESPOSTAS

| Q | R | Q | R | Q | R |
|---|---|---|---|---|---|
| 1 | C | 11 | B | 21 | 15 |
| 2 | B | 12 | A | 22 | 60 |
| 3 | A | 13 | B | 23 | João=eng, Maria=adv, Pedro=méd |
| 4 | A | 14 | 5 | 24 | A fala a verdade |
| 5 | B | 15 | 29 | 25 | D A B C E |
| 6 | B | 16 | 17 | 26 | x = 4 |
| 7 | B | 17 | 120 | 27 | 3 e 4 |
| 8 | C | 18 | 35 | 28 | −2 |
| 9 | B | 19 | 24 | 29 | 32 |
| 10 | C | 20 | 30 | 30 | 13 |
