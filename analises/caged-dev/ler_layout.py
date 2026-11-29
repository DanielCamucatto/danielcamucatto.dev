"""Lê o dicionário do Novo Caged (.xlsx) sem dependências."""
import re
import sys
import zipfile
import xml.etree.ElementTree as ET

NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
R = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"


def abas(caminho):
    z = zipfile.ZipFile(caminho)
    textos = []
    if "xl/sharedStrings.xml" in z.namelist():
        for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall("m:si", NS):
            textos.append("".join(t.text or "" for t in si.iter("{%s}t" % NS["m"])))
    rels = {r.get("Id"): r.get("Target") for r in ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))}
    for s in ET.fromstring(z.read("xl/workbook.xml")).find("m:sheets", NS):
        alvo = rels[s.get(R)].lstrip("/")
        alvo = alvo if alvo.startswith("xl/") else "xl/" + alvo
        linhas = []
        for row in ET.fromstring(z.read(alvo)).iter("{%s}row" % NS["m"]):
            celulas = []
            for c in row.findall("m:c", NS):
                v = c.find("m:v", NS)
                valor = "" if v is None else v.text
                if c.get("t") == "s" and v is not None:
                    valor = textos[int(valor)]
                elif c.get("t") == "inlineStr":
                    valor = "".join(t.text or "" for t in c.iter("{%s}t" % NS["m"]))
                celulas.append(valor)
            linhas.append(celulas)
        yield s.get("name"), linhas
