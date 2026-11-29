#!/usr/bin/env python3
"""Gera os gráficos do artigo a partir de saida/resumo.json. Uso: graficos.py <pasta de destino>"""
import json
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.ticker import FuncFormatter  # noqa: E402

BASE = os.path.dirname(os.path.abspath(__file__))
DESTINO = sys.argv[1]
AZUL, LARANJA = "#2a78d6", "#eb6834"
FUNDO, TINTA, SUAVE, GRADE = "#fcfcfb", "#0b0b0b", "#52514e", "#e4e3df"
ANOS = [str(a) for a in range(2020, 2027)]
dados = json.load(open(os.path.join(BASE, "saida", "resumo.json"), encoding="utf-8"))["jan_set_dev"]
milhar = FuncFormatter(lambda v, _: f"{v:,.0f}".replace(",", "."))


def numero(v):
    return f"{v:,.0f}".replace(",", ".")


def figura(titulo, subtitulo):
    fig, ax = plt.subplots(figsize=(8, 5), dpi=200, facecolor=FUNDO)
    fig.subplots_adjust(left=0.09, right=0.98, top=0.76, bottom=0.14)
    fig.text(0.02, 0.945, titulo, fontsize=15, fontweight="bold", color=TINTA)
    fig.text(0.02, 0.885, subtitulo, fontsize=10, color=SUAVE)
    fig.text(0.02, 0.025, "Fonte: microdados do Novo Caged (MTE), janeiro a setembro de cada ano, com ajustes.",
             fontsize=8.5, color=SUAVE)
    ax.set_facecolor(FUNDO)
    for lado in ("top", "right", "left"):
        ax.spines[lado].set_visible(False)
    ax.spines["bottom"].set_color(GRADE)
    ax.tick_params(length=0, colors=SUAVE, labelsize=9.5)
    ax.grid(axis="y", color=GRADE, linewidth=0.8)
    ax.set_axisbelow(True)
    return fig, ax


def barras(ax, posicoes, valores, largura, cor, rotulo=None, formato=numero):
    caixas = ax.bar(posicoes, valores, largura, color=cor, label=rotulo, edgecolor=FUNDO, linewidth=1.5)
    for caixa, valor in zip(caixas, valores):
        ax.annotate(formato(valor), (caixa.get_x() + caixa.get_width() / 2, valor), xytext=(0, 3),
                    textcoords="offset points", ha="center", fontsize=8.5, color=TINTA)


def salvar(fig, nome):
    fig.savefig(os.path.join(DESTINO, nome), facecolor=FUNDO)
    plt.close(fig)


x = range(len(ANOS))
fig, ax = figura("Saldo de vagas CLT em desenvolvimento",
                 "Admissões menos desligamentos, janeiro a setembro")
barras(ax, x, [dados["saldo"][a] for a in ANOS], 0.62, AZUL)
ax.set_xticks(x, ANOS)
ax.yaxis.set_major_formatter(milhar)
salvar(fig, "caged-dev-saldo.png")


def par(nome, titulo, subtitulo, a, b, rotulos, formato, eixo):
    fig, ax = figura(titulo, subtitulo)
    barras(ax, [i - 0.21 for i in x], a, 0.42, AZUL, rotulos[0], formato)
    barras(ax, [i + 0.21 for i in x], b, 0.42, LARANJA, rotulos[1], formato)
    ax.set_xticks(x, ANOS)
    ax.yaxis.set_major_formatter(eixo)
    ax.set_ylim(0, max(a + b) * 1.12)
    ax.legend(loc="lower left", bbox_to_anchor=(-0.01, 1.0), ncol=2, frameon=False,
              fontsize=9.5, labelcolor=SUAVE)
    salvar(fig, nome)


mil = lambda v: f"{v / 1000:.0f} mil"  # noqa: E731
par("caged-dev-admissoes.png", "As empresas continuam contratando",
    "Admissões e desligamentos em desenvolvimento",
    [dados["admissoes"][a] for a in ANOS], [dados["desligamentos"][a] for a in ANOS],
    ("Admissões", "Desligamentos"), mil, FuncFormatter(lambda v, _: mil(v)))
pct = lambda m: [100 * dados[m][a] / dados["desligamentos"][a] for a in ANOS]  # noqa: E731
par("caged-dev-desligamentos.png", "Quem encerra o contrato mudou",
    "Participação no total de desligamentos em desenvolvimento",
    pct("tipo:40"), pct("tipo:31"), ("A pedido de quem trabalha", "Demissão sem justa causa"),
    lambda v: f"{v:.0f}%", FuncFormatter(lambda v, _: f"{v:.0f}%"))
