# Informática — Resumo Completo (PF)

> Foco: segurança da informação, redes, banco de dados, computação em nuvem e noções de engenharia de software.

---

## 1. Segurança da Informação

### 1.1 Princípios básicos (CIDAL)
| Princípio | Definição | Exemplo |
|---|---|---|
| **Confidencialidade** | Acesso apenas por autorizados | Criptografia, controle de acesso |
| **Integridade** | Dados íntegros, sem alteração indevida | Hash, assinatura digital |
| **Disponibilidade** | Informação acessível quando necessário | Backup, redundância, HA |
| **Autenticidade** | Garantir identidade/origem | Certificado digital, MFA |
| **Legalidade/Irretratabilidade** | Não repúdio; autoria comprovada | Assinatura digital |

### 1.2 Ameaças e ataques
| Ameaça | Descrição | Mitigação |
|---|---|---|
| Malware | Software malicioso (vírus, worm, trojan, ransomware, spyware) | Antivírus/EDR, patch, backup |
| Phishing | Engenharia social para roubar credenciais | Treinamento, MFA, filtros |
| DDoS | Sobrecarga de serviço | WAF/CDN, rate limit, mitigação |
| SQL Injection | Inserção de SQL em entrada vulnerável | Prepared statements, validação |
| XSS | Script malicioso em página web | Sanitização, CSP |
| Man-in-the-Middle | Interceptação de comunicação | TLS, VPN, certificados |
| Ransomware | Sequestro de dados por criptografia | Backup offline, segmentação, EDR |

### 1.3 Criptografia
| Tipo | Característica | Uso |
|---|---|---|
| Simétrica | Mesma chave cifra/decifra; rápida | AES, 3DES; dados em massa |
| Assimétrica | Par de chaves pública/privada | RSA, ECC; troca de chaves, assinatura |
| Hash | Função unidirecional, resumo fixo | SHA-256; integridade |
| Híbrida | Assimétrica para chave + simétrica para dados | TLS/HTTPS |

### 1.4 Assinatura e certificado digital
- **Assinatura digital**: hash do documento cifrado com chave privada do remetente; garante integridade, autenticidade e não repúdio.
- **Certificado digital**: vincula identidade à chave pública; emitido por AC na ICP-Brasil.
- **PKI/ICP-Brasil**: cadeia de confiança (AC-Raiz, AC, AR).

### 1.5 Controles de segurança
- **MFA**: algo que sabe, tem ou é.
- **Princípio do menor privilégio**: acesso mínimo necessário.
- **Backup 3-2-1**: 3 cópias, 2 mídias, 1 offsite/offline.
- **Hardening**: redução de superfície de ataque.
- **Logs e auditoria**: rastreabilidade e detecção.

---

## 2. Redes de Computadores

### 2.1 Modelos OSI e TCP/IP
| OSI | TCP/IP (comparação) | Função | Exemplos |
|---:|---|---|---|
| 7 Aplicação | Aplicação | Serviços ao usuário | HTTP, DNS, SMTP |
| 6 Apresentação | Aplicação | Formato/cripto | TLS, codificação |
| 5 Sessão | Aplicação | Sessões | controle de diálogo |
| 4 Transporte | Transporte | Entrega fim a fim | TCP, UDP |
| 3 Rede | Internet | Endereçamento/roteamento | IP, ICMP, roteador |
| 2 Enlace | Acesso à rede | Quadros, MAC | Ethernet, switch |
| 1 Física | Acesso à rede | Bits, meio | cabo, fibra, hub |

### 2.2 Protocolos importantes
| Protocolo | Porta comum | Função |
|---|---:|---|
| HTTP/HTTPS | 80/443 | Web |
| FTP/SFTP | 21/22 | Transferência (SFTP via SSH) |
| SSH | 22 | Acesso remoto seguro |
| Telnet | 23 | Remoto inseguro (texto claro) |
| SMTP | 25/587 | Envio de e-mail |
| POP3 | 110/995 | Recebimento, baixa mensagens |
| IMAP | 143/993 | Recebimento, sincroniza no servidor |
| DNS | 53 | Resolução de nomes |
| DHCP | 67/68 | IP automático |
| SNMP | 161/162 | Gerenciamento de rede |
| RDP | 3389 | Área de trabalho remota |

### 2.3 TCP vs UDP
| TCP | UDP |
|---|---|
| Orientado à conexão | Sem conexão |
| Confiável, ordenado | Não confiável, sem garantia de ordem |
| Controle de fluxo/congestão | Menor overhead, mais rápido |
| HTTP, FTP, SMTP | DNS (geral), VoIP, streaming |

### 2.4 Endereçamento IP
- **IPv4**: 32 bits, ex.: 192.168.0.1; escassez.
- **IPv6**: 128 bits, ex.: 2001:db8::1; maior espaço, IPSec nativo no padrão.
- **Privados IPv4**: 10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16.
- **NAT**: traduz endereços privados/públicos.
- **CIDR**: notação /24, /26 etc.

### 2.5 Equipamentos
| Equipamento | Camada | Função |
|---|---|---|
| Hub | Física | Repete sinal (obsoleto) |
| Switch | Enlace | Encaminha por MAC |
| Roteador | Rede | Encaminha por IP entre redes |
| Firewall | Rede/Aplicação | Filtra tráfego por regras |
| IDS/IPS | Rede/Host | Detecta/previne intrusões |
| Proxy | Aplicação | Intermedia requisições |

---

## 3. Banco de Dados

### 3.1 Conceitos
- **SGBD**: software que gerencia BD (MySQL, PostgreSQL, Oracle, SQL Server).
- **Tabela/relação**: linhas (tuplas/registros) e colunas (atributos).
- **Chave primária (PK)**: identifica unicamente registro; não nula.
- **Chave estrangeira (FK)**: referencia PK em outra tabela.
- **Integridade**: entidade, referencial, domínio.

### 3.2 SQL básico
| Categoria | Comandos | Uso |
|---|---|---|
| DDL | CREATE, ALTER, DROP | Estrutura |
| DML | SELECT, INSERT, UPDATE, DELETE | Dados |
| DCL | GRANT, REVOKE | Permissões |
| TCL | COMMIT, ROLLBACK, SAVEPOINT | Transações |

### 3.3 Transações (ACID)
| Propriedade | Significado |
|---|---|
| **Atomicidade** | Tudo ou nada |
| **Consistência** | Mantém regras do BD |
| **Isolamento** | Transações concorrentes não interferem indevidamente |
| **Durabilidade** | Após commit, persiste |

### 3.4 NoSQL (noções)
| Tipo | Exemplo | Uso |
|---|---|---|
| Chave-valor | Redis | Cache, sessões |
| Documento | MongoDB | JSON flexível |
| Colunar | Cassandra | Grandes volumes distribuídos |
| Grafo | Neo4j | Relações complexas |

---

## 4. Computação em Nuvem

### 4.1 Modelos de serviço
| Modelo | O que o usuário gerencia | Exemplo |
|---|---|---|
| **IaaS** | SO, apps, dados | VM, rede, storage |
| **PaaS** | Apps e dados | Plataforma de deploy |
| **SaaS** | Uso do software | E-mail web, CRM |

### 4.2 Modelos de implantação
| Modelo | Característica |
|---|---|
| Pública | Provedor compartilhado, escalabilidade |
| Privada | Infra dedicada a uma organização |
| Híbrida | Combina pública e privada |
| Comunitária | Compartilhada por organizações com interesses comuns |

### 4.3 Características NIST
Autosserviço sob demanda, amplo acesso à rede, pool de recursos, elasticidade rápida, serviço mensurado.

### 4.4 Segurança em nuvem
- Responsabilidade compartilhada: provedor cuida da nuvem; cliente cuida do que coloca na nuvem (depende do modelo).
- Atenção a: IAM, criptografia, backup, localização de dados, SLA, logs.

---

## 5. Engenharia de Software (Noções)

### 5.1 Ciclo de vida (SDLC)
Levantamento -> Análise -> Projeto -> Implementação -> Testes -> Implantação -> Manutenção.

### 5.2 Modelos
| Modelo | Característica | Quando usar |
|---|---|---|
| Cascata | Sequencial, fases rígidas | Requisitos estáveis |
| Incremental | Entregas parciais | Entrega de valor gradual |
| Espiral | Iterativo com análise de riscos | Projetos de alto risco |
| Ágil (Scrum/Kanban) | Iterativo, feedback rápido | Requisitos mutáveis |

### 5.3 Scrum (essencial)
| Elemento | Descrição |
|---|---|
| Product Backlog | Lista priorizada de requisitos |
| Sprint | Iteração de tempo fixo |
| Sprint Planning | Planeja sprint |
| Daily Scrum | Sincronização diária curta |
| Sprint Review | Inspeção do incremento |
| Retrospectiva | Melhoria do processo |
| Product Owner | Valor do produto |
| Scrum Master | Facilita processo |
| Dev Team | Desenvolve incremento |

### 5.4 Testes
| Tipo | Objetivo |
|---|---|
| Unitário | Testa menor unidade |
| Integração | Testa interação entre módulos |
| Sistema | Testa sistema completo |
| Aceitação | Valida com usuário/requisito |
| Regressão | Garante que mudança não quebrou existente |

### 5.5 Controle de versão
- **Git**: sistema distribuído. `commit`, `branch`, `merge`, `pull`, `push`.
- Repositório local e remoto; histórico e rastreabilidade.

---

## 6. Sistemas Operacionais e Conceitos Gerais

- **Processo vs thread**: processo tem espaço próprio; threads compartilham memória do processo.
- **Virtualização**: VM com hypervisor; container compartilha kernel do host (mais leve).
- **Sistema de arquivos**: NTFS, ext4; permissões e trilhas de auditoria.
- **Atualização/patch**: corrige vulnerabilidades e bugs.

---

## 7. Pegadinhas Comuns em Prova

1. **Hash criptografa e descriptografa**: errado; hash é unidirecional.
2. **Assinatura digital usa chave pública do remetente para assinar**: errado; assina com chave privada.
3. **HTTPS é só criptografia**: também envolve autenticação do servidor via certificado.
4. **Switch roteia por IP**: geralmente switch opera em L2 por MAC; roteador em L3.
5. **TCP é sempre melhor que UDP**: depende; UDP é melhor para baixa latência/tempo real.
6. **Backup no mesmo disco é suficiente**: não protege contra falha do disco/ransomware.
7. **Nuvem pública é insegura por definição**: depende de configuração e responsabilidade compartilhada.
8. **NoSQL substitui sempre SQL**: não; depende do caso de uso.
9. **Integridade e confidencialidade são a mesma coisa**: não; integridade é não alteração indevida.
10. **Phishing é apenas problema técnico**: é principalmente engenharia social.

---

## 8. Resumo Relâmpago

- **CIDAL**: confidencialidade, integridade, disponibilidade, autenticidade, legalidade/não repúdio.
- **Simétrica x assimétrica**: mesma chave x par de chaves.
- **Assinatura digital**: chave privada assina; chave pública verifica.
- **TCP confiável / UDP rápido**.
- **DNS 53, HTTP 80, HTTPS 443, SSH 22**.
- **ACID**: atomicidade, consistência, isolamento, durabilidade.
- **IaaS/PaaS/SaaS**: mais controle -> menos controle.
- **Scrum**: backlog, sprints, PO, SM, time.
- **Backup 3-2-1** e menor privilégio são temas quentes.
- **PF**: segurança da informação e redes costumam ter peso alto.
