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
FONTE = "Fonte: API do registro oficial do MCP (registry.modelcontextprotocol.io), coleta de dezembro de 2026."
r = json.load(open(os.path.join(BASE, "saida", "resumo.json"), encoding="utf-8"))
c = r["contagens"]


def numero(v):
    return f"{v:,.0f}".replace(",", ".")


def figura(titulo, subtitulo):
    fig, ax = plt.subplots(figsize=(8, 5), dpi=200, facecolor=FUNDO)
    fig.subplots_adjust(left=0.09, right=0.98, top=0.76, bottom=0.19)
    fig.text(0.02, 0.945, titulo, fontsize=15, fontweight="bold", color=TINTA)
    fig.text(0.02, 0.885, subtitulo, fontsize=10, color=SUAVE)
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


# 1. Crescimento: servidores novos por mês
meses = [(m, n) for m, n in r["novos_servidores_por_mes"] if m]
rot = {"01": "jan", "02": "fev", "03": "mar", "04": "abr", "05": "mai", "06": "jun",
       "07": "jul", "08": "ago", "09": "set", "10": "out", "11": "nov", "12": "dez"}
fig, ax = figura("Servidores novos no registro oficial do MCP, por mês",
                 "Mês da primeira versão publicada de cada servidor")
x = range(len(meses))
cores = [LARANJA if m.endswith("-12") and m.startswith("2026") else AZUL for m, _ in meses]
ax.bar(x, [n for _, n in meses], 0.7, color=cores, edgecolor=FUNDO, linewidth=1)
ax.set_xticks(list(x), [f"{rot[m[5:]]}\n{m[2:4]}" if m[5:] == "01" or i == 0 else rot[m[5:]]
                        for i, (m, _) in enumerate(meses)], fontsize=8)
ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: numero(v)))
ultimo = meses[-1]
if ultimo[0] == "2026-12":
    fig.text(0.02, 0.06, "Dezembro de 2026: só os primeiros dias do mês.", fontsize=8.5, color=SUAVE)
salvar(fig, "registro-mcp-crescimento.png")

# 2. Onde o servidor roda e quanta confiança pede
fig, ax = figura("O que cada servidor pede para você",
                 f"Versão mais recente de {numero(c['servidores'])} servidores ativos")
itens = [
    ("Roda no servidor\nde outra pessoa", c["com_remoto"]),
    ("Roda na sua\nmáquina (pacote)", c["com_pacote"]),
    ("Pede algum segredo\n(token, chave, senha)", c["pede_segredo"]),
    ("Sem link para o\ncódigo-fonte", c["servidores"] - c["com_repositorio"]),
]
x = range(len(itens))
caixas = ax.bar(x, [v for _, v in itens], 0.6, color=[AZUL, AZUL, LARANJA, LARANJA], edgecolor=FUNDO)
for cx, (_, v) in zip(caixas, itens):
    ax.annotate(f"{numero(v)}\n({v / c['servidores']:.0%})", (cx.get_x() + cx.get_width() / 2, v), xytext=(0, 3),
                textcoords="offset points", ha="center", fontsize=9, color=TINTA)
ax.set_xticks(list(x), [n for n, _ in itens])
ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: numero(v)))
ax.set_ylim(0, c["servidores"] * 0.8)
fig.text(0.02, 0.06, "Um servidor pode estar em mais de uma barra.", fontsize=8.5, color=SUAVE)
salvar(fig, "registro-mcp-confianca.png")
print("ok")
