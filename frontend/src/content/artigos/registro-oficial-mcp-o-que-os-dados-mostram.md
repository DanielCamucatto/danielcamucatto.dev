---
title: "Analisei os 83 mil servidores do registro oficial do MCP: o que eles pedem de você"
description: "Baixei o registro oficial do Model Context Protocol inteiro, 325 mil versões. Sete em cada dez servidores rodam na máquina de outra pessoa, um em cada quatro pede uma credencial sua e o registro avisa que quase não modera. O que os dados mostram e o que eu confiro antes de instalar."
pubDate: 2026-12-05
tags: ["ia","mcp","seguranca","dados"]
cover: "../../assets/capas/registro-mcp-83-mil-servidores.jpg"
related: ["claude-code-skills-agente-propoe-eu-aprovo", "autonomia-com-sustentacao-engenharia-de-harness"]
---

Servidor MCP é como o seu agente de IA ganha mãos: ler o banco, abrir issue, mandar mensagem, consultar uma API. Antes de instalar o próximo, quis saber **o que esses servidores pedem de quem instala**. Baixei o registro oficial do MCP inteiro.

A resposta curta: **o registro confere quem publica, não o que o servidor faz.** Sete em cada dez servidores rodam na máquina de outra pessoa, um em cada quatro pede uma credencial sua e quatro em cada dez não apontam para o código-fonte. A decisão de confiança continua sendo sua.

Este artigo abre a série sobre segurança com agentes de IA. O mapa completo está no [guia de segurança de agentes de IA](/seguranca-agentes-ia/).

## Como li os números

- **Fonte:** a API pública do [registro oficial do MCP](https://registry.modelcontextprotocol.io/), com todas as versões publicadas. A coleta terminou em 5 de dezembro de 2026: **325.645 versões de 83.595 servidores**.
- **O que entra na conta:** a versão mais recente de cada servidor ativo, **82.354 servidores**. Versões antigas e servidores descontinuados ficam de fora.
- **"Pede segredo":** o servidor declara pelo menos uma variável de ambiente ou cabeçalho marcado como secreto, ou com nome de segredo (token, chave, senha, credencial).
- **O limite:** o registro guarda o que o servidor **declara**, os metadados. Não dá para saber o que o código faz nem quantas pessoas instalaram cada um.

## O registro quadruplicou em quatro meses

![Gráfico de barras com os servidores novos no registro oficial do MCP por mês, de setembro de 2025 a dezembro de 2026. O número sobe todo mês desde o começo de 2026: 6.500 em agosto, 11.812 em setembro, 16.171 em outubro e 25.417 em novembro de 2026.](../../assets/artigos/registro-mcp-crescimento.png)

No fim de julho de 2026 eram cerca de 19 mil servidores; no fim de novembro, quase 79 mil. Só em novembro entraram **25.417 servidores novos**, mais de 800 por dia. É muito mais do que qualquer pessoa consegue avaliar com calma, e o próprio registro não promete fazer isso por você.

## O que o registro garante (e o que não garante)

Li a documentação do registro antes de olhar os dados. Três pontos mudam a forma de ler o resto:

- **Ele verifica o dono do nome.** Um servidor `io.github.fulano/...` só pode ser publicado por quem entra na conta `fulano` do GitHub, e um `com.empresa/...` por quem prova que controla o domínio. Isso prova **quem publicou**, não que o código é seguro. Mais da metade dos servidores (53%) usa o nome de uma conta pessoal do GitHub.
- **Ele não faz varredura de segurança.** A documentação diz que delega a [varredura de segurança](https://modelcontextprotocol.io/registry/about) aos registros de pacotes (npm, PyPI, Docker Hub) e aos agregadores.
- **A moderação é mínima, e isso está escrito.** A [política de moderação](https://modelcontextprotocol.io/registry/moderation-policy) remove conteúdo ilegal, malware, spam e servidor quebrado. Servidor com vulnerabilidade **não** é removido, e o texto recomenda que quem consome o registro assuma moderação de mínima a nenhuma.

Para ser justo: o registro **não foi feito para o usuário final** escolher dali. Ele é a fonte para marketplaces e outros catálogos, que deveriam fazer a curadoria. E ainda está em preview. Só que muitos desses catálogos repassam o que está no registro, e o servidor chega até você do mesmo jeito.

## O que cada servidor pede de você

![Gráfico de barras com a versão mais recente de 82.354 servidores ativos: 57.238 (70%) rodam no servidor de outra pessoa, 29.886 (36%) rodam na sua máquina como pacote, 20.681 (25%) pedem algum segredo e 31.223 (38%) não têm link para o código-fonte.](../../assets/artigos/registro-mcp-confianca.png)

Cada barra é um tipo diferente de confiança:

- **Roda no servidor de outra pessoa (70%).** O servidor é remoto: o seu agente manda dados para uma URL de terceiro. Você não vê o código que roda lá, e ele pode mudar amanhã sem nova versão no registro.
- **Roda na sua máquina (36%).** O servidor é um pacote (npm, PyPI, imagem Docker) que executa com as permissões do seu usuário. O código está à vista, mas roda **dentro** de casa.
- **Pede algum segredo (25%).** Um em cada quatro servidores pede um token, uma chave de API ou uma senha sua. Juntando com as duas barras anteriores: ou o segredo vai para a máquina de um terceiro, ou fica ao alcance de um código de terceiro na sua.
- **Sem link para o código-fonte (38%).** Quatro em cada dez não informam repositório. Num servidor remoto, isso quer dizer que você confia só no nome.

Uma curiosidade que mostra para onde isso vai: **385 servidores** pedem um cabeçalho de assinatura de pagamento. Ou seja, o agente paga pelo uso da ferramenta. Se o seu agente tem essa chave, ele tem uma carteira.

## O que encontrei procurando segredos vazados

Eu esperava encontrar chaves de verdade esquecidas nos metadados. Procurei em todas as 325 mil versões por formatos conhecidos (chaves da OpenAI, do GitHub, da AWS, do Google, do Slack) e por valores preenchidos em campos de segredo.

**Não achei nenhum segredo real vazado.** Os sete casos suspeitos eram chaves públicas de demonstração, com a descrição dizendo que eram públicas de propósito, ou uma chave `anon` do Supabase, que é pública por desenho. Conferi cada um à mão, sem copiar os valores.

É uma boa notícia, e muda a pergunta. O risco do ecossistema MCP não é o publicador vazar o segredo **dele**. É você entregar o **seu**.

Dois detalhes de higiene que apareceram na busca:

- **1.625 variáveis** têm nome de segredo (`API_KEY`, `TOKEN`, `PASSWORD`), mas não estão marcadas como secretas. Um cliente que respeita essa marcação pode mostrar ou registrar o valor como se fosse um campo comum.
- **1.168 servidores remotos** ainda usam o transporte SSE, que a especificação do MCP substituiu pelo Streamable HTTP.

## Imagem Docker: fixada pela tag, não pelo conteúdo

Nos pacotes npm e PyPI, todos declaram uma versão exata (nenhum usa `latest`), e todo pacote MCPB vem com o hash do arquivo. As imagens Docker são o ponto fraco:

- De **2.234 imagens**, só **27 (1,2%)** estão fixadas por digest (`@sha256:...`), o único jeito de garantir que a imagem que você roda hoje é a mesma de ontem.
- As outras usam tag (`:1.0.0`), que o dono pode apontar para outra imagem a qualquer momento. **52** usam `:latest` ou nem têm tag.
- **7 servidores** pedem para montar o `/var/run/docker.sock`. Quem acessa o socket do Docker consegue criar um container com acesso total à sua máquina, então na prática é acesso de root. Em alguns, gerenciar containers é a função da ferramenta. Mesmo assim, você precisa saber disso antes de rodar.

## O que eu confiro antes de instalar um servidor MCP

É a mesma regra que eu uso para [skills](/artigos/claude-code-skills-agente-propoe-eu-aprovo/): o agente pode propor, quem aprova sou eu. Na prática:

1. **Onde roda?** Remoto: confio no operador e na URL. Pacote: confio no código, e posso ler.
2. **Quem publicou?** O nome `io.github.alguem` prova só que a pessoa tem uma conta. Procuro o repositório, o histórico e quem mais usa.
3. **O que pede?** Cada segredo pedido é uma porta. Dou o **menor acesso que resolve**: token só de leitura, escopo de um repositório, chave de teste quando dá.
4. **Tem código-fonte?** Sem repositório, só uso se o operador for alguém em quem eu já confio por outro motivo.
5. **Está fixado?** Pacote com versão exata; imagem Docker por digest. Atualizar é uma decisão, não um acidente.
6. **O que ele monta?** Socket do Docker, a pasta home inteira ou a rede do host: só se for a função da ferramenta, e de preferência numa máquina descartável.

E uma regra que vale para qualquer servidor: **o que ele devolve é conteúdo, não ordem**. Uma resposta de ferramenta pode trazer instruções escondidas para o agente. Esse é o assunto do próximo artigo da série, em que testei injeção de prompt num repositório meu.

## Afinal, dá para confiar no registro?

Dá para confiar no que ele promete: **o nome é de quem diz ser**. O resto (se o código é bom, se o operador é honesto, se a versão de amanhã é igual à de hoje) continua sendo trabalho de quem instala. Com 800 servidores novos por dia, esse trabalho não vai diminuir.

E você? O que confere antes de dar um token para um servidor MCP? Conta nos comentários.

## Reproduza a análise

O código está em [analises/registro-mcp](https://github.com/DanielCamucatto/danielcamucatto.dev/tree/main/analises/registro-mcp): um script baixa o registro pela API pública, outro gera os números e outro, os gráficos. A coleta completa leva cerca de uma hora e ocupa 260 MB. Os números mudam a cada dia, porque o registro cresce o tempo todo.
