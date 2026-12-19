---
title: "Quase todo o meu código é escrito por IA: como eu reviso"
description: "Revisar código gerado por IA virou requisito de vaga. O processo em 5 passos que uso para revisar diffs, cobrar provas e não assinar bug em produção."
pubDate: 2026-12-22
tags: ["ia","codereview","seguranca","engenhariadesoftware"]
cover: "../../assets/capas/codigo-escrito-por-ia-revisao.jpg"
related: ["estrategias-de-code-review-para-elevar-o-time", "programador-2-0-o-que-as-vagas-pedem", "autonomia-com-sustentacao-engenharia-de-harness"]
---

Na [análise de 11 mil vagas de dev](/artigos/programador-2-0-o-que-as-vagas-pedem/), uma frase de uma vaga de 2026 me chamou atenção: *"conforto genuíno em revisar código escrito por IA e ser revisado"*. Não estava nos diferenciais. Estava no pedido principal.

Faz sentido. Hoje, quase todo o código que entra nos meus projetos passa por um agente de IA. Isso mudou menos o jeito de escrever e muito mais o jeito de revisar.

A resposta curta: **revisar código de IA não é ler linha por linha procurando erro de sintaxe. É conferir o escopo, a prova e as fronteiras.** Se você tenta revisar um diff gerado por agente do mesmo jeito que revisava um PR humano, cansa no terceiro arquivo e começa a aprovar no automático.

Esta é a quinta camada do meu [guia de segurança de agentes](/seguranca-agentes-ia/): **o que o agente fez**. No fim do dia, código escrito por IA ainda é código que leva a sua assinatura no merge.

## Por que revisar código de IA é diferente

Código escrito por gente costuma dar pistas visuais quando está apressado: nome ruim, função bagunçada, comentário pela metade. Código escrito por IA quase sempre **parece impecável na superfície** — bem formatado, tipado, sem erro de lint e acompanhado de uma explicação confiante no resumo do PR.

Essa aparência limpa cria uma armadilha real: baixa a sua guarda. No OWASP Top 10 para aplicações agênticas, isso tem até código próprio (ASI09, exploração da confiança entre humano e agente). Os defeitos mudam de cara:

| O que costuma falhar | Em um PR humano | Em um PR escrito por IA | Onde eu olho primeiro |
|---|---|---|---|
| **Escopo** | Faltou tratar um caso | Mexeu em arquivos que ninguém pediu | `git diff --stat` |
| **Testes** | Pouco teste ou nenhum | Teste bonito que valida o mock, não o sistema | Asserções e mocks do teste |
| **Regra de negócio** | Pergunta no Slack quando trava | Inventa uma suposição razoável e segue em frente | Validações e condicionais |
| **Tratamento de erro** | Esquece um `try/catch` | Engole exceção com fallback silencioso | Blocos `catch` e retornos padrão |
| **Volume e banco** | Query pesada sem perceber | Solução "limpa" com N+1 ou sem paginação | Loops, queries e chamadas externas |

O perigo não é o código não compilar. É compilar, passar no lint e carregar uma decisão silenciosa que ninguém combinou.

## O fluxo em 5 passos que eu uso

Não tenho nada contra ler código. Só mudei a ordem em que eu gasto atenção, para não desperdiçar energia no que menos importa.

### 1. Começo pelo tamanho e pelos arquivos tocados

Antes de abrir o diff de código, rodo um `git diff --stat` (ou olho só a lista de arquivos no PR).

Agentes adoram ser "prestativos" além do combinado: você pede para corrigir uma validação no formulário e ele aproveita para refatorar um helper compartilhado, renomear uma variável em outro módulo e atualizar uma dependência. Em [Autonomia com sustentação](/artigos/autonomia-com-sustentacao-engenharia-de-harness/), eu contei que a seção **"não fazer agora"** é a que mais evita estrago no briefing. Na revisão, a primeira pergunta é a mesma: **todo arquivo tocado precisa mesmo estar aqui?**

Se o diff cresceu demais ou espalhou mudança para fora do pedido, eu nem leio o resto. Peço para cortar o excesso ou quebrar em dois PRs.

### 2. Cobro prova antes de ler a implementação

Regra da quinta camada do guia: **prova para cada afirmação, não "confia".**

O agente precisa rodar o mesmo que a CI roda (`lint`, `test`, `typecheck`, `build`) e trazer o resultado real. Se a mudança mexe em endpoint, quero ver a resposta HTTP de verdade. Se mexe em interface, quero ver no navegador ou num print.

Aprendi isso do jeito chato: num PR de conteúdo do meu próprio site, o agente disse que estava tudo certo porque o build passou — e a CI quebrou num teste de snapshot que ele não tinha rodado. Desde então, afirmação sem saída de comando não entra na minha fila de revisão.

### 3. Leio os testes antes do código de produção

Pode parecer invertido, mas é o filtro mais rápido que encontrei.

Quando o agente escreve o código e o teste na mesma sessão, ele tende a escrever **testes que confirmam o que ele acabou de implementar**, não o que o sistema precisa garantir. Procuro três sinais de alerta logo de cara:

- **Mock demais:** o teste substitui o banco, a fila e o serviço externo, então só prova que o mock devolve o que o próprio teste configurou. Já contei o estrago que um mock desse fez a três horas de um deploy em [Fritar pastel](/artigos/fritar-pastel-mock-api-volume-real/).
- **Asserção frouxa:** `expect(result).toBeDefined()` ou `expect(status).not.toBe(500)` passa até quando a lógica está errada.
- **Snapshot atualizado no susto:** o teste quebrou, o agente rodou `-u` para ficar verde e escondeu uma regressão real.

Se os testes cobrem comportamento real e casos de borda, metade do risco já caiu. Se o teste é teatro, eu já sei que preciso desconfiar da implementação inteira.

### 4. Reviso as fronteiras, não o miolo

Com o escopo limpo e os testes sólidos, eu finalmente abro o diff do código — mas não de cima para baixo. Vou direto nas **fronteiras**, onde um erro vira incidente:

1. **Entrada de dados:** validação de payload, parâmetros de rota, tipos vindos de API externa ou de conteúdo que um agente leu.
2. **Banco e rede:** queries dentro de loop (o clássico [problema N+1](/artigos/entendendo-o-problema-n1-um-guia-pratico-para-desenvolvedores/)), falta de timeout, falta de paginação ou escrita sem idempotência.
3. **Permissão e autenticação:** se a rota checa quem está chamando e se o filtro de tenant/usuário continua lá.
4. **Efeitos colaterais:** envio de e-mail, cobrança, publicação externa, exclusão de registro.
5. **Silêncio suspeito:** `catch` vazio, `|| []` escondendo erro de rede ou `any` calando o compilador.

O miolo de transformação de dados, quando tem teste bom e tipo forte, raramente é onde mora o problema caro.

### 5. O teste do "por quê" antes do merge

Antes de aprovar, faço uma checagem simples comigo mesmo: **se esse código quebrar às 22h de sexta-feira, eu sei explicar em duas frases por que ele foi feito desse jeito?**

Se a resposta for "não sei, o agente sugeriu assim", eu paro. Não precisa reescrever tudo na mão, mas precisa entender a decisão e o tradeoff — ou simplificar até ficar óbvio. No meu artigo anterior sobre [estratégias de code review](/artigos/estrategias-de-code-review-para-elevar-o-time/), a primeira camada já era lógica e negócio; com IA, essa camada ficou ainda mais importante, porque a sintaxe deixou de ser o gargalo.

## O que eu tiro do olho humano

Para essa revisão funcionar sem consumir o dia inteiro, tudo o que é mecânico fica com a máquina:

- **Formatação e estilo:** ESLint, Prettier, Ruff ou equivalente rodando automático.
- **Tipos e contrato:** TypeScript estrito, schema de validação e checagem de tipos na CI.
- **Segredos e comandos perigosos:** travas fora do modelo (hooks e lista de permissão) para impedir que credenciais ou alterações indevidas sequer cheguem ao commit.

Quanto menos ruído mecânico sobra no diff, mais atenção real existe para negócio, arquitetura e segurança.

## Os limites deste processo

Esse fluxo reduziu muito o retrabalho no meu dia a dia, mas não é blindado:

- **PR grande continua vencendo a atenção humana.** Passou de 300 ou 400 linhas, a chance de eu deixar passar um detalhe sobe rápido — mesmo com os cinco passos. A única correção que funciona de verdade é fatiar o trabalho antes de o agente começar a codar.
- **Viés de confirmação com resumos bons.** Quando o agente escreve uma explicação clara e estruturada do PR, dá vontade de ler o diff procurando confirmar o resumo em vez de questionar. Ler o `diff` antes do resumo ajuda.
- **Teste unitário não pega tudo.** Concorrência, volume real de produção, latência e comportamento de API de terceiros continuam pedindo teste de integração, ambiente de preview ou monitoramento depois do deploy.

## Checklist antes de aprovar código escrito por IA

- [ ] Conferi o `git diff --stat`: só os arquivos ligados à tarefa foram alterados?
- [ ] A prova existe: lint, testes, typecheck e build rodaram de verdade na versão final?
- [ ] Li os testes antes do código: eles testam comportamento real ou só repetem mocks?
- [ ] Chequei as fronteiras: validação de entrada, queries/N+1, permissão, efeitos colaterais e blocos `catch`?
- [ ] Entendo a decisão principal e sei debugar esse trecho em produção sem depender do agente?
- [ ] Se o PR ficou grande demais, vale quebrar antes de dar merge?

E você? Qual foi o bug mais sutil que um agente de IA já tentou passar no seu PR com cara de código perfeito? Conta nos comentários.
