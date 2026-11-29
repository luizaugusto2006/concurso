# 🧠 RACIOCÍNIO LÓGICO — RESUMO COMPLETO

---

## 1. PROPOSIÇÕES (LÓGICA PROPOSICIONAL)

### 1.1 O que é proposição
Enunciado **verdadeiro ou falso** (não pode ser pergunta, ordem ou exclamação).
- "O céu é azul" → proposição (V).
- "Como você está?" → NÃO é proposição.
- "Feche a porta!" → NÃO é proposição.

### 1.2 Conectivos lógicos
| Símbolo | Nome | Tradução | Verdade |
|---------|------|----------|---------|
| **~p** | Negação | não p | inverte |
| **p ∧ q** | Conjunção | p **e** q | só V se ambos V |
| **p ∨ q** | Disjunção | p **ou** q | só F se ambos F |
| **p → q** | Condicional | se p, então q | F **só** quando p=V e q=F |
| **p ↔ q** | Bicondicional | p **se, e somente se** q | V quando têm a mesma verdade |

### 1.3 Tabela-verdade essencial

**Conjunção (e):**
| p | q | p∧q |
|---|---|-----|
| V | V | V |
| V | F | F |
| F | V | F |
| F | F | F |

**Disjunção (ou):**
| p | q | p∨q |
|---|---|-----|
| V | V | V |
| V | F | V |
| F | V | V |
| F | F | F |

**Condicional (se...então):**
| p | q | p→q |
|---|---|-----|
| V | V | V |
| V | F | **F** |
| F | V | V |
| F | F | V |

**REGRA DE OURO da condicional:** a única situação em que "se p, então q" é **falsa** é quando a **hipótese é verdadeira e a conclusão é falsa**. Em todos os outros casos, é verdadeira (mesmo que pareça estranho!).

### 1.4 Equivalências importantes
- `p → q` ≡ `~p ∨ q`
- `p → q` ≡ `~q → ~p` (contrapositiva — muito usada!)
- `~(p ∧ q)` ≡ `~p ∨ ~q` (De Morgan)
- `~(p ∨ q)` ≡ `~p ∧ ~q` (De Morgan)

**De Morgan (decorar):**
- Negação de "p **e** q" → "**não** p **ou** **não** q"
- Negação de "p **ou** q" → "**não** p **e** **não** q"

---

## 2. ARGUMENTOS

### 2.1 Argumento dedutivo
A conclusão decorre necessariamente das premissas.

### 2.2 Argumento indutivo
A conclusão é provável, mas não certa (generalização).

### 2.3 Argumento por analogia
Baseia-se em semelhanças entre casos.

### 2.4 Silogismos (os mais cobrados)

**Silogismo categórico:**
```
Todo A é B
Todo B é C
Logo, todo A é C
```
Ex.: Todo soldado é policial. Todo policial é servidor público. Logo, todo soldado é servidor público.

**Silogismo condicional (cadeia):**
```
Se p → q
Se q → r
Logo, p → r
```
Ex.: Se chove, molha. Se molha, pega chuva. Se chove, pega chuva.

**Modus ponens (afirmação da hipótese):**
```
Se p, então q
p é verdadeiro
Logo, q é verdadeiro
```

**Modus tollens (negação da conclusão):**
```
Se p, então q
q é falso (não q)
Logo, p é falso (não p)
```
Ex.: Se estuda, passa. Não passou. Logo, não estudou.

### 2.5 Argumentos INVÁLIDOS (pegadinhas!)

**Afirmar a consequente (ERRADO):**
```
Se p, então q
q é verdadeiro
??? p é verdadeiro  ← NÃO SE SEGUE!
```
Ex.: "Se chove, molha. Molhou. Logo, choveu." — **NÃO!** Pode ter sido mangueira.

**Negar a hipótese (ERRADO):**
```
Se p, então q
p é falso
??? q é falso  ← NÃO SE SEGUE!
```
Ex.: "Se estuda, passa. Não estudou. Logo, não passou." — **NÃO!** Pode ter passado por sorte.

### 2.6 Falácias comuns
- **Ad hominem:** atacar a pessoa em vez do argumento.
- **Apelo à autoridade:** "porque o doutor falou".
- **Espantalho:** distorcer o argumento do outro para atacá-lo.
- **Falsa dicotomia:** apresentar apenas duas opções quando há mais.
- **Generalização apressada:** concluir a partir de poucos casos.
- **Círculo vicioso:** usar a conclusão como premissa.

---

## 3. NEGANDO ENUNCIADOS (muito cobrado!)

**Regras para negar frases:**

| Enunciado | Negação |
|-----------|---------|
| "p **e** q" | "não p **ou** não q" |
| "p **ou** q" | "não p **e** não q" |
| "**Todos** são X" | "**Pelo menos um** não é X" |
| "**Ninguém** é X" | "**Pelo menos um** é X" |
| "Alguns são X" | "**Nenhum** é X" (nenhum é... / todos não são) |
| "Se p, então q" | "p **e** não q" |

**Exemplos:**
- Negar: "João e Maria são soldados" → "João **ou** Maria **não** são soldados."
- Negar: "Todo aluno estuda" → "Pelo menos um aluno **não** estuda."
- Negar: "Alguns aprovados são mulheres" → "Nenhum aprovado é mulher."
- Negar: "Se chove, alago" → "Chove **e** não alago."

---

## 4. PROBLEMAS DE VERDADE (quem mente?)

### Método:
1. Monte a tabela de possibilidades.
2. Use a contradição: se um fala a verdade e o outro mente, procure a situação impossível.
3. **Um está falando a verdade, outro mentindo:**
   - Se A diz "B mente": se A fala a verdade, B mente ✓; se A mente, B fala a verdade → contradição? Depende do contexto.
   - **Truque:** um só pode dizer a verdade se o outro realmente mente.

**Exemplo clássico:**
A: "B é mentiroso." B: "Nós dois mentimos."
- Se A fala a verdade → B mente → "nós dois mentimos" é falso → pelo menos um fala a verdade ✓ consistente? Se A fala a verdade e B mente, a frase de B ("nós dois mentimos") é falsa porque A não mentiu → consistente. Mas espera: B diz que os dois mentem; se B mente, então não é verdade que os dois mentem → pelo menos um fala a verdade → A fala a verdade ✓.
- Se A mente → B fala a verdade → "nós dois mentimos" verdadeiro → A e B mentem → mas B falaria a verdade → contradição.
- Logo: **A fala a verdade, B mente.**

---

## 5. CONJUNTOS

### 5.1 Notação
- **U** = conjunto universo
- **A ∪ B** = união (em A **ou** em B, ou nos dois)
- **A ∩ B** = interseção (em A **e** em B)
- **A'** = complementar (fora de A)
- **n(A)** = número de elementos de A

### 5.2 Princípio da inclusão-exclusão (dois conjuntos)
```
n(A ∪ B) = n(A) + n(B) − n(A ∩ B)
```

**Exemplo:** 30 pessoas: 18 tomam café, 15 tomam leite, 8 tomam ambos.
- Café **ou** leite: 18 + 15 − 8 = **25**
- Nem café nem leite: 30 − 25 = **5**

### 5.3 Três conjuntos
```
n(A∪B∪C) = nA + nB + nC − nAB − nAC − nBC + nABC
```

---

## 6. ANÁLISE COMBINATÓRIA (noções básicas)

### 6.1 Princípio multiplicativo
Se uma escolha tem **m** opções e outra **n** opções → total = **m × n**.
Ex.: 3 camisas × 4 calças = 12 combinações.

### 6.2 Permutação (ordem importa!)
- **n elementos:** `P(n) = n!` (fatorial)
- 4 pessoas em fila: 4! = 24
- **n elementos tomando p:** `P(n,p) = n!/(n−p)!`
- 5 pessoas, escolher 3 com ordem: 5!/2! = 60

### 6.3 Arranjo (ordem importa, sem repetição)
`A(n,p) = n!/(n−p)!` (igual à permutação parcial)

### 6.4 Combinação (ordem NÃO importa)
`C(n,p) = n! / [p! × (n−p)!]`

**Exemplo:** Comissão de 3 pessoas entre 8: `C(8,3) = 8!/(3!×5!) = (8×7×6)/(3×2×1) = 56`

### 6.5 Fatorial
- 0! = 1 (por definição)
- 5! = 5×4×3×2×1 = 120

---

## 7. PROBLEMAS DE LÓGICA (raciocínio)

### 7.1 Método: liste e elimine
Monte uma tabela de verdade/impossibilidade e vá cortando.

**Exemplo:** "Maria, João e Pedro são médico, advogado e engenheiro (um cada). Maria não é médico. João não é advogado nem médico. Quem é o quê?"
- João não é advogado nem médico → João é **engenheiro**.
- Maria não é médico → Maria é **advogado** (pois engenheiro é de João).
- Pedro é **médico**.

### 7.2 Enunciados com "apenas", "todos", "alguns"
- **"Apenas um"** = exatamente um.
- **"Todos... exceto"** = o excepo é a única negativa.
- **"Ao menos um"** = 1 ou mais.

### 7.3 Idade, ordem, posição
- Use ineqquações ou ordene passo a passo.
- "A é mais velho que B; C é mais novo que B" → A > B > C.

---

## 8. EQUAÇÕES DO 1º E 2º GRAU

### 8.1 1º grau: ax + b = 0
`x = −b/a`

**Ex.:** 2x + 6 = 0 → x = −3

### 8.2 2º grau: ax² + bx + c = 0
```
x = [−b ± √(b² − 4ac)] / 2a
```
**Discriminante (Δ):**
- Δ > 0 → duas raízes reais distintas
- Δ = 0 → uma raiz (duas iguais)
- Δ < 0 → sem raiz real

**Ex.:** x² − 5x + 6 = 0 → Δ = 25 − 24 = 1
x = (5 ± 1)/2 → x = 3 ou x = 2

### 8.3 Soma e produto das raízes (Vieta)
- Soma: `x₁ + x₂ = −b/a`
- Produto: `x₁ × x₂ = c/a`

---

## 9. PORTE DE VERDADE EM ENUNCIADOS (resumo visual)

| Enunciado | Quando é FALSO? |
|-----------|-----------------|
| p **e** q | se pelo menos um é F |
| p **ou** q | só se ambos são F |
| **se** p, **então** q | só se p=V e q=F |
| p **se e somente se** q | quando um é V e outro F |

---

## 📌 DICAS DE OURO
1. Condicional: **nunca** conclua "p é falso logo q é falso" (negar hipótese) nem "q é verdadeiro logo p é verdadeiro" (afirmar consequente).
2. Negação de "todos" = "pelo menos um não".
3. Negação de "e" vira "ou" com negações.
4. Conjuntos: desenhe o diagrama de Venn.
5. Combinatória: **ordem importa?** → permuta/arranjo. **Não importa?** → combinação.
