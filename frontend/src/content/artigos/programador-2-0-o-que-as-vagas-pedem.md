---
title: "Programador 2.0: li 11 mil vagas de 2021 a 2026 para ver o que mudou no pedido"
description: "Parte 2 do raio-x do mercado dev. Em 2021, 3% das empresas citavam IA nas vagas; em 2026, 34%. O pedido ficou mais sênior, mais PJ, mais em inglês e mais full stack, e a porta do júnior não alargou. O que os dados mostram, com código aberto e os limites da análise."
pubDate: 2026-12-15
tags: ["carreira","mercadodetrabalho","dados","ia"]
cover: "../../assets/capas/programador-2-0-vagas.jpg"
related: ["bolha-de-ti-o-que-os-dados-mostram", "registro-oficial-mcp-o-que-os-dados-mostram"]
---

Na [parte 1 do raio-x](/artigos/bolha-de-ti-o-que-os-dados-mostram/), os dados do Caged mostraram que as empresas continuam contratando, só que a onda de 2021 acabou. Ficaram duas perguntas que o Caged não responde: **contratando quem, e pedindo o quê?** O Caged não vê PJ, nem nível, nem tecnologia.

Para olhar o outro lado, li as vagas publicadas em dois repositórios abertos da comunidade no GitHub, o [backend-br/vagas](https://github.com/backend-br/vagas) e o [frontendbr/vagas](https://github.com/frontendbr/vagas): **11.361 vagas de 2021 a 2026**.

A resposta curta: **o "programador 2.0" já aparece nas vagas.** Em 2021, 3% das empresas citavam IA na descrição do trabalho; em 2026, 34%. O pedido também ficou mais sênior, mais PJ, mais em inglês e mais full stack. E a porta de entrada do júnior não alargou.

## Como li as vagas

- **Fonte:** todas as issues dos dois repositórios criadas de janeiro a novembro de cada ano, de 2021 a 2026. Cada issue é uma vaga, com rótulos de nível, contrato e modelo de trabalho.
- **Só o que descreve o trabalho:** para os termos (IA, inglês, full stack), li apenas as seções de descrição, requisitos, diferenciais e responsabilidades. A apresentação da empresa, os benefícios e o "como se candidatar" ficam de fora. Motivo: uma recrutadora publicou 53 vagas em 2026 com um texto padrão que diz que ela "usa IA para cruzar o seu CV". Isso não é requisito da vaga.
- **Cada empresa conta uma vez por ano:** quem publica 50 vagas não pesa 50 vezes. Uma empresa "pede IA" no ano se pelo menos uma vaga dela pede.
- **Siglas com cuidado:** "IA" e "AI" só em maiúsculas. Na primeira versão, "E **aí**, se identificou?" estava contando como inteligência artificial.

## O canal encolheu junto com o mercado

![Gráfico de barras com as vagas publicadas nos dois repositórios, de janeiro a novembro: 5.194 em 2021, 3.528 em 2022, 1.022 em 2023, 668 em 2024, 522 em 2025 e 427 em 2026.](../../assets/artigos/vagas-dev-volume.png)

De 5.194 vagas em 2021 para 427 em 2026, uma queda de 92%. **Não leia isso como "o mercado caiu 92%".** Parte da queda é do próprio canal: as empresas passaram a anunciar mais no LinkedIn e nas plataformas de recrutamento. Para o tamanho do mercado, o número certo é o da parte 1. Aqui, o que interessa é **a composição do pedido**, e essa dá para comparar ano a ano.

## IA saiu de 3% para 34% das empresas

![Gráfico de linhas com a porcentagem de empresas que pedem IA na descrição da vaga: cita IA vai de 3% em 2021 a 8% em 2024, 18% em 2025 e 34% em 2026; construir produto com IA vai de 2% a 21%; usar IA para programar vai de 0% a 13%.](../../assets/artigos/vagas-dev-ia.png)

A linha ficou parada em 2% a 3% até 2023, subiu em 2024 e praticamente dobrou a cada ano desde então. Separei dois pedidos que aparecem misturados quando se fala em "IA na vaga":

- **Construir produto com IA (21% das empresas em 2026).** LLM, RAG, agentes, MCP, LangChain. É a vaga para quem coloca IA **dentro** do sistema: "colocar em produção o sistema construído em LLM", ou montar agentes que usam ferramentas, com gestão de contexto e avaliação.
- **Usar IA para programar (13%).** Copilot, Cursor, Claude Code, "ferramentas de IA no desenvolvimento". Em 2023 era zero. Hoje aparece escrito como requisito: "uso de IA no desenvolvimento no dia a dia", "autonomia, conforto genuíno em revisar código escrito por IA e ser revisado".

Esse último trecho, de uma vaga de 2026, resume bem a mudança. O pedido deixou de ser só escrever código e passou a incluir **revisar o código que a IA escreve**.

## O pedido ficou mais sênior, mais PJ e mais em inglês

![Gráfico de barras comparando 2021 e 2026: sênior ou especialista de 50% para 66%; pleno de 76% para 43%; júnior ou estágio de 12% para 11%; PJ de 52% para 77%; inglês de 21% para 42%; full stack de 15% para 30%.](../../assets/artigos/vagas-dev-perfil.png)

- **Sênior ou especialista: de 50% para 66%** das vagas com rótulo de nível. O pleno caiu de 76% para 43%. Uma vaga pode ter mais de um nível, por isso as barras não somam 100%.
- **Júnior ou estágio: de 12% para 11%.** Com cinco anos de mudança no resto, a porta de entrada continua do mesmo tamanho estreito.
- **PJ: de 52% para 77%** das vagas com rótulo de contrato. É exatamente o pedaço que o Caged não enxerga, e ajuda a explicar por que o saldo de carteira assinada da parte 1 caiu tanto.
- **Inglês: de 21% para 42%** das empresas. Parte disso são vagas para trabalhar para fora: 16% das vagas de 2026 foram escritas inteiras em inglês, contra 6% em 2021.
- **Full stack: de 15% para 30%** das empresas. Menos gente por vaga, cada uma cobrindo mais camadas.

## Então, o que é o "programador 2.0"?

Esta série começou com um vídeo do Código Fonte TV, [O que faz um FDE (Forward Deployed Engineer)?](https://www.youtube.com/watch?v=iWGrbJeIWr8). FDE é a pessoa engenheira que trabalha perto do cliente, entendendo o problema do negócio e colocando a solução em produção. A pergunta que ficou foi: esse perfil é exceção ou é para onde o mercado está indo?

O cargo em si ainda é raro: o termo apareceu em só 3 vagas de 2026, e em nenhuma antes. Mas os ingredientes dele estão em toda parte. Juntando as duas partes do raio-x, o retrato é este:

1. **Menos vagas, mais exigentes.** A empresa contrata menos e pede mais experiência por contratação.
2. **IA em duas frentes.** Ou você constrói com IA (LLM, RAG, agentes), ou programa com IA. As duas já aparecem como requisito, não como diferencial exótico.
3. **Mais camadas por pessoa.** Full stack e produto dentro da mesma vaga.
4. **Mais contrato PJ e mais inglês.** O mercado formal brasileiro é só uma parte de onde está o trabalho.

O que os dados **não** dizem é que a IA "roubou" as vagas. A queda de 2022 e 2023 veio antes de a IA aparecer nas vagas. O que dá para dizer é que, entre quem está contratando agora, uma em cada três empresas já escreve IA no pedido.

## O que essas vagas não enxergam

- **São dois repositórios da comunidade,** usados mais por startups e empresas de tecnologia, e com forte presença de vagas remotas. Não representam bancos, governo nem a maior parte das vagas do LinkedIn.
- **Os rótulos são de quem publica.** Nem toda vaga tem rótulo de nível (de 61% a 76%, conforme o ano) ou de contrato (de 65% a 86%).
- **Citar não é exigir.** Uma vaga que menciona IA pode estar pedindo, oferecendo ou só descrevendo o produto. A separação "construir × usar" diminui esse ruído, mas não zera.
- **O nome da empresa vem do título.** Quando não dá para ler, cada vaga conta como uma empresa diferente, o que puxa um pouco para cima o peso de quem não segue o formato.

## Reproduza a análise

O código está em [analises/vagas-dev](https://github.com/DanielCamucatto/danielcamucatto.dev/tree/main/analises/vagas-dev): um script baixa as issues pela API do GitHub, outro aplica as regras acima e outro gera os gráficos. A coleta leva poucos minutos.

E você? Já viu "revisar código escrito por IA" numa vaga que você se candidatou? Conta nos comentários.
