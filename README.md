# Grape — MVP acadêmico

**Projeto:** Transformação digital e automação de processos operacionais no marketing de influência: um estudo aplicado à Grape Tecnologia.

Projeto acadêmico de Análise e Desenvolvimento de Sistemas, alinhado ao ODS 8 (Trabalho Decente e Crescimento Econômico), meta 8.2.

## Objetivo

Centralizar o cadastro de perfis de influenciadores e evitar duplicidades, reduzindo retrabalho na curadoria.

## Escopo inicial

| ID | Requisito |
| --- | --- |
| RF01 | Autenticação de usuários autorizados |
| RF02 | Cadastro de influenciadores |
| RF03 | Impedir duplicidade por username normalizado e rede social |

## Protótipo navegável

O arquivo [prototipo/index.html](prototipo/index.html) contém as três telas da experiência prática: entrada, cadastro e resultado (sucesso ou duplicidade).

Para executar, clone este repositório ou faça o download do arquivo e abra-o em um navegador moderno. Utilize apenas os dados fictícios de demonstração exibidos na interface. Para testar a duplicidade, cadastre o mesmo username na mesma rede social novamente.

**Estado atual:** protótipo em HTML, CSS e JavaScript, com autenticação simulada e base de demonstração local à execução. Não é um sistema de produção e não oferece autenticação real nem persistência remota.

## Arquitetura planejada para o MVP

- Apresentação: Angular 21 e TypeScript, Angular Material e Reactive Forms.
- Regras de negócio: serviços Angular e validações no servidor/banco.
- Persistência: PostgreSQL gerenciado pelo Supabase, Supabase Auth e Supabase JS.
- Implantação web prevista: Vercel, conforme as condições do plano aplicável.

A implementação definitiva deverá validar entradas no servidor, garantir unicidade no banco, aplicar autorização por operação e políticas RLS, além de testar acessibilidade e desempenho. Não inclua credenciais reais ou dados pessoais neste repositório público.

## Próximas etapas

1. Implementar a estrutura Angular e integrar um ambiente de teste separado do sistema de produção.
2. Implementar RF01–RF03 e os controles de segurança.
3. Executar testes funcionais, de acessibilidade, desempenho e validação com representante externo.
4. Documentar as evidências reais obtidas.

Campanhas, tarefas, dashboard, integrações externas e pagamentos ficam fora do recorte inicial.
