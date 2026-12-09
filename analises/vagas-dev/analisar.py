"""Lê dados/vagas.jsonl e escreve saida/resumo.json.

Regras (ver README):
- Período: janeiro a novembro de cada ano, de 2021 a 2026.
- Texto analisado: só as seções que descrevem o trabalho (descrição, requisitos, diferenciais,
  responsabilidades...). Apresentação da empresa, benefícios e "como se candidatar" ficam fora,
  porque texto padrão de recrutadora ("usamos IA para cruzar o seu CV") não é requisito da vaga.
- Peso: cada empresa conta uma vez por ano (empresa = nome no fim do título, no formato sugerido
  pelos repositórios "[Remoto] Cargo - Empresa"). Uma empresa "pede X" no ano se alguma vaga dela pede.
"""
import collections, json, re
from pathlib import Path

AQUI = Path(__file__).parent
(AQUI / "saida").mkdir(exist_ok=True)
ANOS = [str(a) for a in range(2021, 2027)]

SECAO_DO_TRABALHO = re.compile(
    r"requisit|descri|diferencia|responsabil|atividade|atribui|requirement|job description|desej|obrigat|"
    r"esperamos|qualifica|responsibilit|nice to have|stack|tecnologia|o que voc|what you|skills|competên", re.I)

# Siglas curtas (IA, AI, RAG, MCP, LLM) só em maiúsculas: "E aí, se identificou?" não é "AI".
SIGLA_IA = r"(?-i:\b(IA|AI|LLMs?|RAG|MCP|GenAI)\b)"
TERMOS = {
    "ia": SIGLA_IA + r"|\b(GPT|ChatGPT|OpenAI|Anthropic|intelig[eê]ncia artificial|machine learning|LangChain|"
          r"agentes? de IA|AI agents?|agentic|generative|generativa|Copilot|Claude|embeddings?)\b",
    "construir_com_ia": r"(?-i:\b(LLMs?|RAG|MCP|GenAI)\b)|\b(LangChain|LlamaIndex|OpenAI|Anthropic|embeddings?|"
          r"agentes? de IA|AI agents?|agentic|generative AI|IA generativa|machine learning|vector (db|database)|"
          r"banco vetorial|prompt engineering|engenharia de prompt|fine[- ]tuning)\b",
    "usar_ia_para_programar": r"\b(Copilot|Cursor|Claude Code|Codex|Windsurf|ferramentas? de (?-i:IA)|assistentes? de (?-i:IA)|"
          r"(?-i:AI)[- ]assisted|(?-i:AI) coding|(?-i:AI) tools|c[oó]digo (escrito|gerado) por (?-i:IA)|"
          r"(?-i:IA) (no|para o|aplicada ao) desenvolvimento|desenvolvimento (assistido|apoiado) por (?-i:IA))\b",
    "ingles": r"\b(ingl[eê]s|english)\b",
    "testes": r"\b(testes?|TDD|jest|cypress|playwright|vitest|pytest|junit)\b",
    "cloud": r"(?-i:\b(AWS|GCP)\b)|\b(Azure|cloud|nuvem)\b",
    "produto_negocio": r"\b(produto|neg[oó]cios?|stakeholders?|regras? de neg[oó]cio|product)\b",
    "fullstack": r"\bfull[ -]?stack\b",
    "typescript": r"\btypescript\b",
    "python": r"\bpython\b",
    "java": r"\bjava\b(?!script)",
    "php": r"\bphp\b",
    "node": r"\bnode(\.?js)?\b",
    "react": r"\breact\b",
}
TERMOS = {k: re.compile(v, re.I) for k, v in TERMOS.items()}
NIVEIS = {"Júnior", "Pleno", "Sênior", "Especialista", "Estagiário", "Estágio"}
ROTULOS = ["Júnior", "Pleno", "Sênior", "Especialista", "CLT", "PJ", "Remoto", "Híbrido", "Presencial"]


def texto_do_trabalho(corpo):
    partes = re.split(r"^#{1,4}\s*(.+?)\s*$", corpo, flags=re.M)
    if len(partes) == 1:
        return corpo  # vaga sem seções: usa o texto todo
    return "\n".join(partes[i + 1] for i in range(1, len(partes) - 1, 2) if SECAO_DO_TRABALHO.search(partes[i]))


def empresa(v):
    t = v["titulo"]
    for sep in (" - ", " @ ", " | ", " – ", " at "):
        if sep in t:
            nome = re.sub(r"[^\w ]", "", t.rsplit(sep, 1)[1].lower()).strip()
            if nome and nome not in {"nomedaempresa", "empresa", "confidencial"}:
                return nome
    return f"sem-nome-{v['repo']}-{v['numero']}"


vagas = [json.loads(l) for l in open(AQUI / "dados" / "vagas.jsonl")]
vagas = [v for v in vagas if v["criada"][:4] in ANOS and v["criada"][5:7] != "12"]

resumo = {"periodo": "janeiro a novembro", "vagas": {}, "empresas": {}, "rotulos": {}, "termos_vagas": {},
          "termos_empresas": {}, "nivel": {}, "contrato": {}, "maiores_publicadores_2026": []}
for ano in ANOS:
    g = [v for v in vagas if v["criada"][:4] == ano]
    resumo["vagas"][ano] = len(g)
    resumo["rotulos"][ano] = {r: round(sum(r in v["rotulos"] for v in g) / len(g), 4) for r in ROTULOS}
    # Entre as vagas que têm rótulo de nível (ou de contrato): uma vaga pode ter mais de um.
    com_nivel = [v for v in g if set(v["rotulos"]) & NIVEIS]
    com_contrato = [v for v in g if set(v["rotulos"]) & {"CLT", "PJ"}]
    resumo["nivel"][ano] = {
        "cobertura": round(len(com_nivel) / len(g), 4),
        "junior_estagio": round(sum(bool(set(v["rotulos"]) & {"Júnior", "Estagiário", "Estágio"}) for v in com_nivel) / len(com_nivel), 4),
        "pleno": round(sum("Pleno" in v["rotulos"] for v in com_nivel) / len(com_nivel), 4),
        "senior_especialista": round(sum(bool(set(v["rotulos"]) & {"Sênior", "Especialista"}) for v in com_nivel) / len(com_nivel), 4),
    }
    resumo["contrato"][ano] = {
        "cobertura": round(len(com_contrato) / len(g), 4),
        "pj": round(sum("PJ" in v["rotulos"] for v in com_contrato) / len(com_contrato), 4),
        "clt": round(sum("CLT" in v["rotulos"] for v in com_contrato) / len(com_contrato), 4),
    }
    por_empresa = collections.defaultdict(set)
    for v in g:
        txt = v["titulo"] + "\n" + texto_do_trabalho(v["corpo"])
        achados = {k for k, p in TERMOS.items() if p.search(txt)}
        v["_achados"] = achados
        por_empresa[empresa(v)] |= achados
    resumo["empresas"][ano] = len(por_empresa)
    resumo["termos_vagas"][ano] = {k: round(sum(k in v["_achados"] for v in g) / len(g), 4) for k in TERMOS}
    resumo["termos_empresas"][ano] = {k: round(sum(k in a for a in por_empresa.values()) / len(por_empresa), 4)
                                      for k in TERMOS}
    if ano == "2026":
        c = collections.Counter(empresa(v) for v in g)
        resumo["maiores_publicadores_2026"] = [[n, q] for n, q in c.most_common(5) if not n.startswith("sem-nome")]

(AQUI / "saida" / "resumo.json").write_text(json.dumps(resumo, ensure_ascii=False, indent=2))
for ano in ANOS:
    te, tv = resumo["termos_empresas"][ano], resumo["termos_vagas"][ano]
    print(ano, resumo["vagas"][ano], "vagas", resumo["empresas"][ano], "empresas |",
          " ".join(f"{k}:{tv[k]:.0%}/{te[k]:.0%}" for k in ["ia", "construir_com_ia", "usar_ia_para_programar", "ingles", "testes", "produto_negocio", "fullstack"]))
