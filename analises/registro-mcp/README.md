# Registro oficial do MCP: o que os servidores pedem de você

Código do artigo "Analisei os 83 mil servidores do registro oficial do MCP".

```sh
python3 coletar.py               # ~260 MB em dados/servidores.jsonl (todas as versões), ~1 h
python3 analisar.py              # saida/resumo.json
python3 graficos.py <destino>    # gráficos (matplotlib)
```

- Fonte: API pública do registro, `https://registry.modelcontextprotocol.io/v0/servers`, paginada por cursor. Coleta terminada em 05/12/2026 21:57 (horário de Brasília): 325.645 versões de 83.595 servidores.
- Unidade de análise: a versão mais recente (`isLatest`) de cada servidor com status `active` (82.354).
- "Pede segredo": alguma variável de ambiente ou cabeçalho marcado `isSecret`, ou com nome de segredo (token, key, secret, password, credential, auth).
- Segredo preenchido: valor ou default com cara de credencial real (letras e números, 16+ caracteres, sem `{}`/URL/exemplo), e varredura de formatos conhecidos (`sk-`, `ghp_`, `AKIA`, `AIza`, `xox*-`) em todas as versões. Os casos achados foram conferidos à mão sem imprimir os valores: todos são chaves públicas de demonstração, declaradas como tal na descrição, ou uma chave `anon` do Supabase, que é pública por desenho. As listas ficam em `saida/*.txt`, fora do git.
- Limites: o registro só guarda metadados (o que o servidor declara). Não dá para saber o que o código faz, se a variável não marcada como segredo é usada como segredo, nem quantas pessoas instalam cada servidor. O registro está em preview e pode mudar o formato.
