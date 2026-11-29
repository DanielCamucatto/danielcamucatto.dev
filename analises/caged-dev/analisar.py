#!/usr/bin/env python3
"""Resume saida/ti.csv nas tabelas usadas no artigo (saida/resumo.json)."""
import csv
import json
import os
from collections import defaultdict

BASE = os.path.dirname(os.path.abspath(__file__))
# Nomes conforme o dicionário oficial (referencia/layout-movimentacao.xlsx)
DEV = {
    "212405": "Analista de desenvolvimento de sistemas",
    "317110": "Programador de sistemas de informação",
    "212205": "Engenheiro de aplicativos em computação",
    "317105": "Programador de internet",
    "317120": "Programador de multimídia",
}
OUTRAS = {
    "212425": "Arquiteto de soluções de TI",
    "212430": "Analista de testes de TI",
    "212320": "Administrador em segurança da informação",
    "212420": "Analista de suporte computacional",
    "317210": "Técnico de apoio ao usuário (helpdesk)",
}
SINAL = {"MOV": 1, "FOR": 1, "EXC": -1}
ANOS = [str(a) for a in range(2020, 2027)]


def faixa(idade):
    if not idade.isdigit():
        return "sem informação"
    i = int(idade)
    return "até 24" if i <= 24 else "25 a 29" if i <= 29 else "30 a 39" if i <= 39 else "40 ou mais"


def main():
    mensal = defaultdict(int)
    anual = defaultdict(int)  # (recorte, medida, ano), sempre janeiro a setembro
    cheio = defaultdict(int)  # saldo do ano inteiro
    with open(os.path.join(BASE, "saida", "ti.csv"), encoding="utf-8") as f:
        for r in csv.DictReader(f):
            mes, cbo = r["competenciamov"], r["cbo2002ocupacao"]
            if mes < "202001" or (cbo not in DEV and cbo not in OUTRAS):
                continue
            sinal = SINAL[r["arquivo_tipo"]]
            saldo = int(r["saldomovimentacao"])
            ano = mes[:4]
            admissao = saldo > 0
            if cbo in DEV:
                mensal[mes] += sinal * saldo
                cheio[ano] += sinal * saldo
            if mes[4:] > "09":
                continue
            recortes = [("cbo", cbo)] + ([("dev", "")] if cbo in DEV else [])
            for rec in recortes:
                anual[(rec, "saldo", ano)] += sinal * saldo
                anual[(rec, "admissoes" if admissao else "desligamentos", ano)] += sinal
            if cbo in DEV:
                dev = ("dev", "")
                if admissao:
                    anual[(dev, "idade:" + faixa(r["idade"]), ano)] += sinal
                    if r["tipomovimentacao"] == "10":
                        anual[(dev, "primeiro_emprego", ano)] += sinal
                else:
                    anual[(dev, "tipo:" + r["tipomovimentacao"], ano)] += sinal
                anual[(("uf", r["uf"]), "saldo", ano)] += sinal * saldo

    totais = defaultdict(int)
    with open(os.path.join(BASE, "saida", "totais.csv"), encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["competenciamov"] >= "202001":
                totais[r["competenciamov"][:4]] += SINAL[r["arquivo_tipo"]] * int(r["saldo"])

    def serie(rec, medida):
        return {a: anual[(rec, medida, a)] for a in ANOS}

    dev = ("dev", "")
    medidas = sorted({m for (rec, m, _) in anual if rec == dev})
    resumo = {
        "mensal_dev": dict(sorted(mensal.items())),
        "ano_inteiro_dev": dict(sorted(cheio.items())),
        "saldo_todas_ocupacoes_ano": dict(sorted(totais.items())),
        "jan_set_dev": {m: serie(dev, m) for m in medidas},
        "jan_set_ocupacao": {
            nome: {m: serie(("cbo", c), m) for m in ("saldo", "admissoes", "desligamentos")}
            for c, nome in {**DEV, **OUTRAS}.items()
        },
        "jan_set_uf": {
            uf: serie(("uf", uf), "saldo")
            for uf in sorted({rec[1] for (rec, _, _) in anual if rec[0] == "uf"})
        },
    }
    with open(os.path.join(BASE, "saida", "resumo.json"), "w", encoding="utf-8") as f:
        json.dump(resumo, f, ensure_ascii=False, indent=1)

    print("TOTAL", resumo["saldo_todas_ocupacoes_ano"])
    print("DEV ano", resumo["ano_inteiro_dev"])
    for m, s in resumo["jan_set_dev"].items():
        print(m, *s.values())
    for nome, m in resumo["jan_set_ocupacao"].items():
        print(nome, "| saldo", *m["saldo"].values(), "| adm", *m["admissoes"].values())
    ufs = sorted(resumo["jan_set_uf"].items(), key=lambda x: x[1]["2026"])
    for uf, s in ufs[:6] + ufs[-6:]:
        print("uf", uf, *s.values())
    ult = list(resumo["mensal_dev"].items())[-18:]
    print(ult)


if __name__ == "__main__":
    main()
