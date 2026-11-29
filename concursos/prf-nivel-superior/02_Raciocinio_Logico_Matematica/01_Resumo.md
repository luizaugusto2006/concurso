# 🧮 Raciocínio Lógico-Matemático — Resumo Completo (PRF)

> Foco: lógica proposicional, argumentação, conjuntos, porcentagem, regra de três, estatística básica e problemas matemáticos aplicados.

---

## 1. Lógica Proposicional

### 1.1 Proposições e conectivos
| Conectivo | Símbolo | Leitura | Verdadeiro quando |
|-----------|---------|---------|-------------------|
| Negação | ~ ou ¬ | não p | p é falso |
| Conjunção | ∧ | p e q | ambos verdadeiros |
| Disjunção inclusiva | ∨ | p ou q | ao menos um verdadeiro |
| Disjunção exclusiva | ⊻ | ou p ou q | exatamente um verdadeiro |
| Condicional | → | se p então q | falsa só em V→F |
| Bicondicional | ↔ | p se e somente se q | valores iguais |

### 1.2 Tabela-verdade essencial
| p | q | p∧q | p∨q | p→q | p↔q |
|---|---|-----|-----|-----|-----|
| V | V | V | V | V | V |
| V | F | F | V | F | F |
| F | V | F | V | V | F |
| F | F | F | F | V | V |

### 1.3 Equivalências importantes
| Forma | Equivalente |
|------|-------------|
| p → q | ~q → ~p (contrapositiva) |
| p → q | ~p ∨ q |
| ~(p ∧ q) | ~p ∨ ~q (De Morgan) |
| ~(p ∨ q) | ~p ∧ ~q (De Morgan) |
| ~(p → q) | p ∧ ~q |

### 1.4 Negação de proposições
- Negação de "todo": "existe pelo menos um que não".
- Negação de "algum": "nenhum".
- Negação de "nenhum": "algum".
- Ex.: Negação de "Se chove, então a pista fica escorregadia" = "Chove e a pista não fica escorregadia".

---

## 2. Argumentação e Validade

- **Argumento válido:** se premissas verdadeiras, conclusão necessariamente verdadeira.
- **Argumento inválido:** premissas podem ser verdadeiras e conclusão falsa.
- **Silogismo:** duas premissas e uma conclusão.
- **Modus ponens:** p→q, p ⊢ q.
- **Modus tollens:** p→q, ~q ⊢ ~p.
- **Falácia da afirmação do consequente:** p→q, q ⊢ p (inválido).
- **Falácia da negação do antecedente:** p→q, ~p ⊢ ~q (inválido).

### 2.1 Quantificadores
| Quantificador | Forma | Negação |
|---------------|-------|---------|
| Universal afirmativo | Todo A é B | Algum A não é B |
| Universal negativo | Nenhum A é B | Algum A é B |
| Particular afirmativo | Algum A é B | Nenhum A é B |
| Particular negativo | Algum A não é B | Todo A é B |

---

## 3. Conjuntos

### 3.1 Operações
| Operação | Símbolo | Ideia |
|----------|---------|-------|
| União | A ∪ B | elementos em A ou B |
| Interseção | A ∩ B | elementos em A e B |
| Diferença | A - B | em A, mas não em B |
| Complementar | Aᶜ | não pertence a A |

**Fórmula:** n(A∪B)=n(A)+n(B)-n(A∩B).  
Para três conjuntos: n(A∪B∪C)=n(A)+n(B)+n(C)-n(A∩B)-n(A∩C)-n(B∩C)+n(A∩B∩C).

### 3.2 Problemas de pesquisa
- Monte diagrama de Venn começando pela interseção maior.
- Some regiões sem duplicar.
- Confira se o total bate com o universo.

---

## 4. Aritmética e Matemática Básica

### 4.1 Razão, proporção e regra de três
- **Razão:** a/b.
- **Proporção:** a/b = c/d => ad = bc.
- **Regra de três simples direta:** grandezas crescem juntas.
- **Regra de três simples inversa:** uma cresce, outra diminui.
- **Regra de três composta:** compare cada grandeza com a incógnita, mantendo as demais constantes.

### 4.2 Porcentagem
| Situação | Cálculo |
|----------|---------|
| x% de V | V * x/100 |
| Aumento de p% | V * (1 + p/100) |
| Desconto de p% | V * (1 - p/100) |
| Aumentos sucessivos | multiplicar fatores |
| Variação percentual | (final-inicial)/inicial * 100% |

**Atenção:** aumento de 20% e desconto de 20% não voltam ao valor original: 100 -> 120 -> 96.

### 4.3 Juros simples
- J = C * i * t
- M = C + J = C(1 + i*t)
- Taxa e tempo devem estar na mesma unidade.

---

## 5. Equações, Funções e Gráficos

### 5.1 Equação do 1º grau
ax + b = 0 => x = -b/a, com a ≠ 0.  
Aplicações: problemas de saldo, distância, custo, repartição.

### 5.2 Sistemas lineares
- **Substituição:** isola uma variável.
- **Adição:** elimina uma variável.
- Verifique a solução nas duas equações.

### 5.3 Função afim
f(x)=ax+b.  
- a>0: crescente; a<0: decrescente.
- Raiz: x=-b/a.
- b: intercepto no eixo y.

### 5.4 Leitura de gráficos e tabelas
- Observe eixos, unidades, escala e legenda.
- Calcule variação absoluta e relativa.
- Cuidado com médias e totais escondidos.

---

## 6. Geometria e Medidas

| Figura | Área/Perímetro/Volume |
|--------|-----------------------|
| Retângulo | A = b*h; P=2(b+h) |
| Triângulo | A = b*h/2 |
| Círculo | A = πr²; C=2πr |
| Paralelepípedo | V = a*b*c |
| Cilindro | V = πr²h |

### 6.1 Unidades
- Comprimento: km, m, cm, mm.
- Área: m², cm² (fator 100 por passo).
- Volume: m³, L (1 m³ = 1000 L; 1 dm³ = 1 L).
- Tempo: 1 h = 60 min = 3600 s.
- Velocidade: v = d/t; conversão m/s x 3,6 = km/h.

---

## 7. Estatística Básica

| Medida | Definição | Observação |
|--------|-----------|------------|
| Média | soma/n | sensível a extremos |
| Mediana | valor central | ordene os dados |
| Moda | mais frequente | pode ter mais de uma |
| Amplitude | máximo - mínimo | medida simples de dispersão |

### 7.1 Probabilidade
P(A)=casos favoráveis/casos possíveis, em espaço equiprovável.  
- 0 ≤ P(A) ≤ 1.
- P(Aᶜ)=1-P(A).
- Eventos mutuamente exclusivos: P(A∪B)=P(A)+P(B).
- Eventos independentes: P(A∩B)=P(A)*P(B).

---

## 8. Raciocínio Sequencial e Problemas

### 8.1 Sequências
- **Aritmética (PA):** diferença constante. a_n=a1+(n-1)r.
- **Geométrica (PG):** razão constante. a_n=a1*q^(n-1).
- Verifique padrão: soma, subtração, multiplicação, alternância, posições.

### 8.2 Verdades e mentiras
- Assuma uma hipótese e teste consistência.
- Se gerar contradição, descarte.
- Em questões "somente um mente/diz verdade", teste casos.

### 8.3 Contagem básica
- **Princípio multiplicativo:** etapas independentes multiplicam.
- **Princípio aditivo:** opções mutuamente exclusivas somam.
- **Permutação simples:** n!
- **Combinação:** C(n,k)=n!/[k!(n-k)!], quando ordem não importa.

---

## 9. Matemática Aplicada à PRF

| Situação | Modelo |
|----------|--------|
| Tempo de deslocamento | d = v*t |
| Alcance/frenagem (noções) | interpretar gráficos/tabelas e proporcionalidade |
| Multas e índices | porcentagem e variação |
| Efetivo e escala | razão, proporção, divisão proporcional |
| Ocorrências | média, taxa, tabela, probabilidade |

**Exemplo:** viatura a 90 km/h por 2 h percorre 180 km. Em m/s: 90/3,6 = 25 m/s.

---

## ⚠️ Pegadinhas Comuns

1. **Condicional:** p→q só é falsa em V→F; "se" não indica causa.
2. **Negação de "todo":** é "algum... não", não "nenhum".
3. **Porcentagem sucessiva:** não soma percentuais diretamente.
4. **Regra de três inversa:** inverter a grandeza errada é erro clássico.
5. **Haver/fazer impessoais:** aparecem em enunciados de lógica verbal; cuidado com concordância.
6. **Média x mediana:** média é puxada por extremos.
7. **Probabilidade:** conferir se eventos são exclusivos ou independentes.
8. **Conjuntos:** somar categorias sem subtrair interseção duplica elementos.
9. **Unidades:** km/h e m/s exigem conversão.
10. **Gráficos:** ler legenda e escala antes de calcular.

---

## ⚡ Resumo Relâmpago

- **Condicional:** falsa só em V→F; equivalente a ~q→~p e ~p∨q.
- **De Morgan:** negue conectivo e negue as partes.
- **Todo/Algum/Nenhum:** domine as negações.
- **Conjuntos:** n(A∪B)=n(A)+n(B)-n(A∩B).
- **Porcentagem:** use fator multiplicativo.
- **Juros simples:** J=C*i*t.
- **Velocidade:** v=d/t; km/h ÷ 3,6 = m/s.
- **Probabilidade:** favoráveis/possíveis; complemento ajuda muito.
- **Estatística:** média, mediana, moda têm usos diferentes.
- **Em prova:** monte tabela, diagrama ou equação antes de chutar.

---

## 📌 Checklist de Revisão

- [ ] Tabelas-verdade e equivalências
- [ ] Negação de proposições e quantificadores
- [ ] Argumentos válidos e falácias
- [ ] Conjuntos e Venn
- [ ] Porcentagem e regra de três
- [ ] Juros simples e equações
- [ ] Gráficos, tabelas e unidades
- [ ] Estatística e probabilidade
- [ ] Sequências e contagem
- [ ] Problemas aplicados
