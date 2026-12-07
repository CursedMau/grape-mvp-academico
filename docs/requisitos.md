# Requisitos do MVP acadêmico

Escopo: cadastro de perfis de influenciadores, sem campanhas, tarefas ou dashboard nesta etapa.

| ID | Comportamento exigido | Critério de aceitação |
| --- | --- | --- |
| RF01 | Autenticar profissionais cadastrados e ativos | Credenciais válidas permitem acesso; inválidas são rejeitadas; operações protegidas exigem autorização. |
| RF02 | Cadastrar um perfil com nome, username, rede social e nicho; localização e seguidores são opcionais | Um formulário válido cria um registro; dados obrigatórios ausentes são rejeitados. |
| RF03 | Impedir duplicidade da combinação username normalizado e rede social | Duas tentativas simultâneas de cadastrar o mesmo perfil devem resultar em um único registro; a tentativa rejeitada recebe alerta claro. |

Normalização prevista: remover espaços nas extremidades e o prefixo @, padronizar a caixa do username e utilizar um identificador padronizado de rede social. A unicidade deve ser garantida no banco, não somente no cliente.

## Requisitos não funcionais

- RNF01: autenticação gerenciada, HTTPS, controle de sessão, senhas com pelo menos 12 caracteres e armazenamento por hash robusto.
- RNF02: autorização por operação, validação de entrada no servidor, consultas parametrizadas, proteção contra XSS e segredos fora do código público.
- RNF03: aplicação responsiva; meta de até 5 s (mediana de 5 medições) para abrir o formulário em conexão 4G simulada, após aquecimento.
- RNF04: foco visível, teclado, rótulos persistentes, contraste de 4,5:1 em texto comum, 3:1 em texto grande, controles de 44 × 44 px CSS como meta e alertas por texto e símbolo.

## Rastreabilidade

Tela 1: RF01. Tela 2: RF02. Tela 3: RF02 e RF03. RNF01–RNF04 aplicam-se conforme o fluxo.

Os critérios são metas de implementação, não evidências de aprovação. O HTML atual é um protótipo com autenticação e persistência simuladas; a implementação Angular/PostgreSQL ainda deverá ser realizada.
