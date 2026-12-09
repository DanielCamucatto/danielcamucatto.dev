#!/usr/bin/env python3
"""Gera os gráficos do artigo a partir de saida/resumo.json. Uso: graficos.py <pasta de destino>"""
import json
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.ticker import FuncFormatter, PercentFormatter  # noqa: E402

BASE = os.path.dirname(os.path.abspath(__file__))
DESTINO = sys.argv[1]
AZUL, LARANJA, CINZA = "#2a78d6", "#eb6834", "#9a9893"
FUNDO, TINTA, SUAVE, GRADE = "#fcfcfb", "#0b0b0b", "#52514e", "#e4e3df"
FONTE = "Fonte: issues de backend-br/vagas e frontendbr/vagas no GitHub, janeiro a novembro de cada ano."
r = json.load(open(os.path.join(BASE, "saida", "resumo.json"), encoding="utf-8"))
ANOS = [str(a) for a in range(2021, 2027)]


def numero(v):
    return f"{v:,.0f}".replace(",", ".")


def figura(titulo, subtitulo, nota=None):
    fig, ax = plt.subplots(figsize=(8, 5), dpi=200, facecolor=FUNDO)
    fig.subplots_adjust(left=0.09, right=0.98, top=0.76, bottom=0.19)
    fig.text(0.02, 0.945, titulo, fontsize=15, fontweight="bold", color=TINTA)
    fig.text(0.02, 0.885, subtitulo, fontsize=10, color=SUAVE)
    if nota:
        fig.text(0.02, 0.06, nota, fontsize=8.5, color=SUAVE)
    fig.text(0.02, 0.025, FONTE, fontsize=8.5, color=SUAVE)
    ax.set_facecolor(FUNDO)
    for lado in ("top", "right", "left"):
        ax.spines[lado].set_visible(False)
    ax.spines["bottom"].set_color(GRADE)
    ax.tick_params(length=0, colors=SUAVE, labelsize=9.5)
    ax.grid(axis="y", color=GRADE, linewidth=0.8)
    ax.set_axisbelow(True)
    return fig, ax


def salvar(fig, nome):
    fig.savefig(os.path.join(DESTINO, nome), facecolor=FUNDO)
    plt.close(fig)


# 1. Volume de vagas
x = range(len(ANOS))
fig, ax = figura("Vagas publicadas nos repositórios da comunidade", "backend-br/vagas + frontendbr/vagas, janeiro a novembro")
caixas = ax.bar(x, [r["vagas"][a] for a in ANOS], 0.62, color=AZUL, edgecolor=FUNDO)
for c, a in zip(caixas, ANOS):
    ax.annotate(numero(r["vagas"][a]), (c.get_x() + c.get_width() / 2, c.get_height()), xytext=(0, 3),
                textcoords="offset points", ha="center", fontsize=8.5, color=TINTA)
ax.set_xticks(list(x), ANOS)
ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: numero(v)))
salvar(fig, "vagas-dev-volume.png")

# 2. IA nas vagas (por empresa)
fig, ax = figura("Empresas que pedem IA na descrição da vaga", "Cada empresa conta uma vez por ano; só as seções sobre o trabalho",
                 "Uma empresa pode estar nas duas linhas de baixo.")
te = r["termos_empresas"]
series = [("Cita IA", "ia", LARANJA, 2.6), ("Construir produto com IA (LLM, RAG, agentes)", "construir_com_ia", AZUL, 1.8),
          ("Usar IA para programar (Copilot, Cursor, Claude Code)", "usar_ia_para_programar", CINZA, 1.8)]
for rotulo, chave, cor, lw in series:
    ys = [te[a][chave] for a in ANOS]
    ax.plot(ANOS, ys, color=cor, linewidth=lw, marker="o", markersize=4, label=rotulo)
    ax.annotate(f"{ys[-1]:.0%}", (ANOS[-1], ys[-1]), xytext=(6, 0), textcoords="offset points", va="center", fontsize=9, color=cor)
ax.yaxis.set_major_formatter(PercentFormatter(1, decimals=0))
ax.set_ylim(0, 0.4)
ax.legend(frameon=False, fontsize=8.5, loc="upper left", labelcolor=SUAVE)
salvar(fig, "vagas-dev-ia.png")

# 3. 2021 x 2026
itens = [
    ("Sênior ou\nespecialista", r["nivel"]["2021"]["senior_especialista"], r["nivel"]["2026"]["senior_especialista"]),
    ("Pleno", r["nivel"]["2021"]["pleno"], r["nivel"]["2026"]["pleno"]),
    ("Júnior ou\nestágio", r["nivel"]["2021"]["junior_estagio"], r["nivel"]["2026"]["junior_estagio"]),
    ("PJ", r["contrato"]["2021"]["pj"], r["contrato"]["2026"]["pj"]),
    ("Inglês", te["2021"]["ingles"], te["2026"]["ingles"]),
    ("Full stack", te["2021"]["fullstack"], te["2026"]["fullstack"]),
]
fig, ax = figura("O que mudou no pedido: 2021 × 2026", "Nível e contrato: % das vagas com o rótulo; inglês e full stack: % das empresas",
                 "Uma vaga pode ter mais de um nível (ex.: pleno e sênior).")
x = range(len(itens))
for desloc, idx, cor, ano in [(-0.19, 1, CINZA, "2021"), (0.19, 2, LARANJA, "2026")]:
    caixas = ax.bar([i + desloc for i in x], [it[idx] for it in itens], 0.36, color=cor, label=ano, edgecolor=FUNDO)
    for c in caixas:
        ax.annotate(f"{c.get_height():.0%}", (c.get_x() + c.get_width() / 2, c.get_height()), xytext=(0, 3),
                    textcoords="offset points", ha="center", fontsize=8, color=TINTA)
ax.set_xticks(list(x), [it[0] for it in itens])
ax.yaxis.set_major_formatter(PercentFormatter(1, decimals=0))
ax.set_ylim(0, 0.95)
ax.legend(frameon=False, fontsize=9, loc="upper right", labelcolor=SUAVE)
salvar(fig, "vagas-dev-perfil.png")
print("ok")
