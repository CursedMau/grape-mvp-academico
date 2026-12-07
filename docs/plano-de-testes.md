# Plano de testes e validação

## Protótipo (dados fictícios)

| Caso | Tarefa | Resultado esperado | Limite |
| --- | --- | --- | --- |
| T01 | Acessar com os dados de demonstração | Formulário de cadastro exibido | 60 s |
| T02 | Cadastrar perfil fictício ainda inexistente | Confirmação de sucesso | 120 s |
| T03 | Repetir o username e a rede social de T02 e interpretar o alerta | Duplicidade informada, sem novo cadastro; retorno ao formulário disponível | 60 s para interpretar o alerta |

Registre início/fim, resultado, erros, ajuda recebida e observações. Não registre credenciais reais. Meça T01 desde a autorização até o formulário, T02 desde o início do preenchimento até a confirmação e T03 desde a exibição do alerta até a interpretação correta.

Satisfação: "Considerando a facilidade de navegação, clareza das informações e execução das tarefas, qual é seu nível de satisfação geral?" Escala 1 (muito insatisfeito) a 5 (muito satisfeito).

Aceito: 3/3 tarefas sem auxílio, dentro dos limites, nota >= 4 e nenhuma falha crítica. Aceito com ajustes: tarefas essenciais concluídas sem falha crítica, mas com desvios de tempo, ajuda ou satisfação. Não aceito: falha em função central, perda de dados, duplicidade criada ou alerta inacessível.

## Implementação definitiva (planejada)

- Autenticação válida e inválida; autorização direta na API; logout e validade de tokens.
- Rejeição de entrada inválida no servidor; conteúdo HTML tratado como texto ou rejeitado.
- Inserção simultânea da mesma combinação username/rede: apenas um registro.
- Verificação de RLS, ausência de chaves privilegiadas no cliente e mensagens sem segredos.
- Teclado, foco, contraste, ampliação a 200% e leitor de tela nos fluxos principais.
- Desempenho: Chrome, notebook equivalente a i3/4 GB, 4 Mbps download, 1 Mbps upload, 150 ms de latência, 1000 registros fictícios, uma execução de aquecimento e cinco medições com cache controlado; mediana <= 5 s para o formulário interativo.

## Evidências

Conservar versão/commit, data, ambiente, tempos, resultados, nota e comentários autorizados do representante. Corrigir falhas críticas e repetir os testes pertinentes.

Este arquivo é um plano: não afirma que testes ou validações com público externo já ocorreram.
