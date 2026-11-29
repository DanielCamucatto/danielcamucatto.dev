#!/usr/bin/env python3
"""Lê os .7z do Novo Caged em fluxo (sem gravar o texto descompactado).

Gera em saida/:
  totais.csv  saldo, admissões e desligamentos de TODAS as ocupações, por mês e tipo de arquivo
  ti.csv      linhas das famílias ocupacionais de TI (recorte amplo, refinado na análise)

Série ajustada = MOV + FOR - EXC, agrupando por competenciamov.
"""
import csv
import glob
import os
import re
import subprocess
import sys
import unicodedata
from collections import defaultdict
from multiprocessing import Pool

BASE = os.path.dirname(os.path.abspath(__file__))
FAMILIAS = {"1425", "2122", "2123", "2124", "3171", "3172"}
COLUNAS = [
    "competenciamov", "uf", "secao", "subclasse", "saldomovimentacao",
    "cbo2002ocupacao", "categoria", "graudeinstrucao", "idade",
    "horascontratuais", "tipomovimentacao", "salario", "valorsalariofixo",
    "unidadesalariocodigo", "indtrabintermitente", "indtrabparcial", "indicadoraprendiz",
]


def limpar(nome):
    texto = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode()
    return texto.strip().lower()


def processar(caminho):
    arquivo = os.path.basename(caminho)
    tipo = re.match(r"CAGED(MOV|FOR|EXC)\d{6}\.7z$", arquivo).group(1)
    totais = defaultdict(lambda: [0, 0, 0])  # saldo, admissões, desligamentos
    linhas = []
    proc = subprocess.Popen(["7z", "x", "-so", caminho], stdout=subprocess.PIPE,
                            stderr=subprocess.DEVNULL, text=True, encoding="utf-8")
    cabecalho = [limpar(c) for c in proc.stdout.readline().rstrip("\r\n").split(";")]
    posicao = {c: i for i, c in enumerate(cabecalho)}
    faltando = [c for c in COLUNAS if c not in posicao]
    if faltando:
        raise RuntimeError(f"{arquivo}: colunas ausentes {faltando}")
    i_comp, i_saldo, i_cbo = (posicao[c] for c in
                              ("competenciamov", "saldomovimentacao", "cbo2002ocupacao"))
    indices = [posicao[c] for c in COLUNAS]
    lidas = 0
    for linha in proc.stdout:
        campos = linha.rstrip("\r\n").split(";")
        if len(campos) != len(cabecalho):
            raise RuntimeError(f"{arquivo}: linha com {len(campos)} campos")
        lidas += 1
        saldo = int(campos[i_saldo])
        t = totais[campos[i_comp]]
        t[0] += saldo
        t[1 if saldo > 0 else 2] += 1
        if campos[i_cbo][:4] in FAMILIAS:
            linhas.append([tipo] + [campos[i] for i in indices])
    if proc.wait() != 0:
        raise RuntimeError(f"{arquivo}: 7z terminou com erro")
    return arquivo, tipo, dict(totais), linhas, lidas


def main():
    arquivos = sorted(glob.glob(os.path.join(BASE, "dados", "CAGED*.7z")))
    saida = os.path.join(BASE, "saida")
    os.makedirs(saida, exist_ok=True)
    soma = defaultdict(lambda: [0, 0, 0])
    lidas = mantidas = 0
    with open(os.path.join(saida, "ti.csv"), "w", newline="", encoding="utf-8") as f:
        escritor = csv.writer(f)
        escritor.writerow(["arquivo_tipo"] + COLUNAS)
        with Pool(8) as pool:
            for n, (arquivo, tipo, totais, linhas, total) in enumerate(
                    pool.imap(processar, arquivos), 1):
                escritor.writerows(linhas)
                lidas += total
                mantidas += len(linhas)
                for comp, valores in totais.items():
                    for i, v in enumerate(valores):
                        soma[(comp, tipo)][i] += v
                if n % 40 == 0:
                    print(f"{n}/{len(arquivos)}", file=sys.stderr, flush=True)
    with open(os.path.join(saida, "totais.csv"), "w", newline="", encoding="utf-8") as f:
        escritor = csv.writer(f)
        escritor.writerow(["competenciamov", "arquivo_tipo", "saldo", "admissoes", "desligamentos"])
        for (comp, tipo), valores in sorted(soma.items()):
            escritor.writerow([comp, tipo, *valores])
    print(f"arquivos={len(arquivos)} linhas={lidas} linhas_ti={mantidas}")


if __name__ == "__main__":
    main()
