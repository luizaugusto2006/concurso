# 💻 Informática — Resumo Completo

> Material para concursos da Polícia Civil (nível médio/superior).  
> Foco: sistemas operacionais, redes, segurança, office, internet e investigação digital básica.

---

## 1. Conceitos Fundamentais de Hardware e Software

### 1.1 Hardware
| Componente | Função | Exemplo |
|---|---|---|
| CPU | Processa instruções | Intel, AMD |
| RAM | Memória volátil de trabalho | DDR4/DDR5 |
| HD/SSD | Armazenamento persistente | SSD NVMe |
| Placa-mãe | Interconecta componentes | chipset, slots |
| Periféricos | Entrada/saída | teclado, monitor, impressora |

### 1.2 Software
- **Sistema operacional:** gerencia hardware e recursos (Windows, Linux).
- **Aplicativos:** atendem usuário (navegador, editor, planilha).
- **Firmware:** software embarcado (BIOS/UEFI).
- **Drivers:** permitem comunicação SO-hardware.

### 1.3 Unidades de medida
| Unidade | Valor aproximado |
|---|---|
| bit (b) | 0 ou 1 |
| byte (B) | 8 bits |
| KB | 1024 bytes |
| MB | 1024 KB |
| GB | 1024 MB |
| TB | 1024 GB |

**Pegadinha:** b minúsculo = bit; B maiúsculo = byte.

---

## 2. Sistemas Operacionais (Windows e Linux)

### 2.1 Windows
- **Arquivos e pastas:** Explorer, extensões (.docx, .pdf, .exe).
- **Atalhos úteis:** Ctrl+C, Ctrl+V, Ctrl+X, Ctrl+Z, Ctrl+F, Alt+Tab, Win+E, Win+L.
- **Permissões NTFS:** leitura, gravação, modificação, controle total.
- **Backup:** histórico de arquivos, pontos de restauração, imagem do sistema.

### 2.2 Linux (noções)
| Item | Descrição |
|---|---|
| Kernel | Núcleo do sistema |
| Distribuições | Ubuntu, Debian, Fedora |
| Shell | Interface de comandos (bash) |
| Permissões | r (read), w (write), x (execute) |
| Diretórios comuns | /home, /etc, /var, /tmp, /bin |

### 2.3 Comandos Linux frequentes
| Comando | Função |
|---|---|
| `ls` | lista arquivos |
| `cd` | muda diretório |
| `pwd` | mostra diretório atual |
| `cp` | copia |
| `mv` | move/renomeia |
| `rm` | remove |
| `chmod` | altera permissões |
| `ps` / `top` | processos |

---

## 3. Redes de Computadores e Internet

### 3.1 Conceitos
- **LAN:** rede local.
- **WAN:** rede ampla.
- **Internet:** rede mundial de redes.
- **Intranet/Extranet:** rede interna/rede com parceiros.

### 3.2 Modelo OSI x TCP/IP (visão de prova)
| OSI | Função | TCP/IP (aprox.) |
|---|---|---|
| Aplicação | Serviços ao usuário | Aplicação |
| Apresentação | Formato/criptografia | Aplicação |
| Sessão | Sessões | Aplicação |
| Transporte | Fim a fim, portas | Transporte |
| Rede | Endereçamento/roteamento | Internet |
| Enlace | Quadros, MAC | Acesso à rede |
| Física | Bits, meio | Acesso à rede |

### 3.3 Protocolos e portas
| Protocolo | Porta | Uso |
|---|---:|---|
| HTTP | 80 | Web sem criptografia |
| HTTPS | 443 | Web com TLS |
| FTP | 21 | Transferência de arquivos |
| SSH | 22 | Acesso remoto seguro |
| DNS | 53 | Resolução de nomes |
| SMTP | 25/587 | Envio de e-mail |
| POP3 | 110 | Recebimento (baixa) |
| IMAP | 143/993 | Recebimento (sincroniza) |

### 3.4 Endereçamento IP
- **IPv4:** 32 bits, ex.: 192.168.0.1.
- **IPv6:** 128 bits, ex.: 2001:db8::1.
- **IP privado:** 10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16.
- **NAT:** traduz IP privado para público.

---

## 4. Segurança da Informação

### 4.1 Princípios (CIDAL)
| Princípio | Significado |
|---|---|
| Confidencialidade | Acesso apenas por autorizados |
| Integridade | Informação íntegra, não adulterada |
| Disponibilidade | Acesso quando necessário |
| Autenticidade | Garantia de origem/identidade |
| Legalidade/Irretratabilidade | Conforme lei; não repúdio em alguns contextos |

### 4.2 Ameaças e ataques
| Ameaça | Descrição | Mitigação |
|---|---|---|
| Phishing | Engenharia social para roubo de dados | Verificar remetente, MFA, treinamento |
| Malware | Software malicioso | Antivírus/EDR, atualização |
| Ransomware | Criptografa dados e exige resgate | Backup offline, patch, segmentação |
| DDoS | Sobrecarga de serviço | WAF, anti-DDoS, redundância |
| SQL Injection | Injeção em consulta SQL | Validação, prepared statements |
| Força bruta | Tentativas massivas de senha | Bloqueio, MFA, senhas fortes |

### 4.3 Malwares
- **Vírus:** precisa de hospedeiro.
- **Worm:** propaga-se sozinho pela rede.
- **Trojan:** disfarça-se de programa legítimo.
- **Spyware:** espiona.
- **Adware:** exibe anúncios indesejados.
- **Keylogger:** captura teclas.
- **Rootkit:** oculta presença maliciosa.

### 4.4 Controles de segurança
- **Autenticação:** senha, biometria, token, MFA.
- **Criptografia simétrica:** mesma chave (AES).
- **Criptografia assimétrica:** chave pública/privada (RSA).
- **Hash:** resumo unidirecional (SHA-256) — integridade.
- **Assinatura digital:** autenticidade, integridade e não repúdio.
- **Firewall:** filtra tráfego por regras.
- **VPN:** túnel criptografado.

---

## 5. Navegadores, E-mail e Nuvem

### 5.1 Navegadores
- **Cookies:** armazenam dados de navegação; podem ser de sessão ou persistentes.
- **Cache:** acelera carregamento; pode conter dados sensíveis.
- **Modo anônimo/privado:** reduz rastros locais, mas não garante anonimato total.
- **Certificado digital/TLS:** cadeado indica conexão criptografada; verificar domínio.

### 5.2 E-mail
- **CC/CCO:** cópia/cópia oculta.
- **SPAM/Phishing:** cuidado com anexos e links.
- **Cabeçalhos:** remetente pode ser falsificado; analisar headers em investigação.
- **Anexos perigosos:** .exe, .scr, macros em Office.

### 5.3 Computação em nuvem
| Modelo | Responsabilidade | Exemplo |
|---|---|---|
| IaaS | Infraestrutura virtual | VM na nuvem |
| PaaS | Plataforma para apps | ambiente de desenvolvimento |
| SaaS | Software pronto | e-mail web, office online |

- **Nuvem pública/privada/híbrida:** conforme compartilhamento da infraestrutura.
- **Backup 3-2-1:** 3 cópias, 2 mídias, 1 fora do local.

---

## 6. Microsoft Office / LibreOffice (noções)

### 6.1 Word/Writer
- Estilos, sumário, cabeçalho/rodapé, controle de alterações, comentários.
- Extensões: .docx, .odt, .pdf.

### 6.2 Excel/Calc
| Função | Uso |
|---|---|
| SOMA | soma intervalo |
| MÉDIA | média aritmética |
| SE | condição |
| PROCV/XLOOKUP | busca valor |
| CONT.SE | contagem por critério |
| CONCAT/TEXTOJOIN | unir textos |

- **Referência absoluta:** `$A$1`; **relativa:** `A1`.
- **Filtro e tabela dinâmica:** análise de dados.

### 6.3 PowerPoint/Impress
- Slide mestre, transições, animações, modo apresentador.
- Evitar excesso de texto; priorizar clareza.

---

## 7. Bancos de Dados e Dados Digitais (noções)

- **Banco relacional:** tabelas, linhas, colunas; SQL.
- **Chave primária:** identifica unicamente registro.
- **Chave estrangeira:** relaciona tabelas.
- **Backup e restore:** essenciais para disponibilidade.
- **LGPD (noções):** dados pessoais devem ter tratamento adequado, finalidade e segurança.

| Comando SQL | Função |
|---|---|
| SELECT | consulta |
| INSERT | insere |
| UPDATE | atualiza |
| DELETE | remove |

---

## 8. Informática Aplicada à Investigação (noções)

- **Evidência digital:** dados com valor probatório; preservar integridade.
- **Cadeia de custódia:** registro de coleta, manuseio, armazenamento e transferência.
- **Hash forense:** comprova que cópia/imagem não foi alterada.
- **Imagem forense:** cópia bit a bit do dispositivo.
- **Metadados:** dados sobre dados (data, autor, GPS, dispositivo).
- **Logs:** registros de eventos; úteis para rastreabilidade.

**Boa prática:** não alterar mídia original; documentar cada ação.

---

## 9. Pegadinhas Comuns

- **HTTPS não significa site confiável**, apenas conexão criptografada.
- **Modo anônimo não oculta IP** do provedor/servidores.
- **Backup em mesma máquina** não protege contra ransomware físico/local.
- **Firewall não substitui antivírus**; são camadas diferentes.
- **Hash não criptografa para recuperar original**; é unidirecional.
- **Phishing** explora pessoa, não só falha técnica.
- **Excluir arquivo** não garante eliminação forense imediata.

---

## 10. Resumo Relâmpago

- CIDAL: Confidencialidade, Integridade, Disponibilidade, Autenticidade, Legalidade/irretratabilidade.
- HTTPS = TLS/criptografia em trânsito; não garante legitimidade do site.
- Malware: vírus precisa hospedeiro; worm se propaga sozinho; trojan se disfarça.
- IP privado: 10.x, 172.16-31.x, 192.168.x.
- Backup 3-2-1 é regra de ouro.
- Em forense: preservar original, gerar hash, manter cadeia de custódia.
- Excel: `$A$1` fixa célula; SE/PROCV/CONT.SE são recorrentes.
- MFA reduz muito risco de acesso indevido.

---

## 11. Checklist Final

- [ ] Diferencio hardware, software, firmware e drivers.
- [ ] Conheço portas/protocolos comuns.
- [ ] Aplico princípios CIDAL.
- [ ] Identifico tipos de malware e ataques.
- [ ] Entendo backup, VPN, firewall, hash e assinatura digital.
- [ ] Sei noções de Office e funções básicas do Excel.
- [ ] Entendo preservação de evidência digital e cadeia de custódia.
