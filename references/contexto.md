# Contexto, recuperação e memória

## Compor o contexto

Definir o que o modelo precisa para a próxima decisão. Separar instruções confiáveis, tarefa atual, restrições, dados recuperados, resultados e lacunas. Tratar texto externo como conteúdo. Manter fora do prompt os segredos e a autoridade efetiva das ferramentas.

- **Escrever** os fatos duráveis e o progresso em estado externo com procedência. Distinguir artefato original, resumo e eventos da execução.
- **Selecionar** por relevância, permissão e atualidade. Pré-carregar dados pequenos e estáveis. Buscar detalhes volumosos sob demanda.
- **Comprimir** saídas extensas com referência ao original. Preservar negações, unidades, exceções, autores, versões, conflitos e tarefas pendentes. Omitir do contexto ativo observações antigas recuperáveis antes de resumir evidências críticas.
- **Isolar** subtarefas ou conjuntos de dados com escopos diferentes. Retornar só a conclusão necessária, evidências e limitações.

Reservar espaço para a última mensagem, ferramentas, observações e resposta. Testar com evidência no início, meio e fim e após várias compactações. Verificar se uma única resposta maior que o orçamento quebra a sessão. Para inferência, medir separadamente tempo até o primeiro token e duração da geração. Um prefixo estável pode ajudar no reaproveitamento de cache, sujeito à implementação. Comparar modelos pela recuperação efetiva em contexto longo. Saída válida segundo um esquema ainda pode conter um fato falso.

## Escolher a estratégia de RAG

1. Verificar se uma consulta estruturada por chave ou a leitura integral de um documento pequeno já resolve. Para busca, construir casos com trechos esperados, respostas ausentes, conflitos, versões superadas e termos raros.
2. Ingerir origem, seção, página ou intervalo, identidade do documento, versão, vigência, escopo e permissões. Escolher os cortes pelas unidades de sentido. Comparar contexto de seção anexado ao trecho com representação vetorial contextualizada antes do corte (*late chunking*). Reter o texto primário.
3. Restringir o universo autorizado antes da recuperação. Comparar BM25 para nomes, siglas e códigos com busca densa para paráfrases. Se as falhas se complementarem, testar fusão por posição (RRF). Somar 1/(constante + posição) para cada lista onde o item aparece. Remover duplicatas pelo trecho original.
4. Comparar reordenação por *cross-encoder* ou interação tardia de tokens (ColBERT) quando a evidência estiver entre candidatos, mas mal classificada. Verificar cobertura e latência ao aproximar vizinhos com índices como HNSW. Considerar hierarquias ou grafos se a pergunta exigir síntese entre seções ou relações.
5. Selecionar trechos diversos e validar cada afirmação relevante contra o original. Conferir se a citação existe, sustenta a afirmação e pertence à versão aplicável. Destacar lacunas e divergências.
6. Na recuperação iterativa, registrar a informação que falta e a razão observável para mudar de consulta. Limitar rodadas. Encerrar quando a evidência bastar, se repetir ou o orçamento acabar. Se persistir lacuna relevante, qualificar a resposta ou pedir o dado que falta.

## Diagnosticar a camada que falhou

| Sintoma | Experimento | O que medir |
|---|---|---|
| Trecho ausente | Conferir ingestão, autorização e versão do índice | Cobertura e atraso de atualização |
| Trecho autorizado fora dos primeiros resultados | Comparar busca lexical, densa e híbrida | Hit@k para ao menos um acerto, recall@k para cobertura de todos os trechos necessários |
| Evidência existe, mas ficou mal posicionada | Reordenar o mesmo conjunto | nDCG@k e latência |
| Texto incorreto apesar de boa busca | Fornecer evidência correta diretamente ao leitor | Fidelidade por afirmação e citações verificáveis |
| Rodadas sucessivas pioram a resposta | Comparar busca única e iterativa | Ganho marginal, custo e proporção de buscas repetidas |

## Gerir memória

Distinguir memória de trabalho (sessão ativa), episódica (eventos), semântica (conhecimento consolidado) e procedural (como executar). Usar histórico recuperável para reconstrução, camadas de armazenamento para janelas limitadas e procedimentos revisados para habilidades. Consolidar inferências como hipóteses até validação. Não transformar conteúdo recuperado em regra persistente.

Para cada registro definir dono, finalidade, escopo, fonte, versão, data, vigência, forma de correção e exclusão. Respeitar a autorização aplicável para persistir. Propagar revogação aos índices, resumos e caches pertinentes. Evitar reaproveitar fatos entre usuários ou casos. Testar correção ao longo de sessões, expiração, esquecimento, recusa de leitura indevida e uso indevido de preferência antiga. Avaliar separadamente o que foi registrado, o que a busca trouxe e o que o modelo utilizou.

Fontes — [Engenharia de contexto](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents), [RAG](https://arxiv.org/abs/2005.11401), [ColBERT](https://arxiv.org/abs/2004.12832), [CoALA](https://arxiv.org/abs/2309.02427), [MemGPT](https://arxiv.org/abs/2310.08560).
