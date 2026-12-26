# Fontes para estudo e verificação

Usar esta seleção como índice de consulta. Tratar resultados experimentais como dependentes do modelo, conjunto de dados e protocolo. Verificar a fonte antes de citar números. Distinguir gravação, slide, texto primário e recomendação própria. Para protocolos em produção conferir a especificação vigente, pois a leitura da disciplina registra uma versão histórica.

## Engenharia aplicada

- [Anthropic · escolha entre fluxos e agentes](https://www.anthropic.com/research/building-effective-agents) e [desenho de ferramentas](https://www.anthropic.com/research/writing-tools-for-agents).
- [MCP · arquitetura](https://modelcontextprotocol.io/docs/learn/architecture) e [contrato de ferramentas](https://modelcontextprotocol.io/specification/latest/server/tools).
- [HumanLayer · 12-Factor Agents](https://github.com/humanlayer/12-factor-agents). Tratar como princípios de engenharia, com adaptações conforme o risco.
- [Anthropic · avaliações](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) e [Princeton · dimensões da confiabilidade](https://arxiv.org/abs/2602.16666).

## Stanford CS329Z · Engineering AI Agents · 2026

Consultar a [grade oficial](https://cs329z.stanford.edu/), o [notebook de frameworks](https://github.com/cs329z/lecture5-frameworks), o [exercício de construção do ambiente de execução](https://github.com/cs329z/assignment1-harness), o [exercício de avaliação](https://github.com/cs329z/assignment2-evals), os [critérios de projeto](https://cs329z.stanford.edu/project.html) e as [apresentações dos alunos](https://cs329z.stanford.edu/paper-videos.html). Para MemAgent, consultar o [artigo](https://arxiv.org/abs/2507.02259).

Usar a ordem do calendário, que inclui os convidados. A numeração dos vídeos das aulas regulares difere da dos encontros. Os números na última coluna remetem à bibliografia abaixo.

| Encontro | Tema e gravação original | Slides | Leituras |
|---|---|---|---|
| 1 | [Fundamentos e confiabilidade](https://www.youtube.com/watch?v=DGI4vucR71w) | [PDF](https://web.stanford.edu/class/cs329z/slides/lecture01.pdf) | 1, 2, 3 |
| 2 | [Modelos, inferência e contexto](https://www.youtube.com/watch?v=Vr1NzH8bT44) | [PDF](https://web.stanford.edu/class/cs329z/slides/lecture02.pdf) | 4, 5, 6 |
| 3 | [Recuperação, ranking e RAG](https://www.youtube.com/watch?v=psLc-46GqY0) | [PDF](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf) | 7, 8, 9 |
| 4 | [Tools, function calling e MCP](https://www.youtube.com/watch?v=s0S38lz6O7M) | [PDF](https://web.stanford.edu/class/cs329z/slides/lecture04.pdf) | 10, 11, 12 |
| 5 | [Frameworks, orquestração e custos](https://www.youtube.com/watch?v=q0Q-Hy8TTps) | [PDF](https://web.stanford.edu/class/cs329z/slides/lecture05.pdf) | 13, 14, 15 |
| 6 | [Padrões de decisão e ação](https://www.youtube.com/watch?v=JC_pLC5EX_w) | [PDF](https://web.stanford.edu/class/cs329z/slides/lecture06.pdf) | 16, 17, 18, 19, 20 |
| 7 | [Arquiteturas de memória](https://www.youtube.com/watch?v=qh5tP6PBZ6U) | [PDF](https://web.stanford.edu/class/cs329z/slides/lecture07.pdf) | 21, 22, 23 |
| 8 | [Coordenação e falhas multiagentes](https://www.youtube.com/watch?v=TlX_ft_PQIM) | [PDF](https://web.stanford.edu/class/cs329z/slides/lecture08.pdf) | 24, 25, 26 |
| 9 | [Otimização de contexto e pesos](https://www.youtube.com/watch?v=e_m99aR7_3Q) | [PDF](https://web.stanford.edu/class/cs329z/slides/lecture09.pdf) | 27, 28, 29 |
| 10 | [Terminal-Bench · verificação no ambiente](https://www.youtube.com/watch?v=7GW-9ug2nvw) | [PDF](https://web.stanford.edu/class/cs329z/slides/lecture10.pdf) | 30, 31 |
| 11 | [Dados, simulação e feedback](https://www.youtube.com/watch?v=HbgZFwWj4vY) | [PDF](https://web.stanford.edu/class/cs329z/slides/lecture11.pdf) | 32, 33 |
| 12 | [Seleção e qualidade de dados](https://www.youtube.com/watch?v=y2cwbmOy12U) | [PDF](https://web.stanford.edu/class/cs329z/slides/lecture12.pdf) | 34, 35, 36 |
| 13 | [Desenho de avaliações](https://www.youtube.com/watch?v=_iVIugwpiUI) | [PDF](https://web.stanford.edu/class/cs329z/slides/lecture13.pdf) | 37, 38, 39 |
| 14 | [Andrew Ng · análise de erros](https://www.youtube.com/watch?v=aDHf1r6ZZRA) | — | — |
| 15 | [Juízes, vieses e repetibilidade](https://www.youtube.com/watch?v=J61-q-mk9y0) | [PDF](https://web.stanford.edu/class/cs329z/slides/lecture15.pdf) | 40, 41, 42, 43 |
| 16 | [SWE-bench · tarefas reais e testes](https://www.youtube.com/watch?v=heiGKFgvJvk) | — | 44 |
| 17 | [Segurança, privacidade e supervisão](https://www.youtube.com/watch?v=svGRZtwuUs4) | [PDF](https://web.stanford.edu/class/cs329z/slides/lecture17.pdf) | 45, 46, 47, 48, 49, 50 |
| 18 | [Agentes de programação](https://www.youtube.com/watch?v=kx6314HoVPI) | [PDF](https://web.stanford.edu/class/cs329z/slides/lecture18.pdf) | 51, 52, 53, 54 |
| 19 | [Proatividade e oportunidade](https://www.youtube.com/watch?v=qGPH0rxoBwE) | [PDF](https://web.stanford.edu/class/cs329z/slides/lecture19.pdf) | 55, 56, 57 |

## Leituras principais e complementares

1. [Zaharia et al. "The Shift from Models to Compound AI Systems." BAIR Blog (2024).](https://bair.berkeley.edu/blog/2024/02/18/compound-ai-systems/)
2. [Weng. "LLM Powered Autonomous Agents." Lil'Log (2023).](https://lilianweng.github.io/posts/2023-06-23-agent/)
3. [Kapoor et al. "AI Agents That Matter." TMLR (2025).](https://arxiv.org/abs/2407.01502)
4. [Vaswani et al. "Attention Is All You Need." NeurIPS (2017).](https://arxiv.org/abs/1706.03762)
5. [Katharopoulos et al. "Transformers are RNNs: Fast Autoregressive Transformers with Linear Attention." ICML (2020).](https://arxiv.org/abs/2006.16236)
6. [Rajasekaran et al. "Effective Context Engineering for AI Agents." Anthropic (2025).](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
7. [Lewis et al. "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks." NeurIPS (2020).](https://arxiv.org/abs/2005.11401)
8. [Karpukhin et al. "Dense Passage Retrieval for Open-Domain Question Answering." EMNLP (2020).](https://arxiv.org/abs/2004.04906)
9. [Khattab & Zaharia. "ColBERT: Efficient and Effective Passage Search via Contextualized Late Interaction over BERT." SIGIR (2020).](https://arxiv.org/abs/2004.12832)
10. [Schick et al. "Toolformer: Language Models Can Teach Themselves to Use Tools." NeurIPS (2023).](https://arxiv.org/abs/2302.04761)
11. [Patil et al. "Gorilla: Large Language Model Connected with Massive APIs." NeurIPS (2024).](https://arxiv.org/abs/2305.15334)
12. [Model Context Protocol Specification, revision 2025-06-18. modelcontextprotocol.io (2025).](https://modelcontextprotocol.io/specification/2025-06-18)
13. [Khattab et al. "DSPy: Compiling Declarative Language Model Calls into Self-Improving Pipelines." ICLR (2024).](https://arxiv.org/abs/2310.03714)
14. [LangChain. "LangGraph Overview." LangChain Docs.](https://docs.langchain.com/oss/python/langgraph/overview)
15. [Arena.ai. "HarnessTax: How Much Does the Harness Matter for Coding Agents?" Arena Blog (2026).](https://arena.ai/blog/coding-agents-harness-tax)
16. [Yao et al. "ReAct: Synergizing Reasoning and Acting in Language Models." ICLR (2023).](https://arxiv.org/abs/2210.03629)
17. [Schluntz & Zhang. "Building Effective AI Agents." Anthropic (2024).](https://www.anthropic.com/engineering/building-effective-agents)
18. [LangChain. "Context Engineering." LangChain Blog (2025).](https://www.langchain.com/blog/context-engineering-for-agents)
19. [Shinn et al. "Reflexion: Language Agents with Verbal Reinforcement Learning." NeurIPS (2023).](https://arxiv.org/abs/2303.11366)
20. [Wang et al. "Executable Code Actions Elicit Better LLM Agents." ICML (2024).](https://arxiv.org/abs/2402.01030)
21. [Sumers et al. "Cognitive Architectures for Language Agents." TMLR (2024).](https://arxiv.org/abs/2309.02427)
22. [Packer et al. "MemGPT: Towards LLMs as Operating Systems." arXiv (2023).](https://arxiv.org/abs/2310.08560)
23. [Park et al. "Generative Agents: Interactive Simulacra of Human Behavior." UIST (2023).](https://arxiv.org/abs/2304.03442)
24. [Wu et al. "AutoGen: Enabling Next-Gen LLM Applications via Multi-Agent Conversation." COLM (2024).](https://arxiv.org/abs/2308.08155)
25. [Cemri et al. "Why Do Multi-Agent LLM Systems Fail?" NeurIPS Datasets & Benchmarks (2025).](https://arxiv.org/abs/2503.13657)
26. [Kim et al. "Towards a Science of Scaling Agent Systems." arXiv (2025).](https://arxiv.org/abs/2512.08296)
27. [Agrawal et al. "GEPA: Reflective Prompt Evolution Can Outperform Reinforcement Learning." ICLR (2026).](https://arxiv.org/abs/2507.19457)
28. [Opsahl-Ong et al. "Optimizing Instructions and Demonstrations for Multi-Stage Language Model Programs." EMNLP (2024).](https://arxiv.org/abs/2406.11695)
29. [Shao et al. "DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models." arXiv (2024).](https://arxiv.org/abs/2402.03300)
30. [Terminal-Bench project site (leaderboard, tasks, and harness).](https://www.tbench.ai/)
31. [Merrill et al. "Terminal-Bench: Benchmarking Agents on Hard, Realistic Tasks in Command Line Interfaces." ICLR (2026).](https://arxiv.org/abs/2601.11868)
32. [Shankar. "Data Flywheels for LLM Applications." (2024).](https://www.sh-reya.com/blog/ai-engineering-flywheel/)
33. [Tan et al. "Large Language Models for Data Annotation and Synthesis: A Survey." EMNLP (2024).](https://aclanthology.org/2024.emnlp-main.54/)
34. [Yang et al. "SWE-smith: Scaling Data for Software Engineering Agents." NeurIPS D&B (2025).](https://arxiv.org/abs/2504.21798)
35. [Shankar et al. "Who Validates the Validators? Aligning LLM-Assisted Evaluation with Human Preferences." UIST (2024).](https://arxiv.org/abs/2404.12272)
36. [Zhou et al. "LIMA: Less Is More for Alignment." NeurIPS (2023).](https://arxiv.org/abs/2305.11206)
37. [Zhu et al. "Establishing Best Practices for Building Rigorous Agentic Benchmarks." (2025).](https://arxiv.org/abs/2507.02825)
38. [Press. "How to Build Good Language Modeling Benchmarks." (2024).](https://ofir.io/How-to-Build-Good-Language-Modeling-Benchmarks/)
39. [Polo et al. "tinyBenchmarks: Evaluating LLMs with Fewer Examples." ICML (2024).](https://arxiv.org/abs/2402.14992)
40. [Grace et al. "Demystifying Evals for AI Agents." Anthropic (2026).](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
41. [Zheng et al. "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena." NeurIPS (2023).](https://arxiv.org/abs/2306.05685)
42. [Ryan et al. "AutoMetrics: Approximate Human Judgements with Automatically Generated Evaluators." ICLR (2026).](https://arxiv.org/abs/2512.17267)
43. [Zhu et al. "AutoLibra: Agent Metric Induction from Open-Ended Human Feedback." ICLR (2026).](https://openreview.net/forum?id=4BjGVZ7Bxn) · [Versão no arXiv](https://arxiv.org/abs/2505.02820)
44. [Jimenez et al. "SWE-bench: Can Language Models Resolve Real-World GitHub Issues?" ICLR (2024).](https://arxiv.org/abs/2310.06770)
45. [Shao et al. "PrivacyLens: Evaluating Privacy Norm Awareness of LMs in Action." NeurIPS D&B (2024).](https://arxiv.org/abs/2409.00138)
46. [Zhang & Yang. "Searching for Privacy Risks in LLM Agents via Simulation." arXiv (2025).](https://arxiv.org/abs/2508.10880)
47. [Li. "Agentic LLMs as Powerful Deanonymizers." arXiv (2026).](https://arxiv.org/abs/2601.05918)
48. [Wen et al. "Contextualized Privacy Defense for LLM Agents." arXiv (2026).](https://arxiv.org/abs/2603.02983)
49. [OpenAI. "Understanding Prompt Injections: A Frontier Security Challenge." (2025).](https://openai.com/index/prompt-injections/)
50. [Anthropic. "Anthropic's Responsible Scaling Policy." (2023).](https://www.anthropic.com/news/anthropics-responsible-scaling-policy)
51. [Yang et al. "SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering." NeurIPS (2024).](https://arxiv.org/abs/2405.15793)
52. [Wang et al. "OpenHands: An Open Platform for AI Software Developers." ICLR (2025).](https://arxiv.org/abs/2407.16741)
53. [Anthropic. "Claude Code: Best Practices for Agentic Coding." (2025).](https://www.anthropic.com/engineering/claude-code-best-practices)
54. [Young. "Effective Harnesses for Long-Running Agents." Anthropic (2025).](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)
55. [Shaikh et al. "Creating General User Models from Computer Use." UIST (2025).](https://arxiv.org/abs/2505.10831)
56. [Shaikh et al. "Learning Next Action Predictors from Human-Computer Interaction." arXiv (2026).](https://arxiv.org/abs/2603.05923)
57. [Steinberger. "OpenClaw: Open-source proactive AI agent." (2025).](https://github.com/openclaw/openclaw)
