# Informática — Exercícios Resolvidos (PF)

## Questão 1 — Segurança da Informação
A garantia de que a informação não foi alterada de forma indevida refere-se a:
A) Confidencialidade  
B) Integridade  
C) Disponibilidade  
D) Autenticidade  
E) Legalidade

**Gabarito: B**  
**Comentário:** Integridade é a propriedade de manter a exatidão e completude da informação. Confidencialidade protege contra acesso não autorizado; disponibilidade garante acesso quando necessário.

---

## Questão 2 — Criptografia e Assinatura
Sobre assinatura digital, é correto afirmar:
A) É gerada com a chave pública do remetente.  
B) Garante confidencialidade do conteúdo por si só.  
C) É gerada com a chave privada do remetente e verificada com a chave pública.  
D) É sinônimo de criptografia simétrica.  
E) Dispensa o uso de função hash.

**Gabarito: C**  
**Comentário:** A assinatura digital normalmente envolve hash do documento e cifração desse hash com a chave privada do remetente. A verificação usa a chave pública correspondente.

---

## Questão 3 — Malware
O malware que criptografa dados da vítima e exige pagamento para liberação é:
A) Worm  
B) Spyware  
C) Trojan  
D) Ransomware  
E) Adware

**Gabarito: D**  
**Comentário:** Ransomware sequestra dados/sistemas por criptografia ou bloqueio e cobra resgate. Worm se propaga automaticamente; spyware espiona; trojan se disfarça.

---

## Questão 4 — Redes
Qual protocolo é responsável pela resolução de nomes de domínio em endereços IP?
A) DHCP  
B) DNS  
C) SMTP  
D) SNMP  
E) FTP

**Gabarito: B**  
**Comentário:** DNS (Domain Name System) traduz nomes como www.exemplo.gov.br em endereços IP. DHCP fornece configuração IP automática.

---

## Questão 5 — TCP/UDP
Assinale a alternativa correta:
A) TCP é sem conexão e não confiável.  
B) UDP garante entrega ordenada dos pacotes.  
C) TCP é orientado à conexão e oferece maior confiabilidade.  
D) UDP é indicado quando a confiabilidade é mais importante que a latência.  
E) TCP e UDP operam na camada de rede.

**Gabarito: C**  
**Comentário:** TCP opera na camada de transporte, é orientado à conexão e confiável. UDP também é transporte, mas sem conexão e com menor overhead.

---

## Questão 6 — Banco de Dados
Em transações de banco de dados, a propriedade que garante "tudo ou nada" é:
A) Consistência  
B) Isolamento  
C) Durabilidade  
D) Atomicidade  
E) Normalização

**Gabarito: D**  
**Comentário:** Atomicidade garante que a transação seja executada por completo ou revertida. Durabilidade garante persistência após commit.

---

## Questão 7 — SQL
O comando SQL usado para conceder privilégios a um usuário é:
A) COMMIT  
B) GRANT  
C) INSERT  
D) ALTER  
E) SELECT

**Gabarito: B**  
**Comentário:** GRANT é comando DCL para conceder permissões. REVOKE retira permissões. COMMIT é TCL; INSERT/SELECT são DML; ALTER é DDL.

---

## Questão 8 — Nuvem
No modelo SaaS, o usuário normalmente é responsável por:
A) Gerenciar hypervisor e servidores físicos.  
B) Gerenciar sistema operacional e middleware.  
C) Apenas usar a aplicação e gerenciar seus dados/configurações permitidas.  
D) Instalar patches do kernel do provedor.  
E) Controlar a rede física do datacenter.

**Gabarito: C**  
**Comentário:** No SaaS, o provedor gerencia infraestrutura, plataforma e aplicação; o cliente usa o serviço e gerencia dados e configurações de acesso conforme contrato.

---

## Questão 9 — Engenharia de Software
No Scrum, o artefato que contém a lista priorizada de itens do produto é:
A) Sprint Backlog  
B) Incremento  
C) Product Backlog  
D) Burndown Chart  
E) Kanban Board

**Gabarito: C**  
**Comentário:** O Product Backlog é gerido pelo Product Owner e contém itens priorizados. O Sprint Backlog é o subconjunto selecionado para a sprint.

---

## Questão 10 — Redes/Segurança
Uma boa prática para reduzir o impacto de ransomware é:
A) Desabilitar backups para evitar cópia de malware.  
B) Manter um único backup online permanentemente conectado.  
C) Adotar estratégia de backup 3-2-1 com cópia offline.  
D) Usar somente senha simples para facilitar recuperação.  
E) Permitir privilégios administrativos a todos os usuários.

**Gabarito: C**  
**Comentário:** Backup 3-2-1, com cópia offline/imutável, reduz impacto de ransomware. Também são importantes patching, EDR e menor privilégio.
