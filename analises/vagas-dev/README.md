# Vagas de desenvolvimento na comunidade (2021–2026)

Código do artigo "Programador 2.0: li 11 mil vagas de 2021 a 2026 para ver o que mudou no pedido" (parte 2 do raio-x; a parte 1 está em `../caged-dev`).

```sh
GH_TOKEN=... python3 coletar.py   # dados/vagas.jsonl (issues de 2021 em diante), poucos minutos
python3 analisar.py               # saida/resumo.json
python3 graficos.py <destino>     # gráficos (matplotlib)
```

- Fonte: issues de [backend-br/vagas](https://github.com/backend-br/vagas) e [frontendbr/vagas](https://github.com/frontendbr/vagas), pela API do GitHub. Coleta em 05/12/2026: 11.906 issues; a análise usa janeiro a novembro de cada ano (11.361).
- Termos: só nas seções que descrevem o trabalho (descrição, requisitos, diferenciais, responsabilidades); empresa, benefícios e candidatura ficam fora. Siglas (IA, AI, LLM, RAG, MCP) só em maiúsculas.
- Peso: cada empresa uma vez por ano (nome no fim do título, formato "[Remoto] Cargo - Empresa"); sem nome legível, cada vaga conta como uma empresa.
- Nível e contrato: rótulos dos repositórios, em % das vagas que têm algum rótulo daquele tipo; uma vaga pode ter mais de um.
- Limites: dois repositórios da comunidade (startups e empresas de tecnologia, muitas vagas remotas); o volume caiu também porque o canal perdeu espaço para LinkedIn e plataformas; citar IA não é o mesmo que exigir.
