---
title: "Problema N+1: o que é, como achar e como corrigir"
description: "Sua API faz 51 requisições para montar uma tela? Veja o que é o problema N+1, como detectar e 3 estratégias para corrigir."
pubDate: 2025-09-25
updatedDate: 2026-12-06
tags: ["programming","architecture","performance","designpatterns"]
cover: "../../assets/capas/entendendo-o-problema-n1-um-guia-pratico-para-desenvolvedores.jpg"
devtoUrl: "https://dev.to/danielcamucatto/entendendo-o-problema-n1-um-guia-pratico-para-desenvolvedores-4ocb"
---

O **problema N+1** (lê-se "N mais um") acontece quando seu código faz **1** consulta para buscar uma lista e depois **N** consultas extras, uma por item, para buscar dados relacionados. Com 50 itens, são 51 idas ao banco ou à API, quando 1 ou 2 resolveriam.

Em resumo, o que você vai ver aqui:

- **Onde aparece:** entre frontend e backend (chamadas de API) e entre backend e banco (ORMs).
- **Como detectar:** contando queries em log ou em teste.
- **Como corrigir:** eager loading, batching ou um contrato de API que traga tudo de uma vez.

Ele é silencioso: a aplicação funciona, o código parece inofensivo, e a lentidão só aparece em produção, com dados reais.

## O que é o Problema N+1?

O padrão é sempre o mesmo:

1. **1** requisição inicial busca uma lista de itens.
2. **N** requisições adicionais (uma para cada item) buscam os dados relacionados.

O resultado é `1 + N` chamadas de rede ou consultas ao banco.

## Onde este problema aparece?

### 1. Frontend ↔ Backend (APIs)

O frontend monta uma tela chamando a API item a item:

1. `GET /users` (retorna 50 usuários)
2. `GET /users/1/posts`, `GET /users/2/posts`, ..., `GET /users/50/posts` (50 requisições)

**Total:** 51 requisições para montar uma tela.

### 2. Backend ↔ Banco de dados (ORMs)

É o cenário mais comum, especialmente em ORMs que usam *lazy loading* (carregamento preguiçoso) por padrão.

```python
# Exemplo com um ORM genérico (estilo Django)
users = User.objects.all()  # 1 query para buscar os usuários

for user in users:
    # Dispara uma NOVA query para CADA usuário no loop
    print(user.posts.all())  # N queries para buscar os posts
```

Com 50 usuários, são 51 queries. Com 1000, são 1001.

## Por que isso importa?

- **Performance:** cada ida e volta à rede ou ao banco tem custo fixo. Muitas consultas pequenas costumam perder para poucas consultas bem feitas.
- **Consumo de recursos:** mais CPU, memória, conexões e banda.
- **Escalabilidade:** o custo cresce junto com os dados. Se 10 itens geram 11 queries, 1000 itens geram 1001.
- **Experiência do usuário:** telas lentas e timeouts.

## Como detectar o N+1

O N+1 não costuma quebrar nada, então você precisa **contar queries**. Três formas, da mais simples à mais sólida:

1. **Log de queries em desenvolvimento.** Ligue o log do ORM e abra a tela suspeita. Se o mesmo `SELECT` aparece dezenas de vezes mudando só o ID, é N+1. No Django, o `django-debug-toolbar` mostra isso por requisição. No TypeORM, use `logging: true`. No EF Core, ative o log de comandos SQL.
2. **Teste que falha quando o número de queries cresce.** Num teste, carregue a lista com 5 itens e depois com 50. Se o número de queries mudou, há N+1. No Django, `assertNumQueries` faz essa checagem.
3. **Bloqueio de lazy loading.** Alguns frameworks avisam ou lançam erro quando uma relação é carregada sob demanda. No Laravel, `Model::preventLazyLoading()` faz isso em ambiente de desenvolvimento.

Para APIs, a mesma lógica vale: abra a aba Network do navegador e veja se uma tela dispara dezenas de chamadas parecidas.

## Estratégias universais para resolver o N+1

A solução não é um método de um framework específico, e sim uma **estratégia de carregamento de dados**.

### Estratégia 1: Carregamento ansioso (Eager Loading)

**Conceito:** peça ao ORM para trazer os dados relacionados junto com a consulta principal.

**Implementação** (a mecânica interna varia por ORM; alguns usam `JOIN`, outros fazem uma segunda consulta):

- **Python (Django):** `User.objects.select_related('profile')` (relações 1-para-1 ou N-para-1, via `JOIN`)
- **PHP (Laravel):** `User::with('profile')->get()` (roda uma segunda consulta com `IN`, não um `JOIN`)
- **Node.js (TypeORM):** `userRepository.find({ relations: ["profile"] })`
- **C# (.NET EF Core):** `db.Users.Include(u => u.Profile)`

**Trade-off:** em relações "para-muitos", um `JOIN` repete os dados da tabela principal (um usuário com 10 posts aparece 10 vezes no resultado), o que infla a memória. Nesses casos, prefira batching.

### Estratégia 2: Agrupamento de consultas (Batching)

**Conceito:** em vez de um `JOIN`, fazemos duas consultas:

1. A primeira busca a lista principal (ex.: os usuários).
2. A segunda busca todos os itens relacionados de uma vez, com os IDs da primeira:

```sql
SELECT * FROM posts WHERE user_id IN (1, 2, 3, /* ... */ 50);
```

O ORM combina os resultados em memória.

**Antes e depois**, com o mesmo exemplo do Django:

```python
# Antes: 1 + N queries
users = User.objects.all()
for user in users:
    print(user.posts.all())

# Depois: 2 queries, qualquer que seja o N
users = User.objects.prefetch_related('posts')
for user in users:
    print(user.posts.all())  # já está em memória
```

Com 50 usuários, o número de queries cai de 51 para 2. Meça no seu caso: o ganho em tempo depende do banco, da latência de rede e do tamanho dos dados.

**Padrão DataLoader:** no mundo Node.js/GraphQL, essa estratégia foi formalizada no **DataLoader**. Ele agrupa as buscas feitas durante uma mesma requisição e as despacha em lote, com um cache para evitar buscas repetidas.

**Manualmente:** em qualquer linguagem, colete os IDs do primeiro resultado e passe todos para a segunda consulta.

### Estratégia 3: API desenhada para o cliente (BFF e GraphQL)

**Conceito:** em vez de o cliente fazer várias chamadas, ofereça um contrato que traga tudo de uma vez.

1. **Backend for Frontend (BFF):** endpoints pensados para uma tela. Em vez de `GET /users` seguido de vários `GET /users/:id/posts`, crie `GET /users-with-posts`, que já devolve a estrutura completa.
2. **GraphQL:** o cliente declara os dados de que precisa, incluindo as relações.

```graphql
query {
  users {
    id
    name
    posts { # dados relacionados na mesma requisição
      title
      content
    }
  }
}
```

**Atenção:** GraphQL não resolve o N+1 no banco. Ele move o problema para o servidor. O *resolver* de `posts` ainda roda uma vez por usuário, a menos que use eager loading ou batching (como o DataLoader).

Se você quer entender melhor a conversa entre as duas pontas, veja [o mínimo que um frontend precisa saber para ter paz com um backend](/artigos/o-minimo-que-um-frontend-precisa-saber-para-ter-paz-com-um-backend/).

## Eager loading ou batching? Como escolher

| Situação | Opção |
| --- | --- |
| Relação 1-para-1 ou N-para-1 (usuário → perfil) | Eager loading |
| Relação 1-para-muitos (usuário → posts) | Batching (duas queries) |
| Resolvers de GraphQL | DataLoader |
| Tela que precisa de vários recursos juntos | Endpoint de BFF |

## A armadilha do lazy loading

Muitos ORMs carregam dados relacionados só quando você os acessa pela primeira vez. É conveniente, mas dentro de um loop vira N+1 sem que nada no código chame atenção.

A solução é ser explícito: se você sabe que vai precisar dos dados, carregue-os antecipadamente com uma das estratégias acima. Se o framework permitir, bloqueie o lazy loading em desenvolvimento para o erro aparecer antes da produção.

## Perguntas frequentes

**O que é o problema N+1?**
É quando o código faz 1 consulta para listar itens e mais N consultas, uma por item, para buscar dados relacionados. O total é `1 + N`.

**O GraphQL resolve o N+1?**
Não. Ele reduz as chamadas do cliente, mas o resolver no backend ainda precisa de eager loading ou DataLoader para não repetir a consulta por item.

**Como saber se tenho N+1?**
Conte as queries: ligue o log do ORM, ou escreva um teste que compara o número de queries com 5 e com 50 itens. Se o número cresce junto com os itens, há N+1.

**Eager loading sempre resolve?**
Resolve a maioria dos casos, mas em relações "para-muitos" um `JOIN` pode repetir dados e inflar a memória. Nesses casos, o batching costuma ser melhor.

## Conclusão

O N+1 aparece em qualquer linguagem, e as soluções também são universais: detectar contando queries e carregar os dados relacionados de forma explícita, com eager loading ou batching. Antes de otimizar, **meça**. Corrija onde há um loop disparando consultas, e não onde você apenas desconfia.

Para continuar:

- [Dicas úteis para otimizar o desempenho de aplicações web](/artigos/dicas-uteis-para-otimizar-o-desempenho-de-aplicacoes-web/)
- [Uma introdução ao Big O: a eficiência dos algoritmos](/artigos/uma-introducao-ao-big-o-compreendendo-a-eficiencia-dos-algoritmos/)

Happy coding!
