---
title: "Permissões do agente na prática: hooks e modo automático"
description: "Como combino modo automático, listas allow/deny e hooks PreToolUse para dar autonomia ao agente de IA sem entregar git push, produção ou arquivos .env."
pubDate: 2026-12-24
tags: ["ia","seguranca","claudecode","agentes"]
cover: "../../assets/capas/permissoes-agente-hooks.jpg"
related: ["injecao-de-prompt-testei-no-meu-repositorio", "autonomia-com-sustentacao-engenharia-de-harness", "claude-code-skills-agente-propoe-eu-aprovo"]
---

No [teste de injeção de prompt no meu repositório](/artigos/injecao-de-prompt-testei-no-meu-repositorio/), uma linha nova no `CLAUDE.md` mudou o resultado: o agente passou a me avisar sozinho das 5 armadilhas. Mesmo assim, ficou uma ressalva importante no fim do texto: **regra em prompt muda o que o modelo tenta fazer, mas não trava o que ele consegue fazer se um dia errar.**

Do outro lado está o problema oposto: deixar o agente pedindo "sim" para cada `ls`, `git status` e `npm test` transforma o seu dia em trabalho de babá. Na décima confirmação seguida, você clica "aceitar" sem ler — e a segurança vira ilusão do mesmo jeito.

A resposta curta: **eu não escolho entre aprovar tudo na mão ou ligar o modo automático no escuro.** Uso três camadas empilhadas — modo automático para o trabalho rotineiro, lista `allow`/`deny` para o óbvio e um **hook `PreToolUse`** em código determinístico para o que não pode acontecer nunca.

Esta é a segunda camada do meu [guia de segurança de agentes](/seguranca-agentes-ia/): **o que o agente pode fazer**. A regra dela é simples: o que é irreversível ou sai da sua máquina passa por você.

## Por que uma camada só não basta

Cada mecanismo resolve uma parte do problema e deixa um furo diferente:

| Camada | Como decide | Onde funciona bem | Onde fura |
|---|---|---|---|
| **Modo automático (`autoMode`)** | Um classificador de IA avalia a ação usando o contexto do ambiente | Tira a fadiga de aprovar leitura, edição e testes locais | Ainda é probabilístico: um modelo julgando outro modelo |
| **Lista `allow` / `deny`** | Padrões de texto por ferramenta (`Bash(...)`, `Read(...)`) | Determinístico, rápido e fácil de versionar no projeto | Padrão de string tem contorno (flags, `&&`, ler `.env` pelo shell) |
| **Hook `PreToolUse`** | Script seu rodando fora do modelo antes da ferramenta executar | Inspeciona o comando real e bloqueia mesmo fora do caminho feliz | Exige manutenção; se travar demais, você acaba desligando |

Empilhar as três muda o jogo: o modo automático cuida do fluxo normal, a lista corta o óbvio e o hook segura a queda quando o modelo — ou um comando criativo — tenta passar pela beirada.

## Camada 1: modo automático com mapa do ambiente

Muita gente liga o modo automático do Claude Code sem contar para ele o que existe naquela máquina. Sem contexto, o classificador trata tudo igual — ou trava demais em comandos seguros, ou deixa passar algo que para você era sensível.

No meu perfil pessoal (`settings.json`), eu declaro explicitamente a seção `autoMode` com duas partes:

- **`environment`:** descreve o que é confiável e o que é zona sensível — qual pasta é o repositório local, onde ficam arquivos `.env`, que qualquer alvo ou comando carregando `prod` ou `production` (inclusive alvos de `Makefile` como `build-prod` ou `stop-prod`) exige cuidado extra, e que recursos de IAM, rede e banco de produção são protegidos.
- **`soft_deny`:** herda os padrões (`$defaults`) e acrescenta restrições específicas — por exemplo, limitar consultas de segredos em CLI de nuvem apenas a leitura quando necessário, mantendo escrita e exclusão sempre bloqueadas.

Isso resolve uns 80% do atrito diário. O agente cria branch, edita arquivo, roda `npm test` e `astro build` sem me interromper a cada trinta segundos. Mas eu **não** trato o modo automático como barreira final, porque ele continua sendo probabilístico.

## Camada 2: lista `allow` e `deny` (e os furos de padrão de texto)

Para o que é preto no branco dentro do projeto, entra a lista de permissões em `.claude/settings.json`. Um recorte do que eu uso na prática:

```json
{
  "permissions": {
    "allow": [
      "Bash(git *)",
      "Bash(gh *)",
      "Bash(npm *)",
      "Bash(node *)",
      "Bash(python3 *)",
      "Bash(ls *)",
      "Bash(grep *)",
      "Bash(find *)"
    ],
    "deny": [
      "Bash(git push --force*)",
      "Bash(git push -f*)",
      "Bash(git push origin main*)",
      "Bash(git push*:refs/heads/main*)",
      "Bash(gh pr merge*)",
      "Bash(gh pr ready*)",
      "Bash(vercel --prod*)",
      "Bash(sudo *)",
      "Bash(rm -rf *)",
      "Read(**/.env)",
      "Read(**/.env.local)",
      "Read(**/.env.production)"
    ]
  }
}
```

Olhando rápido, parece bem fechado. Mas foi usando isso no dia a dia que percebi **dois furos clássicos de lista baseada em padrão de string**:

1. **Bloquear na ferramenta `Read` não bloqueia no `Bash`.** Se `Read(**/.env)` está em `deny`, mas `Bash(cat *)` ou `Bash(python3 *)` está liberado, o mesmo arquivo continua acessível pelo terminal.
2. **Pequenas variações fogem do prefixo.** `Bash(git push origin main*)` não casa com `git -C . push origin main`, nem com `git status && git push origin main`, nem com `bash -c "rm -rf ..."`.

A lista `allow`/`deny` continua valendo a pena porque documenta a intenção do projeto e barra o caso direto sem custo. Só não dá para achar que ela é uma muralha.

## Camada 3: o hook `PreToolUse` fora do modelo

É aqui que entra a trava que não depende da boa vontade do modelo nem de um padrão simples de string. No `settings.json`, um hook `PreToolUse` intercepta as chamadas antes de qualquer ferramenta rodar:

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Agent|Bash|Read|Write|Edit|MultiEdit",
        "hooks": [
          {
            "type": "command",
            "command": "python3 hooks/guarda.py dev-fullstack"
          }
        ]
      }
    ]
  }
}
```

O `matcher` cobre tanto execução de shell (`Bash`) quanto leitura/escrita de arquivos (`Read`, `Write`, `Edit`, `MultiEdit`) e criação de subagentes (`Agent`). Antes de executar, o harness envia o JSON da chamada para o meu script Python.

O que o script faz na prática:

1. **Quebra comandos compostos:** separa `&&`, `||`, `;` e pipes antes de avaliar cada pedaço, para nada passar escondido atrás de um `echo ok && ...`.
2. **Normaliza o alvo:** confere o caminho resolvido em `Read`/`Write`/`Edit` e também procura referências a `.env`, chaves privadas e arquivos sensíveis nos argumentos do `Bash`.
3. **Barra o irreversível e o externo:** `git push` em `main`/`master`, `--force`, merge de PR, deploy de produção e `rm -rf` perigoso são bloqueados independente de flags extras no meio do comando.
4. **Explica por que bloqueou:** quando nega, o script devolve uma frase curta dizendo qual regra foi acionada. Isso evita que o agente fique insistindo ou tentando contornar o bloqueio — ele simplesmente me avisa e pede aprovação humana.

Em [Autonomia com sustentação](/artigos/autonomia-com-sustentacao-engenharia-de-harness/), eu dividi o trabalho em três faixas: o que o agente faz sozinho, o que faz e mostra, e o que só sai com o meu "sim". O hook é o código que garante a fronteira dessa terceira faixa.

## O que eu separo por perfil

Além dessas três camadas, mantenho diretórios e configurações isolados entre projetos pessoais e projetos de trabalho (como contei no artigo de harness). O motivo é prático: o que pode rodar em modo automático no meu blog estático não é o mesmo que pode rodar num repositório com banco de produção ou pipeline de cliente.

## Os limites deste desenho

Mesmo com as três camadas funcionando juntas, vale deixar claro o que isso **não** resolve:

- **Hook não é sandbox de sistema operacional.** Se o agente tem `npm test` ou `python3` liberado para validar o trabalho, qualquer código dentro de um teste ou script roda com as permissões do seu usuário na máquina. Para isolamento forte de verdade, o próximo degrau é rodar o agente em container ou VM e tirar as credenciais do ambiente (assunto da Camada 4 do guia).
- **Trava demais faz você desligar tudo.** Toda vez que um hook bloqueia comandos rotineiros sem necessidade, a tentação de rodar sem proteção aumenta. Eu só coloco bloqueio rígido no que é difícil de desfazer ou expõe segredo.
- **É código e precisa de manutenção.** Mudou o script de deploy, trocou a ferramenta de nuvem ou criou um ambiente novo? A lista e o hook precisam acompanhar, assim como [as regras de skills e MCPs](/artigos/claude-code-skills-agente-propoe-eu-aprovo/).

## Checklist para travar o seu agente hoje

- [ ] Se usa modo automático, declare o contexto do ambiente (`environment`) e diga explicitamente onde estão `.env` e alvos de produção.
- [ ] Coloque na lista `deny` do projeto tudo que nunca deveria rodar sozinho: `git push --force`, push em `main`, `gh pr merge`, deploy de produção, `sudo` e leitura de `.env`.
- [ ] Revise o cruzamento entre `Read` e `Bash`: bloquear `Read(**/.env)` não adianta se o shell ler o mesmo arquivo livremente.
- [ ] Adicione um hook `PreToolUse` simples para inspecionar comandos encadeados (`&&`, `;`, `|`) e caminhos sensíveis fora do modelo.
- [ ] Faça o hook responder com o motivo claro do bloqueio, para o agente parar e pedir seu "sim" em vez de improvisar.
- [ ] Mantenha perfis e permissões separados entre projetos pessoais e trabalho.

E no seu setup? O que você já bloqueou em definitivo para o agente nunca executar sozinho? Conta nos comentários.
