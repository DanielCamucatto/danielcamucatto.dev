# danielcamucatto.dev.br

My personal site and blog: portfolio, CV and articles about software engineering, front-end architecture and AI (in Portuguese).

**Live:** [danielcamucatto.dev.br](https://danielcamucatto.dev.br) · **Articles:** [/artigos](https://danielcamucatto.dev.br/artigos/)

## Highlights

- **Astro + React islands**: static pages by default, React only where there is interaction
- **i18n in PT, EN and ES**: all content lives in `frontend/src/locales/{pt,en,es}`
- **Blog in Markdown/MDX** with syntax highlighting, RSS and sitemap generated at build time
- **"Download CV"** builds the PDF in the browser from the same locale files (jsPDF + html2canvas)
- **Testimonials API** on Cloudflare Pages Functions + D1 (SQL migrations), with Turnstile anti-spam and an admin area protected by Cloudflare Access
- **Quality**: Jest + Testing Library, ESLint + Prettier, GitHub Actions running lint, tests and build on every PR
- **Dev environment** with Docker Compose and Dev Container
- **Data analysis**: `analises/caged-dev/` has the Python pipeline behind the article on hiring in Brazilian tech (Novo Caged microdata, 2020–2026)

## Stack

Astro · React · TypeScript · Tailwind CSS · MDX · Cloudflare Pages / Functions / D1 · Jest · Docker · GitHub Actions · Python (data analysis)

## Running locally

```sh
cd frontend
npm install
npm run dev      # http://localhost:4321
npm test
npm run build
```

Deploy: every push to `main` is published by Cloudflare Pages, and each branch gets a preview URL. See [DEPLOY.md](DEPLOY.md).

## Artigos

Os artigos ficam em `frontend/src/content/artigos/` como Markdown (`.md`) ou MDX (`.mdx`)
e são publicados em `https://danielcamucatto.dev.br/artigos/<nome-do-arquivo>/`.

Frontmatter:

```yaml
---
title: "Título do artigo"
description: "Resumo de uma ou duas frases (aparece na listagem e no preview de links)"
pubDate: 2026-10-04
tags: ["node", "arquitetura"]
cover: "https://..."   # opcional
draft: true            # opcional: aparece só no `npm run dev`
---
```

- Para blocos de código, indique a linguagem (` ```ts `, ` ```php `…) para ter realce de sintaxe.
- `npm run import:devto` (em `frontend/`) traz artigos novos do dev.to; os que já existem não são sobrescritos.
- RSS em `/rss.xml` e sitemap em `/sitemap-index.xml` são gerados no build.

Deploy: veja [DEPLOY.md](DEPLOY.md).
