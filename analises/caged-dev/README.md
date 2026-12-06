# Contratações CLT em desenvolvimento (Novo Caged, 2020–2026)

Código do artigo "A bolha de TI estourou? O que os dados mostram".

```sh
./baixar.sh                      # ~3,8 GB em dados/, lista em lista-ftp.txt
python3 extrair.py               # saida/totais.csv e saida/ti.csv (usa o 7z)
python3 analisar.py              # saida/resumo.json (versionado; o resto de saida/ não)
python3 graficos.py <destino>    # gráficos (matplotlib)
```

- Fonte: `ftp://ftp.mtps.gov.br/pdet/microdados/NOVO CAGED/`, arquivos MOV, FOR e EXC de jan/2020 a set/2026.
- Série ajustada: MOV + FOR − EXC, por competência da movimentação.
- Desenvolvimento = CBOs 212405, 317110, 212205, 317105 e 317120.
- Conferência: o saldo de 2025 de todas as ocupações dá 1.269.557 aqui; o Ministério divulgou 1.279.498 em janeiro de 2026.
- Limites: só vínculos formais CLT (não vê PJ) e não há campo de senioridade.
