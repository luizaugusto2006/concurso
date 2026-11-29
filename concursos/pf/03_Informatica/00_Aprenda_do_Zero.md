# Aprenda do Zero: Informática

## 1) O que é e por que cai
Informática em concursos da Polícia Federal avalia se você entende conceitos essenciais de tecnologia usados no trabalho e na proteção de informações. Não é prova de programação avançada: é prova de fundamentos, segurança e uso correto de recursos digitais.

Os temas mais comuns são segurança da informação, redes, sistemas operacionais, banco de dados, nuvem e noções de engenharia de software. A PF cobra muito segurança porque dados, investigações e sistemas precisam ser protegidos contra vazamentos, invasões e indisponibilidade.

**O que a banca espera:** que você saiba diferenciar conceitos, identificar controles de proteção e reconhecer boas práticas no uso de tecnologia.

### Como estudar sem travar
- Estude por temas: segurança, redes, banco de dados, nuvem e software.
- Para cada sigla, anote: nome completo, função e exemplo prático.
- Priorize segurança da informação: é tema frequente e muito aplicável.
- Resolva questões comentando a pegadinha, não só a alternativa correta.

## 2) Conceitos básicos fáceis com analogias
- **Confidencialidade**: como uma carta lacrada; só quem pode abrir lê.
- **Integridade**: como um lacre intacto; o conteúdo não foi alterado.
- **Disponibilidade**: como energia elétrica; precisa estar disponível quando necessário.
- **Autenticidade**: como reconhecer a assinatura de alguém; garante quem é a origem.
- **Firewall**: porteiro do prédio; decide quem entra e quem sai conforme regras.
- **Backup**: cópia da chave de casa; se perder a original, você não fica trancado para sempre.
- **Nuvem**: alugar computador/serviço pela internet, em vez de ter tudo fisicamente na sua sala.
- **Malware**: "praga digital" que causa dano, rouba dados ou sequestra sistemas.

## 3) Passo a passo
1. **Comece pela tríade CID**: confidencialidade, integridade, disponibilidade. Quase tudo em segurança se conecta a isso.
2. **Separe ameaça de controle**: phishing é ameaça; MFA, filtro e treinamento são controles.
3. **Entenda criptografia por função**: simétrica (rápida, mesma chave), assimétrica (par de chaves), hash (resumo, não volta).
4. **Em redes, decore o básico útil**: IP identifica, DNS traduz nome, TCP entrega com confiança, UDP é mais rápido.
5. **Diferencie equipamentos**: switch trabalha com MAC (camada 2, em geral); roteador trabalha com IP (camada 3).
6. **Em banco de dados, lembre ACID**: atomicidade, consistência, isolamento, durabilidade.
7. **Em nuvem, compare IaaS/PaaS/SaaS**: quanto mais "pronto", menos você gerencia; responsabilidade é compartilhada.
8. **Leia pegadinhas com calma**: muitas trocam "hash" por "criptografia", "autenticação" por "autorização" ou "backup" por "sincronização".
9. **Associe cada conceito a um exemplo real**: isso fixa melhor que decorar siglas soltas.

## 4) Exemplos práticos
### Exemplo 1 — Phishing
Você recebe e-mail dizendo "sua conta será bloqueada, clique aqui". O link leva a um site falso.
- **Ameaça**: engenharia social/phishing.
- **Sinais**: urgência, link estranho, pedido de senha, erro de português.
- **Proteção**: desconfiar, verificar remetente, não clicar, usar MFA.

### Exemplo 2 — Backup 3-2-1
Uma delegacia tem arquivos importantes de investigação.
- 3 cópias dos dados.
- 2 mídias diferentes (ex.: servidor e HD externo).
- 1 cópia fora do local ou offline.
- Se houver ransomware, a cópia offline pode salvar a recuperação.

### Exemplo 3 — TCP vs UDP
- **TCP**: baixar um relatório; precisa chegar completo e na ordem.
- **UDP**: chamada de voz/vídeo; perder um pedacinho pode ser melhor que atrasar tudo.
- A escolha depende da necessidade: confiabilidade ou baixa latência.

### Exemplo 4 — SQL e banco de dados
Em um sistema de ocorrências, cada ocorrência tem um número único (chave primária). A tabela de pessoas envolvidas pode apontar para essa ocorrência por chave estrangeira. Isso evita bagunça e mantém a relação entre dados.

### Exemplo 5 — Nuvem e responsabilidade
Uma equipe usa SaaS de e-mail na nuvem. O provedor cuida da infraestrutura do serviço, mas a organização ainda precisa gerenciar senhas, MFA, permissões e cuidado com phishing. Nuvem não elimina responsabilidade do cliente.

## 5) Erros comuns
- **Achar que hash descriptografa**: hash é via de mão única; serve para verificar integridade.
- **Confundir autenticação com autorização**: autenticação confirma quem é; autorização define o que pode fazer.
- **Pensar que HTTPS só criptografa**: ele também ajuda na autenticação do servidor por certificado.
- **Acreditar que nuvem elimina responsabilidade**: existe responsabilidade compartilhada.
- **Trocar IaaS, PaaS, SaaS**: SaaS é software pronto; IaaS dá mais controle da infraestrutura.
- **Ignorar atualização de sistemas**: patch corrige falhas conhecidas e é controle básico.
- **Achar que antivírus resolve tudo**: segurança exige camadas (defesa em profundidade).

## 6) Mini-treino (3 questões com resposta comentada)
### Questão 1
Qual princípio da segurança da informação garante que a informação não foi alterada indevidamente?
A) Confidencialidade  
B) Integridade  
C) Disponibilidade  
D) Legalidade

**Resposta: B.** Integridade trata da exatidão e não alteração indevida. Confidencialidade é sigilo; disponibilidade é acesso quando necessário.

### Questão 2
Sobre backup 3-2-1, é correto afirmar:
A) Basta manter 3 cópias no mesmo disco.  
B) Deve haver 3 cópias, em 2 mídias diferentes, com 1 fora do local/offline.  
C) Backup em nuvem dispensa qualquer outra cópia.  
D) Backup serve apenas para economizar espaço.

**Resposta: B.** A regra 3-2-1 busca proteção contra falhas, acidentes e ataques como ransomware. Cópias no mesmo disco não protegem contra falha física ou criptografia maliciosa.

### Questão 3
Assinale a alternativa correta:
A) TCP é sem conexão e não confiável.  
B) UDP garante entrega ordenada.  
C) DNS traduz nomes em endereços IP.  
D) HTTPS usa porta 80 por padrão.

**Resposta: C.** DNS resolve nomes. TCP é orientado à conexão e confiável; UDP não garante ordem; HTTPS usa normalmente a porta 443.

## 7) Glossário
- **Malware**: software malicioso (vírus, ransomware, spyware etc.).
- **MFA**: autenticação multifator, com mais de uma prova de identidade.
- **Hash**: resumo fixo gerado por função unidirecional.
- **IP**: endereço que identifica dispositivo na rede.
- **DNS**: sistema que traduz nomes de sites em IP.
- **ACID**: propriedades de transação em banco de dados.
- **IaaS/PaaS/SaaS**: modelos de serviço em nuvem.
- **Ransomware**: malware que sequestra dados e exige resgate.
- **VPN**: rede privada virtual, cria túnel seguro de comunicação.
- **Firewall**: controle de tráfego de rede com base em regras.

## 8) Próximo passo
Revise o `01_Resumo.md` e monte um quadro com: sigla, significado, exemplo e pegadinha comum. Depois, pratique questões de segurança e redes, que costumam ter mais peso. Se errar, escreva "qual era a pegadinha" em uma frase para não repetir. Em seguida, avance para questões que misturam nuvem, backup e segurança da informação.

**Checklist de revisão rápida**
- [ ] Sei diferenciar confidencialidade, integridade e disponibilidade?
- [ ] Lembro que hash não descriptografa?
- [ ] Diferenciei autenticação (quem é) de autorização (o que pode)?
- [ ] Revisei portas/protocolos básicos (DNS 53, HTTP 80, HTTPS 443)?
- [ ] Entendi responsabilidade compartilhada na nuvem?
- [ ] Consigo explicar backup 3-2-1 com exemplo?