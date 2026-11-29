---
title: "A bolha de TI estourou? Olhei 7 anos de dados do Caged"
description: "O saldo de vagas CLT em desenvolvimento caiu 96% desde 2021, mas as empresas continuam contratando. O que os microdados do Novo Caged mostram, com gráficos, código aberto e os limites da análise."
pubDate: 2026-12-08
tags: ["carreira","mercadodetrabalho","dados","programacao"]
cover: "../../assets/capas/bolha-de-ti-dados-caged.jpg"
---

"A bolha de TI estourou." Você já deve ter lido essa frase. Antes de concordar ou discordar, baixei os microdados do Novo Caged, a base do Ministério do Trabalho com cada admissão e desligamento com carteira assinada, de janeiro de 2020 a setembro de 2026.

A resposta curta: **a onda de contratação acabou, o trabalho não.**

## Como li os números

- **Quem entra na conta:** cinco ocupações de desenvolvimento (analista de desenvolvimento de sistemas, programador de sistemas, engenheiro de aplicativos, programador de internet e programador multimídia).
- **Período:** sempre janeiro a setembro, para comparar 2026 com os outros anos de forma justa.
- **Saldo:** admissões menos desligamentos, já com as declarações atrasadas e as exclusões.

## O saldo caiu 96% desde 2021

![Gráfico de barras do saldo de vagas CLT em desenvolvimento, de janeiro a setembro: 10.751 em 2020, 36.329 em 2021, 26.346 em 2022, 3.168 em 2023, 9.633 em 2024, 8.762 em 2025 e 1.611 em 2026.](../../assets/artigos/caged-dev-saldo.png)

Em 2021, o saldo foi de **36.329 vagas**. Em 2026, no mesmo período, foi de **1.611**, o menor dos sete anos. Em relação a 2025, a queda é de 82%.

O mercado formal como um todo também desacelerou, só que bem menos:

| Saldo, janeiro a setembro | 2021 | 2025 | 2026 | 2026 vs. 2021 | 2026 vs. 2025 |
|---|---|---|---|---|---|
| Todas as ocupações | 2.506.755 | 1.731.398 | 1.248.914 | −50% | −28% |
| Desenvolvimento | 36.329 | 8.762 | 1.611 | −96% | −82% |

## Só que as empresas continuam contratando

![Gráfico de barras de admissões e desligamentos em desenvolvimento, de janeiro a setembro. Em 2021 foram 121 mil admissões e 85 mil desligamentos; em 2026, 78 mil admissões e 76 mil desligamentos.](../../assets/artigos/caged-dev-admissoes.png)

| Janeiro a setembro | Admissões | Desligamentos | Saldo |
|---|---|---|---|
| 2020 | 67.164 | 56.413 | 10.751 |
| 2021 | 121.271 | 84.942 | 36.329 |
| 2022 | 112.221 | 85.875 | 26.346 |
| 2023 | 73.009 | 69.841 | 3.168 |
| 2024 | 79.889 | 70.256 | 9.633 |
| 2025 | 86.087 | 77.325 | 8.762 |
| 2026 | 78.076 | 76.465 | 1.611 |

Foram **78 mil admissões** em 2026. É 36% menos que em 2021, mas mais que em 2020 e que em 2023. O saldo quase zerou porque os desligamentos ficaram quase do mesmo tamanho.

Também vale dizer que 2021 e 2022 destoam do resto da série. Comparar tudo com o pico faz qualquer ano parecer pior.

## Quem encerra o contrato mudou

![Gráfico de barras da participação nos desligamentos em desenvolvimento. Pedidos de quem trabalha: 57% em 2020, 74% em 2021, 68% em 2022, 44% em 2023, 49% em 2024, 52% em 2025 e 45% em 2026. Demissões sem justa causa: 37%, 19%, 27%, 51%, 45%, 43% e 49%.](../../assets/artigos/caged-dev-desligamentos.png)

Para mim, este é o dado que melhor explica a sensação de quem está na área.

Em 2021, **74%** dos desligamentos eram a pedido: a saída partia de quem trabalhava. Só 19% eram demissões sem justa causa. Em 2026, os pedidos caíram para **45%**, e as demissões sem justa causa chegaram a **49%**.

Em números absolutos, os pedidos passaram de 63.148 para 34.573, e as demissões sem justa causa, de 16.376 para 37.420.

## Nem todas as ocupações andam juntas

| Ocupação | Saldo 2021 | Saldo 2025 | Saldo 2026 |
|---|---|---|---|
| Analista de desenvolvimento de sistemas | 24.900 | 4.518 | 1.844 |
| Programador de sistemas de informação | 8.735 | 2.959 | −491 |
| Programador de internet | 569 | 230 | −141 |
| Engenheiro de aplicativos em computação | 1.974 | 1.017 | 332 |
| Analista de suporte computacional | 6.100 | 1.869 | 965 |
| Administrador em segurança da informação | 1.534 | 135 | 174 |
| Técnico de apoio ao usuário (helpdesk) | 6.517 | 5.989 | 7.238 |

As três últimas não entram na soma de desenvolvimento e servem de comparação. Entre os programadores de sistemas e de internet, há **mais desligamentos que admissões** em 2026. O helpdesk vai na direção contrária. Segurança da informação teve 3.547 admissões, mais que as 2.974 de 2021, mesmo com saldo bem menor.

## E quem está começando?

O Caged não informa senioridade. O mais próximo disso é a idade na admissão, que é só uma pista:

| Admissões por idade, janeiro a setembro | 2021 | 2026 | Variação |
|---|---|---|---|
| Até 24 anos | 32.586 | 22.779 | −30% |
| 25 a 29 anos | 33.040 | 19.244 | −42% |
| 30 a 39 anos | 39.626 | 23.108 | −42% |
| 40 anos ou mais | 16.019 | 12.784 | −20% |

Por esse recorte, as admissões de quem tem até 24 anos caíram menos que as de 25 a 39. Isso **não prova** que o mercado júnior está melhor: idade não é nível, e há quem comece na área mais tarde.

## O que o Caged não enxerga

- **Contratos PJ.** Segundo a [Brasscom](https://teletime.com.br/07/07/2026/tic-33-mil-vagas-formais-2026-brasscom/), dos 111,1 mil profissionais que o setor de tecnologia somou entre 2023 e 2025, 55,6% são MEIs ou informais. Esse dado é do setor inteiro, não só de desenvolvimento.
- **Senioridade e tecnologia.** Não há campo para júnior, pleno ou sênior, nem para linguagem.
- **Registro da ocupação.** Quem escolhe o código é a empresa. Uma pessoa desenvolvedora pode estar registrada com outro cargo.
- **Causa.** Os dados mostram o que mudou, não o motivo. Juros, correção do excesso de 2021 e IA são hipóteses que esta análise não testa.

## Afinal, a bolha estourou?

Se "bolha" é aquele período em que sobrava vaga e trocar de emprego era rotina, ele ficou em 2021 e 2022.

Se é "ninguém contrata mais", os dados dizem que não: foram 78 mil admissões em nove meses. O que mudou é que o número de vagas quase parou de crescer, e a saída passou a ser, com mais frequência, decisão da empresa.

Na parte 2, olho o outro lado: **o que as vagas estão pedindo** de quem desenvolve.

## Reproduza a análise

O código está em [analises/caged-dev](https://github.com/DanielCamucatto/danielcamucatto.dev/tree/main/analises/caged-dev). A fonte são os [microdados do Novo Caged](ftp://ftp.mtps.gov.br/pdet/microdados/NOVO%20CAGED/). Como conferência, o saldo de 2025 de todas as ocupações calculado aqui é de 1.269.557; o Ministério divulgou [1.279.498](https://www.oliberal.com/economia/saldo-liquido-de-empregos-em-2025-e-de-1-279-498-pior-da-serie-mostra-caged-1.1077884) em janeiro de 2026, uma diferença de menos de 1%.

E para você, o que esses números confirmam ou contradizem? Conta nos comentários.
