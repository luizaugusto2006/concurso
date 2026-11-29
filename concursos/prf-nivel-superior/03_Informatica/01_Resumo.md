# 💻 Informática — Resumo Completo (PRF)

> Foco: hardware, sistemas operacionais, redes, internet, segurança da informação, escritório, nuvem e governo digital.

---

## 1. Fundamentos de Hardware e Software

### 1.1 Componentes básicos
| Componente | Função | Exemplos |
|------------|--------|----------|
| CPU | Processa instruções | núcleos, cache, clock |
| Memória RAM | Armazenamento temporário | volátil |
| Armazenamento | Dados persistentes | HDD, SSD, NVMe |
| Placa-mãe | Interconecta componentes | chipset, barramentos |
| Periféricos | Entrada/saída | teclado, monitor, impressora |

### 1.2 Software
- **Sistema operacional:** gerencia hardware e recursos (Windows, Linux).
- **Aplicativos:** atendem ao usuário (navegador, editor).
- **Utilitários:** manutenção e suporte (antivírus, backup).
- **Firmware:** software embarcado (BIOS/UEFI).

### 1.3 Unidades de medida
| Unidade | Valor |
|---------|-------|
| bit | 0 ou 1 |
| Byte | 8 bits |
| KB/MB/GB/TB | 10³/10⁶/10⁹/10¹² bytes (SI) ou 2¹⁰ etc. (binário, em contexto técnico) |

Em provas, observe se a banca usa decimal ou binário; na prática, armazenamento é frequentemente comercializado em decimal.

---

## 2. Sistemas Operacionais

### 2.1 Windows
- **NTFS:** permissões, journaling, criptografia EFS, cotas.
- **Atalhos úteis:** Ctrl+C/V/X, Ctrl+Z, Alt+Tab, Win+E, Win+L.
- **Gerenciador de Tarefas:** processos, desempenho, inicialização.
- **Painel/Configurações:** usuários, rede, atualização, segurança.
- **Backup/Restauração:** pontos de restauração, histórico de arquivos.

### 2.2 Linux (noções)
| Item | Descrição |
|------|-----------|
| Kernel | núcleo do sistema |
| Distribuições | Ubuntu, Debian, Fedora |
| Shell | interface de comandos |
| Permissões | leitura (r), escrita (w), execução (x) |
| Comandos básicos | ls, cd, cp, mv, rm, pwd, cat, grep, chmod, chown |

**Permissões:** `chmod 754 arquivo` => dono rwx, grupo r-x, outros r--.

---

## 3. Redes de Computadores e Internet

### 3.1 Conceitos
| Termo | Definição |
|-------|-----------|
| LAN | rede local |
| WAN | rede ampla |
| MAN | rede metropolitana |
| IP | endereço lógico de rede |
| TCP | transporte confiável, orientado à conexão |
| UDP | transporte rápido, sem conexão |
| DNS | resolve nomes em IPs |
| DHCP | atribui IP automaticamente |
| HTTP/HTTPS | web; HTTPS com TLS/criptografia |
| FTP/SFTP | transferência de arquivos; SFTP via SSH |
| SMTP/POP3/IMAP | envio/recebimento de e-mail |

### 3.2 Modelo OSI x TCP/IP (noções)
| OSI | Função | Exemplo |
|-----|--------|---------|
| 7 Aplicação | serviços ao usuário | HTTP, DNS |
| 4 Transporte | entrega fim a fim | TCP, UDP |
| 3 Rede | roteamento | IP, ICMP |
| 2 Enlace | quadros, MAC | Ethernet, Wi-Fi |
| 1 Física | bits, meio | cabo, rádio |

### 3.3 Internet e navegação
- **URL:** protocolo + domínio + caminho.
- **Cookie:** pequeno arquivo de sessão/preferências.
- **Cache:** armazena conteúdo para acelerar acesso.
- **VPN:** túnel criptografado em rede insegura.
- **Navegação anônima:** reduz rastros locais, não garante anonimato total.

---

## 4. Segurança da Informação

### 4.1 Princípios clássicos (CID)
| Princípio | Significado |
|-----------|-------------|
| Confidencialidade | acesso apenas por autorizados |
| Integridade | informação correta e não adulterada |
| Disponibilidade | acesso quando necessário |

Extensões: autenticidade, não repúdio, responsabilidade.

### 4.2 Ameaças e ataques
| Ameaça | Característica | Mitigação |
|--------|----------------|-----------|
| Malware | software malicioso | antivírus, atualização, prudência |
| Vírus | precisa de hospedeiro | antivírus, não executar anexos suspeitos |
| Worm | autorreplica pela rede | patches, firewall |
| Trojan | disfarçado de útil | origem confiável |
| Ransomware | sequestra dados por criptografia | backup, atualização, conscientização |
| Spyware | espionagem | antimalware, permissões |
| Phishing | engana para obter dados | verificar remetente/URL, MFA |
| Engenharia social | manipulação humana | treinamento |
| DDoS | sobrecarga de serviço | mitigação de tráfego, CDN, firewall |
| SQL Injection | manipula consultas | validação, prepared statements |

### 4.3 Controles de segurança
- **Autenticação:** senha, biometria, token, MFA.
- **Autorização:** permissões e perfis.
- **Criptografia simétrica:** mesma chave (AES).
- **Criptografia assimétrica:** par de chaves (RSA).
- **Hash:** resumo unidirecional (SHA-256); verifica integridade.
- **Assinatura digital:** autenticidade, integridade e não repúdio.
- **Certificado digital:** vincula chave pública a identidade (ICP-Brasil).
- **Firewall:** filtra tráfego por regras.
- **IDS/IPS:** detecta/previne intrusões.
- **Backup:** 3-2-1 é boa prática (3 cópias, 2 mídias, 1 offsite).

---

## 5. Ferramentas de Escritório

### 5.1 Editor de texto (Word/Writer)
- Estilos, sumário automático, cabeçalho/rodapé, seção, controle de alterações.
- Referências, numeração de páginas, revisão ortográfica.
- PDF: preserva formatação; pode ser exportado.

### 5.2 Planilhas (Excel/Calc)
| Função | Uso |
|--------|-----|
| =SOMA(A1:A10) | soma intervalo |
| =MÉDIA(A1:A10) | média |
| =SE(cond;v_verd;v_falso) | decisão |
| =PROCV / =XLOOKUP | busca valor |
| =CONT.SE | contagem condicional |
| =$A$1 | referência absoluta |

- **Filtro/classificação:** organiza dados.
- **Tabela dinâmica:** resume grandes volumes.
- **Gráfico:** visualiza tendências; escolha tipo adequado.

### 5.3 Apresentações (PowerPoint/Impress)
- Slide mestre, layout, transições, animações com parcimônia.
- Contraste, legibilidade e consistência visual.

---

## 6. Correio Eletrônico e Colaboração

- **Campos:** Para, Cc, Cco. Cco oculta destinatários.
- **Anexo:** cuidado com executáveis e macros.
- **Assinatura:** identificação profissional; não confundir com assinatura digital.
- **Spam/phishing:** verificar endereço, links e urgência artificial.
- **Armazenamento em nuvem:** compartilhamento, versionamento, controle de acesso.

---

## 7. Computação em Nuvem e Governo Digital

### 7.1 Modelos de serviço
| Modelo | Usuário gerencia | Exemplo |
|--------|------------------|---------|
| IaaS | SO, apps, dados | máquinas virtuais |
| PaaS | apps e dados | plataforma de desenvolvimento |
| SaaS | uso da aplicação | e-mail web, CRM |

### 7.2 Modelos de implantação
- **Pública:** provedor compartilha infraestrutura.
- **Privada:** dedicada à organização.
- **Híbrida:** combinação.
- **Comunitária:** compartilhada por entidades com interesses comuns.

### 7.3 Governo digital
- **LGPD (Lei 13.709/2018):** proteção de dados pessoais; princípios como finalidade, adequação, necessidade, transparência e segurança.
- **LAI (Lei 12.527/2011):** acesso à informação pública, ressalvadas hipóteses de sigilo.
- **Assinatura eletrônica:** níveis de confiança; assinatura qualificada usa certificado ICP-Brasil.
- **Gov.br:** plataforma de identidade e serviços digitais.

---

## 8. Banco de Dados e Dados (Noções)

| Conceito | Definição |
|----------|-----------|
| Banco relacional | tabelas com linhas e colunas |
| Chave primária | identifica registro unicamente |
| Chave estrangeira | relaciona tabelas |
| SQL | linguagem de consulta |
| Backup | cópia de segurança |
| Big Data | volume, velocidade, variedade (3Vs) |

Comandos SQL básicos: `SELECT`, `INSERT`, `UPDATE`, `DELETE`.

---

## ⚠️ Pegadinhas Comuns

1. **HTTPS:** criptografa a comunicação, mas não garante que o site seja "confiável".
2. **Backup na mesma máquina:** não protege contra ransomware/falha física.
3. **Phishing:** pode vir de endereço parecido com o legítimo.
4. **Nuvem pública:** não significa sem segurança; depende de configuração e contrato.
5. **Hash não é criptografia reversível:** serve para integridade/resumo.
6. **VPN:** protege o túnel, não impede malware por comportamento do usuário.
7. **Permissões Linux:** confundir r/w/x ou ordem dono-grupo-outros.
8. **Excel:** referência absoluta `$A$1` não muda ao copiar.
9. **Cco:** destinatários em Cco não aparecem para os demais.
10. **LGPD:** dado pessoal é informação relacionada a pessoa identificada ou identificável.

---

## ⚡ Resumo Relâmpago

- **CID:** confidencialidade, integridade, disponibilidade.
- **Malware:** vírus precisa hospedeiro; worm se propaga; ransomware sequestra.
- **Phishing:** desconfie de urgência, links e anexos.
- **Rede:** DNS resolve nome; DHCP entrega IP; TCP é confiável; UDP é leve.
- **HTTPS/TLS:** protege em trânsito.
- **Backup 3-2-1:** melhor proteção prática.
- **Nuvem:** IaaS, PaaS, SaaS; pública, privada, híbrida.
- **Office:** filtros, fórmulas, tabela dinâmica, estilos.
- **LGPD/LAI:** proteção de dados e transparência pública.
- **Prova PRF:** segurança e procedimentos digitais são prioridade.

---

## 📌 Checklist de Revisão

- [ ] Hardware, software e unidades
- [ ] Windows e Linux básicos
- [ ] Redes, protocolos e internet
- [ ] CID e ameaças
- [ ] Criptografia, hash, assinatura e certificado
- [ ] Backup e contingência
- [ ] Word, Excel, PowerPoint
- [ ] E-mail e colaboração
- [ ] Nuvem, LGPD, LAI e Gov.br
- [ ] Noções de banco de dados
