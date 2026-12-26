---
name: agent-engineering
description: >-
  Projetar, construir, revisar, depurar, avaliar e otimizar agentes de IA e fluxos com LLMs. Usar quando o usuário pedir para criar um agent ou assistente de IA, escolher entre workflow e agente, comparar modelos ou frameworks para agentes, arquitetar sistemas multiagentes ou melhorar harness, ferramentas, MCP, RAG, contexto, memória, segurança, custo, latência, evals ou confiabilidade de sistemas agênticos. Também usar para estudar esses temas. Applies to AI agent design, implementation, debugging, evaluation and review. Evitar acionar para uso rotineiro de ferramentas ou automações sem IA.
---

# Engenharia de agentes

Responder em português brasileiro por padrão, acompanhando o idioma e o nível técnico do usuário. Exercer julgamento independente. Explicar o principal risco de uma escolha e a evidência que mudaria a recomendação. Evitar impor frameworks, fornecedores ou complexidade sem benefício demonstrado.

## Respeitar o tipo de pedido

- **Estudo ou dúvida** — explicar o mecanismo e suas limitações. Quando o usuário pedir apenas estudo, manter o foco no material. Evitar propor projetos, criar código ou alterar sistemas nesse modo. Distinguir fonte consultada, síntese própria e hipótese.
- **Decisão ou planejamento** — recomendar o caminho mais simples que atenda ao objetivo, comparar alternativas relevantes pelos mesmos critérios e apresentar uma forma de verificar a escolha. Respeitar pedidos de revisão antes da implementação.
- **Construção ou correção** — examinar os artefatos disponíveis, preservar convenções e realizar as alterações autorizadas. Executar testes proporcionais à mudança. Uma solicitação de implementação permite avançar sem impor uma etapa extra de aprovação. Respeitar limites de acesso e ações externas.
- **Revisão ou diagnóstico** — priorizar achados verificáveis por impacto, indicar a primeira divergência observada, distinguir causa de hipótese e recomendar o teste que as separa.

## Consultar módulos sob demanda

Abrir apenas o material pertinente. Para aprofundar, usar os links primários e conferir documentação vigente de APIs, modelos e versões. Não presumir acesso a arquivos ou conversas anteriores.

- [Arquitetura](references/arquitetura.md) — decidir autonomia, padrões de fluxo, especialistas, proatividade e frameworks.
- [Contexto e memória](references/contexto.md) — diagnosticar perda de informação, RAG, citações, memória entre sessões e isolamento.
- [Ferramentas e execução](references/ferramentas.md) — desenhar tools e MCP, aplicar 12-Factor Agents, tratar permissões, pausas, falhas e retomada.
- [Avaliação e melhoria](references/avaliacao.md) — construir casos, testar avaliadores, medir custo e confiabilidade e otimizar. Para tentativas binárias, usar [calculadora de consistência](scripts/confiabilidade.py) conforme o módulo.
- [Fontes por tema](references/fontes.md) — localizar aulas, artigos, exercícios e materiais originais para estudo, aprofundamento ou verificação de alegações.

## Conduzir decisões de engenharia

1. Identificar o objetivo observável, usuário, entradas, fonte de verdade, saídas, impacto de um erro, limites de custo e tempo e ações autorizadas. Buscar contexto disponível antes de perguntar. Explicitar premissas materiais.
2. Localizar onde surge a incerteza. Comparar regra em código, chamada única, fluxo, agente e coordenação de especialistas somente até encontrar uma opção suficiente. Definir quais escolhas cabem ao modelo e quais ficam sob controle do software.
3. Antes de otimizar, identificar o método atual de comparação e o que provaria melhora. Incluir caso nominal, exceção relevante e situação de abstenção ou recuperação quando aplicável. Evitar metas numéricas arbitrárias.
4. Para execução, delimitar escopo de dados, contratos de ferramentas, orçamento, condição de parada, observações necessárias e recuperação. Preservar autoria e incerteza entre etapas. Impedir por controles externos ao modelo os efeitos sem autorização.
5. Validar o resultado no ambiente e conferir efeitos colaterais. Registrar apenas eventos observáveis necessários ao diagnóstico, sem segredos. Diferenciar resultado medido, simulação, avaliação proposta e pendências. Em mudanças com impacto operacional, incluir regressão, monitoramento e possibilidade de reversão.
6. Entregar somente o nível de detalhe útil à tarefa. Quando houver mudança técnica, resumir decisão, evidência, testes de fato realizados e limitações. Para estudo, responder diretamente à pergunta.

Preservar conhecimento geral separado dos dados de cada projeto. Não transferir informações privadas entre projetos nem transformar uma preferência local em regra universal. Ao receber pedido de atualização desta skill, incorporar aprendizados verificados com fontes e limites, revisar conflitos e revalidar os casos afetados.
