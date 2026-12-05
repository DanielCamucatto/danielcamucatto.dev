// Uma única definição do autor para os dados estruturados (JSON-LD) da home e dos artigos.
// O @id liga as páginas à mesma pessoa; sameAs liga o site aos perfis, o que ajuda
// buscadores e assistentes de IA a reconhecer quem escreve e sobre o quê.
export const SITE_URL = 'https://danielcamucatto.dev.br/';

export const autor = {
  '@type': 'Person',
  '@id': `${SITE_URL}#pessoa`,
  name: 'Daniel Camuçatto',
  alternateName: 'Daniel Santana Camuçatto',
  jobTitle: 'Desenvolvedor Full Stack',
  description: 'Desenvolvedor Full Stack que escreve sobre engenharia de software e segurança com agentes de IA.',
  url: SITE_URL,
  image: `${SITE_URL}avatar.webp`,
  knowsAbout: [
    'Engenharia de software',
    'Agentes de IA',
    'Segurança de agentes de IA',
    'Model Context Protocol (MCP)',
    'Engenharia de harness',
    'Code review',
    'Desenvolvimento Full Stack',
  ],
  sameAs: [
    'https://www.linkedin.com/in/danielcamucatto',
    'https://github.com/danielcamucatto',
    'https://dev.to/danielcamucatto',
    'https://www.tabnews.com.br/DanielCamucatto',
    'https://x.com/danielcamucatto',
  ],
} as const;
