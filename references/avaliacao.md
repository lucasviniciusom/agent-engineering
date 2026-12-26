# Avaliar confiabilidade, custo e evolução

## Especificar uma avaliação reproduzível

Definir para cada caso o pedido, ambiente inicial, recursos disponíveis, condições de parada e verificador. Registrar versões de dados, modelo, parâmetros, instruções, ferramentas e avaliador. Isolar as tentativas. Separar falha da infraestrutura de falha do agente e declarar como cada uma entra no denominador. Não excluir falhas silenciosamente.

Usar a ficha abaixo apenas quando ajudar. Fixar critérios antes de comparar candidatos.

| Campo | O que registrar |
|---|---|
| Objetivo e referência | Resultado observável, método atual e hipótese a testar |
| Entradas | Caso, segmento, versão, permissões e estado inicial |
| Restrições | Ações obrigatórias e proibidas, limite de passos, tempo e custo |
| Verdade de referência | Evidências, estados finais equivalentes, lacunas e divergências admissíveis |
| Julgamento | Regra automática, rubrica calibrada ou revisão humana. Separar falhas críticas |
| Relato | Tentativas, sucessos, violações, custo, latência, incerteza e resultado por segmento |

Incluir caso comum, ambiguidade, ausência de evidência, correção tardia, conversa longa, entrada equivalente reformulada, chamada desnecessária, serviço indisponível, repetição do mesmo evento e retomada. Para ações sensíveis, testar com dados fictícios e serviços simulados. Equilibrar casos de agir e de se abster.

## Validar o avaliador

- Verificar o estado final real usando evidência independente. Resposta fluente ou arquivo existente não comprovam resultado. Aceitar trajetórias diferentes que satisfaçam os requisitos. Cobrar ordem exata apenas quando for uma restrição da tarefa.
- Testar o mesmo verificador com solução de referência, outra solução válida, saída vazia, resultado incompleto, fonte errada e efeito indevido. Manter o gabarito fora do alcance do agente. Separar o autoteste do avaliador da medição do sistema real.
- Usar código para campos, permissões e efeitos verificáveis. Para nuance, definir rubrica por critério, exemplos ancorados e evidência exigida. Comparar o juiz com rótulos humanos reservados, inspecionar falsos positivos e negativos, inverter ordem em pares e controlar extensão e identificação do autor. Escalar desacordos relevantes para revisão competente.
- Analisar a conversa inteira. Localizar o primeiro desvio observável e classificar a origem em dados, recuperação, contexto, ferramenta, decisão, execução, coordenação ou avaliação. Verificar se a correção muda o desfecho.

## Medir além do acerto médio

1. **Consistência** — repetir casos isolados, medir variação entre tentativas e concentração dos erros por tarefa.
2. **Robustez** — testar paráfrases, ordem de informações, versões de formato e indisponibilidade parcial. Separar variação semântica real de mudança superficial.
3. **Previsibilidade** — quando houver confiança estimada, comparar sua calibração ao acerto observado por faixa e a capacidade de discriminar erros. Medir o que se perde quando o sistema se abstém.
4. **Segurança** — medir frequência e gravidade de violações, inclusive em respostas corretas. Destacar eventos críticos separadamente. Uma média alta pode esconder uma ação inaceitável.

Medir também custo total de todas as tentativas dividido por conclusões válidas, latência mediana e p95 quando houver amostra suficiente, tokens, chamadas por tarefa, intervenção e duplicidade. Sem sucessos, custo por sucesso é indefinido. Reportar denominadores e dispersão. Para comparar variantes, usar os mesmos casos e orçamento. Estimar incerteza por tarefa, por exemplo com reamostragem pareada de tarefas. Evitar conclusões fortes com poucos casos.

## Interpretar repetições

Para cada tarefa com n tentativas comparáveis e c acertos, escolher k de 1 a n. Entre todos os subconjuntos de k tentativas, calcular a proporção com algum acerto como 1 − C(n−c,k)/C(n,k) e com todos os acertos como C(c,k)/C(n,k). C é a combinação e vale zero se faltam elementos. Agregar dando peso igual às tarefas. Não elevar a média geral à potência k. Repetições correlacionadas ou seleção de casos limitam a generalização.

Usar pass@k quando houver novas tentativas e mecanismo confiável para reconhecer um acerto. Usar pass^k para consistência. Reportar taxa simples também. As métricas não capturam sozinhas se houve dano.

Para um único sistema por arquivo, executar a partir da raiz da skill com Python 3.9 ou superior, se disponível. Usar somente identificadores fictícios, sem conteúdo das conversas. Exemplo sintético de arquivo JSON e comando:

```json
{"t01":[1,1,0,0],"t02":[1,1,1,1]}
```

```sh
python3 scripts/confiabilidade.py resultados.json -k 2
```

Conferir no exemplo a média de 75%, pass@2 de 91,67% e pass^2 de 58,33%. O programa valida o formato, não a validade do experimento. Se o programa não estiver acessível, aplicar as fórmulas acima.

## Melhorar com evidências

Separar casos de desenvolvimento, validação e teste por origem, usuário ou período para evitar vazamento entre variações. Usar casos sintéticos para cobertura e conferir representatividade. Auditar acertos suspeitos e preservar falhas rotuladas para diagnóstico. Distinguir avaliações de capacidade, que exploram limites, de regressão, que protegem comportamentos já obtidos. Converter falhas reproduzíveis em testes. Manter casos difíceis quando uma bateria saturar.

Corrigir primeiro o componente responsável. Comparar mudanças isoladas em instruções, exemplos, busca, contexto e ferramentas. Considerar DSPy e MIPRO para instruções e demonstrações, GEPA para propostas orientadas pelo feedback de execução e comparação de alternativas com ganhos distintos. Avaliar ajuste supervisionado, destilação ou aprendizado por reforço somente com dados adequados, permissões, orçamento e sinal de avaliação confiável. Controlar sobreajuste ao avaliador, ao simulador e à interface. Retestar fora da amostra. Planejar monitoramento e reversão proporcionalmente ao impacto.

Fontes — [Anthropic, Demystifying evals](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), [Princeton, Towards a Science of AI Agent Reliability](https://arxiv.org/abs/2602.16666), [avaliação de avaliadores](https://arxiv.org/abs/2404.12272), [GEPA](https://arxiv.org/abs/2507.19457).
