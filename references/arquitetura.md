# Decidir quanta autonomia vale a pena

## Escolher a menor solução que satisfaça os requisitos

Identificar qual decisão depende de informação ainda desconhecida. Começar pelo caminho mais simples que alcance o resultado e comparar com a alternativa mais próxima usando as mesmas entradas, limites, permissões e critérios de sucesso.

| Evidência na tarefa | Primeira opção | Sinal para mudar |
|---|---|---|
| Regras estáveis e entradas estruturadas | Lógica convencional | Parte essencial exige interpretação de conteúdo livre |
| Extração, classificação ou síntese com dados disponíveis | Uma chamada ao modelo com esquema de saída e validação | Evidências faltam ou há etapas distintas com falhas independentes |
| Fontes externas, mutáveis ou privadas | Consulta direta ou recuperação com origem verificável | O resultado muda qual fonte investigar em seguida |
| Etapas e exceções enumeráveis | Fluxo controlado por código com chamadas de IA pontuais | A sequência precisa ser redescoberta a cada observação |
| Problema aberto com retorno verificável do ambiente | Um agente com orçamento e critérios de parada | Subtarefas independentes ganham qualidade ou tempo com isolamento |
| Trabalho separável com contextos ou permissões distintos | Especialistas coordenados | Se a sincronização consumir o ganho, simplificar a coordenação |

Distinguir complexidade de autonomia. Classificar um pedido entre dez rotas predefinidas ainda é um fluxo. Um agente pode operar dentro de apenas uma etapa. Para um processo que exige revisão, manter esse controle fora das decisões livres do modelo. Se o usuário já escolheu a arquitetura, trabalhar dentro do escopo e explicar apenas riscos materiais.

## Selecionar padrões pelo problema

- **Encadear** quando cada etapa tiver entrada e saída verificáveis. Interromper a propagação de resultados inválidos.
- **Rotear** quando categorias distintas tiverem tratamentos melhores e a classificação puder ser verificada. Incluir uma saída para ambiguidade. Medir erros por rota.
- **Paralelizar** consultas independentes ou colher avaliações diversas. Deduplicar resultados e preservar divergências. Votos correlacionados não constituem evidências independentes.
- **Orquestrar e distribuir** quando as subtarefas surgirem durante a análise. Definir quem divide, quem possui cada entrega, quem combina e quando encerrar.
- **Gerar e revisar** quando existir uma rubrica que discrimine melhorias. Encerrar por sucesso, orçamento ou falta de avanço. Medir se a revisão melhora o resultado em relação a uma única geração.
- **Intercalar ação e observação (ReAct)** se cada resultado orientar o próximo passo. No planejamento antecipado, representar dependências e replanejar quando uma premissa cair. Usar feedback sobre falhas verificadas para correções específicas (Reflexion). Reservar ações em código (CodeAct) para ambientes apropriados e isolados.

## Separar especialização de coordenação

Distinguir papéis disponíveis na interface, sessões de execução e modelos subjacentes. Vários papéis podem compartilhar um motor. Usar um coordenador central para dependências e auditoria, execução independente para tarefas separáveis, transferência direta para mudança de responsável e coordenação descentralizada apenas com regras claras de término e conflito.

Especificar cada transferência com objetivo, escopo autorizado, responsável, entradas com origem e versão, resultado esperado, incertezas, pendências e limite. Transferir apenas dados necessários. Preservar a diferença entre observação, relato, inferência e fato verificado. Um resumo repetido por outro agente continua com a mesma fonte.

Manter registro de tarefas com dependências, versão, responsável pela escrita e condição de conclusão. Isolar alterações simultâneas. Se duas versões competirem, apontar conflito em vez de aceitar automaticamente a última. Limitar profundidade, número de transferências e custo total inclusive de subtarefas.

Classificar falhas em desenho do sistema, desalinhamento entre agentes e verificação. Para localizar a causa, repetir o mesmo caso com contexto comum controlado, com uma única instância e com transferência validada. Separar ganhos de paralelismo dos ganhos de gastar mais tokens.

## Selecionar tecnologia sem presumir fornecedor

Considerar código simples para sequências curtas, grafos de estado como LangGraph para rotas e retomadas, DSPy para programas com contratos e otimização por métricas e mecanismos de execução durável como Temporal para processos longos. Verificar recursos e versões antes de decidir. Comparar custo de manutenção, visibilidade das chamadas, portabilidade do estado, suporte a testes e requisitos de operação. Medir o efeito do modelo separadamente do efeito do ambiente de execução.

## Avaliar proatividade

Separar observar, estimar necessidade, escolher momento e decidir o grau de ação. Prever a próxima ação do usuário não estabelece autorização. Comparar sugerir agora, sugerir depois e permanecer em silêncio. Considerar benefício esperado, custo da interrupção e impacto de omitir ajuda. Medir relevância da sugestão e oportunidade separadamente, incluindo falsos alertas, repetições e intervenções evitáveis. Usar sinais mínimos, consentidos e revogáveis. Evitar inferências sensíveis e exposição de terceiros.

Fontes essenciais — [Anthropic, Building effective agents](https://www.anthropic.com/research/building-effective-agents), [MAST](https://arxiv.org/abs/2503.13657), [Scaling Agent Systems](https://arxiv.org/abs/2512.08296), [GUM](https://arxiv.org/abs/2505.10831).
