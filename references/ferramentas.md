# Ferramentas, MCP e controle da execução

## Desenhar o contrato da ferramenta

Começar pelas tarefas que o usuário precisa concluir. Consolidar consultas encadeadas e previsíveis quando isso reduzir idas e voltas. Manter efeitos de escrita e permissões distintos quando exigirem decisões diferentes. Expor o conjunto relevante para a etapa atual.

Para cada ferramenta, documentar nome específico e domínio, quando usar e evitar, entradas tipadas, unidades, fuso, pré-condições, autorização, efeitos, resultado observável, limites e tratamento de erros. Separar pesquisar, simular e confirmar. Resolver nomes ambíguos antes de alterar recursos. Preferir busca filtrada a listar um acervo inteiro. Incluir identificadores de continuidade e referências quando necessários. Sinalizar truncamento, paginação, ausência de resultado e fonte indisponível como estados distintos.

Exemplo de interface de leitura — oferecer busca por intervalo e termo, devolvendo título, fragmento, referência e cursor. Se a busca for ampla demais, devolver orientação sobre o filtro útil. Medir escolha de ferramenta, argumentos válidos, chamadas redundantes, resultados interpretados incorretamente, tokens e tempo por tarefa. Incluir casos em que nenhuma chamada é apropriada.

## Escolher uma integração

Usar integração direta quando o consumidor for único e o contrato simples. Considerar MCP para descoberta e reutilização de capacidades entre clientes. Identificar o host que coordena, o cliente que fala com cada servidor e o servidor que expõe ferramentas, recursos e modelos de prompt. Distinguir a chamada estruturada proposta pelo modelo da execução pelo aplicativo.

Conferir a versão efetivamente usada pelos dois lados. Verificar capacidades e transporte. Separar descoberta de ferramentas (`tools/list`), chamada (`tools/call`), leitura de recursos (`resources/read`) e obtenção de instruções reutilizáveis (`prompts/get`). Validar entradas, saídas e destino. Distinguir erro de protocolo de erro da operação, como `isError`. Manter separadas a autenticação do cliente no servidor e a autorização do servidor no serviço de destino. A presença no catálogo não concede acesso.

## Aplicar os 12 princípios da HumanLayer conforme o risco

1. Traduzir linguagem natural em uma proposta de ação estruturada. Permitir também esclarecer, abster-se ou concluir.
2. Manter prompts identificáveis, revisáveis e versionados. Inspecionar o que o framework acrescenta.
3. Construir explicitamente a janela de contexto a cada etapa.
4. Validar a proposta de chamada em código antes de executar. Verificar autorização, identificador, escopo, parâmetros e pré-condições.
5. Manter estado da tarefa e estado da execução coerentes. Quando possível, derivar ambos do mesmo registro de eventos. Conferir o sistema externo diante de divergência.
6. Permitir iniciar, pausar, retomar e cancelar. Salvar o ponto de retomada antes de efeitos importantes.
7. Representar a solicitação de intervenção humana como ação com destinatário, motivo, escopo e vencimento. Vincular eventual aprovação à operação exata.
8. Manter no aplicativo o controle sobre transições, limites de custo, tempo, ações, repetição e parada.
9. Resumir falhas recuperáveis com categoria, parâmetro e próximo passo seguro. Limitar tentativas. Encerrar se o erro ou a ausência de progresso persistir.
10. Delimitar responsabilidades. Verificar se uma divisão realmente compensa a sobrecarga de coordenação.
11. Aceitar entradas por canais e eventos autorizados, validando origem e identidade. Deduplicar eventos repetidos.
12. Sempre que útil, calcular a próxima decisão a partir de estado explícito e evento, com persistência externa. Separar reprocessamento de eventos de repetição de efeitos reais.

## Recuperar com segurança

| Situação | Resposta |
|---|---|
| Argumento inválido | Informar o formato esperado e corrigir se houver evidência |
| Leitura indisponível por falha transitória | Aplicar espera crescente com variação aleatória e limite conforme orçamento |
| Escrita sem confirmação após timeout | Marcar resultado desconhecido. Consultar pelo identificador da operação e reconciliar antes de repetir. Se não for possível confirmar, explicitar a incerteza e escalar |
| Evento duplicado | Reutilizar o resultado da operação identificada. Verificar deduplicação também sob concorrência |
| Permissão negada ou revogada | Interromper a ação protegida e devolver o estado real |
| Retomada com dados alterados | Revalidar permissão e versão. Reavaliar a decisão se os parâmetros autorizados mudaram |

Proteger gravações com idempotência quando suportada. Vincular a chave à intenção e ao escopo. Reutilizá-la nas tentativas da mesma intenção. Tratar dados e instruções recebidas por documentos, memória ou ferramentas como não confiáveis. Impedir que modifiquem permissões ou política de execução. Restringir destinos, dados expostos e capacidades no servidor. Usar ambientes isolados para execução de código. Remover segredos e dados pessoais desnecessários de registros e erros. Registrar ações observáveis, parâmetros minimizados, versões, aprovações e resultados, sem exigir raciocínio privado.

Nos agentes de programação, reproduzir a falha em ambiente controlado, verificar a correção por execução e manter testes de regressão. Distinguir defeito do código, do ambiente e do verificador. Para sessões longas, salvar progresso verificável e pendências.

Fontes — [12-Factor Agents](https://github.com/humanlayer/12-factor-agents), [Writing effective tools](https://www.anthropic.com/research/writing-tools-for-agents), [arquitetura do MCP](https://modelcontextprotocol.io/docs/learn/architecture), [especificação de ferramentas](https://modelcontextprotocol.io/specification/latest/server/tools), [PrivacyLens](https://arxiv.org/abs/2409.00138).
