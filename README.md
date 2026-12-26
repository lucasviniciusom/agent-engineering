# Engenharia de Agentes

Skill em português para decidir quando usar um agente de IA, desenhar a execução e testar se o sistema cumpre o que promete. Funciona como guia de trabalho para assistentes compatíveis com `SKILL.md` e independe de um framework específico.

## Como usar

Clone o repositório para uma pasta chamada `agent-engineering` no diretório de skills da sua ferramenta, preservando a estrutura dos arquivos. O ponto de entrada é [SKILL.md](SKILL.md). A ativação automática depende da ferramenta e de suas configurações.

Experimente pedir uma análise como esta.

> Use a skill agent-engineering para decidir se classificar pedidos por categoria e aplicar uma tabela de regras exige um agente. Compare as alternativas, indique como lidar com entradas incompletas e proponha testes. Ainda não implemente.

A skill distingue estudo, planejamento, implementação e revisão. Cada pedido direciona a consulta aos módulos pertinentes.

| Módulo | Pergunta que orienta a análise |
| --- | --- |
| [Arquitetura](references/arquitetura.md) | Quais decisões exigem autonomia e quando compensa dividir o trabalho? |
| [Contexto e memória](references/contexto.md) | Como localizar a origem de uma falha de busca, interpretação ou memória? |
| [Ferramentas e execução](references/ferramentas.md) | Como integrar ferramentas e MCP, controlar permissões e retomar com segurança? |
| [Avaliação e melhoria](references/avaliacao.md) | Como medir o resultado, a consistência, o custo e as regressões? |
| [Fontes e leituras](references/fontes.md) | Onde consultar as aulas, os artigos e a documentação original? |

## Medir consistência

O [script de confiabilidade](scripts/confiabilidade.py) usa Python 3.9 ou superior e apenas a biblioteca padrão. Ele calcula métricas a partir de resultados já classificados. Cada chave representa uma tarefa e cada valor da lista representa uma tentativa, com 1 para sucesso e 0 para falha.

Salve o exemplo fictício em `resultados.json`.

```json
{
  "t01": [1, 1, 0, 0],
  "t02": [1, 1, 1, 1]
}
```

Execute na raiz do repositório.

```sh
python3 scripts/confiabilidade.py resultados.json -k 2
```

| Métrica | Interpretação | Resultado do exemplo |
| --- | --- | ---: |
| Taxa média | Média das taxas de acerto por tarefa | 75,00% |
| `pass@2` | Pelo menos um acerto no par | 91,67% |
| `pass^2` | Dois acertos no par | 58,33% |

O cálculo considera todos os pares possíveis dentro de cada tarefa e dá peso igual a cada tarefa. Escolha um valor de `k` que não ultrapasse a quantidade de tentativas de nenhuma delas. O resultado mede o comportamento observado na amostra. Para avaliar o uso em produção, examine também falhas críticas, custo e latência.

## Referências

Síntese independente de materiais públicos de Stanford CS329Z, Anthropic, HumanLayer, Model Context Protocol e pesquisadores de confiabilidade de agentes. O [índice de fontes](references/fontes.md) remete aos materiais originais. Os autores e instituições citados não são responsáveis por esta skill.
