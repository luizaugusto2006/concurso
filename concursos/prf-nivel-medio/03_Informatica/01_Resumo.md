# Informática — Resumo Completo (PRF Nível Médio)

> Foco: Windows, pacote Office, Internet, segurança da informação e redes.

---

## 1. Conceitos Básicos de Hardware e Software

| Item | Conceito | Exemplo |
|---|---|---|
| **Hardware** | Parte física | CPU, memória, HD/SSD, teclado |
| **Software** | Parte lógica/programas | Windows, Word, navegador |
| **Firmware** | Software gravado em hardware | BIOS/UEFI |
| **Periféricos de entrada** | Enviam dados ao computador | mouse, teclado, scanner |
| **Periféricos de saída** | Exibem resultado | monitor, impressora |
| **Entrada/saída** | Ambos | tela touch, pendrive |

### Memórias
- **RAM:** volátil, temporária, perde dados ao desligar.
- **ROM:** não volátil, leitura (firmware).
- **Cache:** rápida, próxima à CPU.
- **HD/SSD:** armazenamento não volátil; SSD é mais rápido.

---

## 2. Sistema Operacional Windows

### Funções do sistema operacional
- Gerenciar arquivos, processos, memória, dispositivos e usuários.
- Fornecer interface gráfica (GUI).

### Elementos comuns (Windows 10/11)
| Elemento | Função |
|---|---|
| **Área de Trabalho** | Espaço principal com ícones e atalhos |
| **Barra de Tarefas** | Apps abertos, Iniciar, pesquisa, área de notificação |
| **Menu Iniciar** | Acesso a apps, configurações, energia |
| **Explorador de Arquivos** | Gerenciar pastas e arquivos |
| **Lixeira** | Armazena itens excluídos (recuperáveis) |
| **Painel de Controle / Configurações** | Ajustes do sistema |

### Atalhos úteis

| Atalho | Ação |
|---|---|
| Ctrl+C / Ctrl+V / Ctrl+X | Copiar / Colar / Recortar |
| Ctrl+Z / Ctrl+Y | Desfazer / Refazer |
| Ctrl+A | Selecionar tudo |
| Alt+Tab | Alternar janelas |
| Windows+E | Abrir Explorador de Arquivos |
| Windows+L | Bloquear computador |
| Windows+D | Mostrar área de trabalho |
| Delete | Enviar para Lixeira |
| Shift+Delete | Excluir permanentemente |
| F2 | Renomear |

### Arquivos e pastas
- **Extensões:** identificam tipo (.docx, .xlsx, .pdf, .jpg).
- **Caminho:** localização do arquivo (ex.: `C:\Users\Docs\arquivo.pdf`).
- **Compactação:** ZIP reduz tamanho e agrupa arquivos.
- **Backup:** cópia de segurança; pode ser local ou em nuvem.

---

## 3. Microsoft Office / LibreOffice (noções)

### Word / Writer (editor de texto)
| Recurso | Função |
|---|---|
| **Estilos** | Padronizam títulos e texto |
| **Quebra de página** | Inicia nova página |
| **Cabeçalho/Rodapé** | Informação repetida nas páginas |
| **Controle de alterações** | Revisão colaborativa |
| **Tabela** | Organizar dados em linhas/colunas |
| **PDF** | Exportar/salvar em formato portátil |

### Excel / Calc (planilha)
| Recurso | Função | Exemplo |
|---|---|---|
| **Célula** | Interseção linha/coluna | A1 |
| **Fórmula** | Inicia com `=` | `=A1+B1` |
| **SOMA** | Soma intervalo | `=SOMA(A1:A10)` |
| **MÉDIA** | Média | `=MÉDIA(B1:B5)` |
| **SE** | Condição | `=SE(A1>=7;"Aprovado";"Reprovado")` |
| **MÁXIMO/MÍNIMO** | Maior/menor valor | `=MÁXIMO(A1:A10)` |
| **CONT.SE** | Conta com critério | `=CONT.SE(A1:A10;">0")` |
| **Filtro/Classificação** | Organiza e seleciona dados | Filtrar por valor |
| **Gráfico** | Visualização de dados | colunas, linhas, pizza |

### PowerPoint / Impress (apresentação)
- **Slides:** páginas da apresentação.
- **Layout:** estrutura de título, conteúdo, imagem.
- **Transição:** efeito entre slides.
- **Animação:** efeito em objetos dentro do slide.
- **Modo de apresentação:** F5 (do início) / Shift+F5 (do slide atual).

---

## 4. Internet, Navegadores e E-mail

### Conceitos
| Termo | Significado |
|---|---|
| **Internet** | Rede mundial de computadores |
| **Intranet** | Rede interna de uma organização |
| **Extranet** | Intranet com acesso controlado externo |
| **URL** | Endereço de recurso na web |
| **HTTP/HTTPS** | Protocolo web; HTTPS tem criptografia/TLS |
| **DNS** | Traduz nome de domínio em IP |
| **Navegador** | Software para acessar web (Chrome, Edge, Firefox) |

### Navegação segura
- Verificar **HTTPS** e cadeado no site.
- Evitar clicar em links suspeitos.
- Conferir domínio real (phishing usa domínios parecidos).
- Manter navegador atualizado.

### E-mail
- **CC:** cópia visível; **CCO:** cópia oculta.
- **Anexo:** arquivo enviado junto; cuidado com executáveis suspeitos.
- **Phishing:** mensagem fraudulenta para roubar dados.
- **Spam:** mensagem não solicitada em massa.

---

## 5. Redes de Computadores

### Tipos de rede
| Tipo | Abrangência |
|---|---|
| **PAN** | Pessoal (Bluetooth) |
| **LAN** | Local (escritório/casa) |
| **MAN** | Metropolitana (cidade) |
| **WAN** | Ampla (país/mundo; Internet) |

### Equipamentos
| Equipamento | Função básica |
|---|---|
| **Modem** | Modula/demodula sinal do provedor |
| **Roteador** | Encaminha pacotes entre redes; distribui Internet |
| **Switch** | Conecta dispositivos na LAN; encaminha por MAC |
| **Access Point** | Fornece acesso Wi-Fi |
| **Firewall** | Filtra tráfego conforme regras |

### IP, TCP/IP e protocolos
- **IP:** endereço lógico do dispositivo na rede.
- **IPv4:** ex. 192.168.0.1; **IPv6:** formato maior.
- **TCP:** confiável, orientado à conexão.
- **UDP:** mais rápido, sem confirmação de entrega.
- **Protocolos comuns:** HTTP/HTTPS (web), FTP (transferência), SMTP/POP3/IMAP (e-mail), DNS (nomes).

---

## 6. Segurança da Informação

### Princípios (CID)
| Princípio | Significado |
|---|---|
| **Confidencialidade** | Acesso apenas por autorizados |
| **Integridade** | Informação correta, não alterada indevidamente |
| **Disponibilidade** | Informação acessível quando necessário |
| **Autenticidade** | Garantia de origem/identidade |
| **Irretratabilidade/Não repúdio** | Autor não pode negar ação |

### Ameaças e malwares
| Ameaça | Característica |
|---|---|
| **Vírus** | Precisa de arquivo hospedeiro; infecta ao executar |
| **Worm** | Propaga-se sozinho pela rede |
| **Trojan** | Parece legítimo, mas executa ação maliciosa |
| **Ransomware** | Sequestra dados/cripto e exige resgate |
| **Spyware** | Espiona usuário |
| **Adware** | Exibe propaganda indesejada |
| **Keylogger** | Captura teclas digitadas |
| **Phishing** | Engenharia social para roubar dados |
| **Backdoor** | Porta de acesso oculto |

### Boas práticas
- Senhas fortes, únicas e MFA (autenticação multifator).
- Atualizações de sistema e aplicativos.
- Antivírus/EDR e firewall ativos.
- Backup regular (regra 3-2-1 é boa prática: 3 cópias, 2 mídias, 1 fora).
- Não usar Wi-Fi público para operações sensíveis sem VPN.
- Criptografar dados sensíveis.

---

## 7. Computação em Nuvem e Serviços

| Modelo | Usuário gerencia | Exemplo |
|---|---|---|
| **IaaS** | SO, apps, dados (infra fornecida) | VM em nuvem |
| **PaaS** | Apps e dados | plataforma de desenvolvimento |
| **SaaS** | Usa o software pronto | e-mail web, Office online |

### Tipos de nuvem
- **Pública:** compartilhada, provedor terceiro.
- **Privada:** uso exclusivo da organização.
- **Híbrida:** combinação público+privado.
- **Comunitária:** compartilhada por organizações com interesses comuns.

---

## 8. LGPD e Noções de Governança Digital

- **Dado pessoal:** identifica ou pode identificar pessoa.
- **Dado sensível:** origem racial, saúde, biometria, religião, opinião política etc.
- **Titular:** pessoa dona dos dados.
- **Controlador:** decide finalidade/tratamento.
- **Operador:** trata dados em nome do controlador.
- **ANPD:** autoridade nacional de proteção de dados.
- Princípios: finalidade, adequação, necessidade, transparência, segurança, prevenção.

---

## Pegadinhas Comuns

1. **HTTPS não significa site 100% confiável:** indica criptografia no tráfego, mas o site pode ser fraudulento.
2. **Excluir para Lixeira não apaga definitivamente:** Shift+Delete apaga sem Lixeira (mas pode ainda ser recuperável tecnicamente).
3. **Vírus x worm:** worm se propaga sozinho; vírus precisa de hospedeiro/execução.
4. **Backup em nuvem não elimina necessidade de política:** ainda exige controle de acesso e versão.
5. **Phishing é engenharia social:** nem sempre envolve malware direto.
6. **Internet x Intranet:** Internet é pública; Intranet é interna.
7. **CCO:** destinatários em CCO não aparecem para os demais.
8. **Excel:** fórmula sempre começa com `=`.

---

## Resumo Relâmpago

- **Windows:** atalhos, Explorador, Lixeira, extensões.
- **Office:** Word (edição), Excel (fórmulas/filtros), PowerPoint (slides).
- **Redes:** LAN/WAN, roteador/switch/firewall, TCP/IP.
- **Segurança:** CID + autenticidade; malware e phishing.
- **Internet:** HTTPS, DNS, navegador, e-mail seguro.
- **Nuvem:** IaaS/PaaS/SaaS; pública/privada/híbrida.
- **LGPD:** dado pessoal/sensível, titular, controlador, operador.

---

## Checklist Final

- [ ] Diferenciar hardware, software e periféricos.
- [ ] Saber atalhos básicos do Windows.
- [ ] Conhecer funções básicas do Excel (SOMA, SE, MÉDIA).
- [ ] Identificar tipos de malware e golpes.
- [ ] Entender CID e boas práticas de senha/backup.
- [ ] Distinguir Internet, Intranet e Extranet.