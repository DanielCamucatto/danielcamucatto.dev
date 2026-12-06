"""Lê dados/servidores.jsonl e escreve saida/resumo.json.

Unidade de análise: a versão mais recente (isLatest) de cada servidor ativo.
Nenhum valor de segredo é gravado: só contagens e, para conferência manual,
o nome do servidor e da variável (saida/segredos-com-valor.txt, fora do git).
"""
import collections, json, re
from pathlib import Path

AQUI = Path(__file__).parent
(AQUI / "saida").mkdir(exist_ok=True)
OFICIAL = "io.modelcontextprotocol.registry/official"

NOME_SEGREDO = re.compile(r"(secret|token|password|passwd|api_?key|access_?key|private_?key|credential|auth)", re.I)
PLACEHOLDER = re.compile(r"^(\$|<|\{|x{3,}|\*{3,}|your|seu|sua|example|exemplo|placeholder|dummy|changeme|test|sk-\.\.\.|\.\.\.)", re.I)
TOKEN_REAL = re.compile(r"(?<![A-Za-z0-9])(sk-[A-Za-z0-9_-]{20,}|sk_live_[A-Za-z0-9]{10,}|ghp_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}"
                        r"|xox[abpr]-[A-Za-z0-9-]{10,}|AKIA[0-9A-Z]{16}|AIza[0-9A-Za-z_-]{30,})")
DOCKER_PERIGOSO = re.compile(r"(--privileged|--network[= ]host|--net[= ]host|--pid[= ]host|docker\.sock|^/:|-v\s*/:|--cap-add)")


def parece_valor_real(v):
    v = str(v or "").strip()
    if TOKEN_REAL.search(v):
        return True
    if "{" in v or "://" in v or PLACEHOLDER.match(v) or re.search(r"(x{4,}|example)", v, re.I):
        return False  # modelo ({token}), URL ou exemplo
    v = re.sub(r"^(Bearer|Basic|Token)\s+", "", v, flags=re.I)
    return len(v) >= 16 and bool(re.search(r"[A-Za-z]", v)) and bool(re.search(r"\d", v)) and " " not in v


def versoes():
    with open(AQUI / "dados" / "servidores.jsonl") as f:
        for linha in f:
            yield json.loads(linha)


todas, por_nome_primeira, atuais = 0, {}, []
token_em_qualquer_versao = set()
for d in versoes():
    todas += 1
    if any(not re.search(r"(x{4,}|example)", m.group(0), re.I) for m in TOKEN_REAL.finditer(json.dumps(d["server"]))):
        token_em_qualquer_versao.add(d["server"]["name"])
    s, m = d["server"], d.get("_meta", {}).get(OFICIAL, {})
    pub = m.get("publishedAt", "")[:7]
    if s["name"] not in por_nome_primeira or pub < por_nome_primeira[s["name"]]:
        por_nome_primeira[s["name"]] = pub
    if m.get("isLatest") and m.get("status") == "active":
        atuais.append(s)

c = collections.Counter()
registros, transportes, runtimes, cabecalhos = (collections.Counter() for _ in range(4))
docker_args, segredo_com_valor = [], []
for s in atuais:
    pacotes, remotos = s.get("packages") or [], s.get("remotes") or []
    c["servidores"] += 1
    c["com_remoto"] += bool(remotos)
    c["com_pacote"] += bool(pacotes)
    c["so_remoto"] += bool(remotos) and not pacotes
    c["so_pacote"] += bool(pacotes) and not remotos
    c["sem_nada"] += not remotos and not pacotes
    c["com_repositorio"] += bool((s.get("repository") or {}).get("url"))
    c["namespace_github"] += s["name"].startswith("io.github.")
    pede_segredo = False

    for r in remotos:
        transportes[r.get("type")] += 1
        url = r.get("url", "")
        c["remotos"] += 1
        c["remoto_http_sem_tls"] += url.startswith("http://") and not re.match(r"http://(localhost|127\.|\[::1\])", url)
        c["remoto_localhost"] += bool(re.match(r"https?://(localhost|127\.|\[::1\]|0\.0\.0\.0)", url))
        hs = r.get("headers") or []
        c["remoto_com_cabecalho"] += bool(hs)
        for h in hs:
            cabecalhos[h.get("name", "").lower()] += 1
            if h.get("isSecret") or NOME_SEGREDO.search(h.get("name", "")):
                pede_segredo = True
            if (h.get("isSecret") or NOME_SEGREDO.search(h.get("name", ""))) and (
                    parece_valor_real(h.get("value")) or parece_valor_real(h.get("default"))):
                segredo_com_valor.append((s["name"], "header", h.get("name")))

    for p in pacotes:
        registros[p.get("registryType")] += 1
        runtimes[p.get("runtimeHint") or "-"] += 1
        c["pacotes"] += 1
        if p.get("registryType") == "oci":
            ident = p.get("identifier", "")
            c["oci"] += 1
            c["oci_digest"] += "@sha256:" in ident
            c["oci_latest_ou_sem_tag"] += ident.endswith(":latest") or ":" not in ident.split("/")[-1]
        elif p.get("registryType") != "mcpb":
            c["pacote_sem_versao"] += not p.get("version")
        c["pacote_versao_latest"] += str(p.get("version", "")).lower() == "latest"
        c["mcpb_com_sha256"] += p.get("registryType") == "mcpb" and bool(p.get("fileSha256"))
        c["mcpb"] += p.get("registryType") == "mcpb"
        args = " ".join(str(a.get("value", "")) + " " + str(a.get("default", "")) for a in (p.get("runtimeArguments") or []))
        if p.get("registryType") == "oci" and DOCKER_PERIGOSO.search(args):
            docker_args.append(s["name"])
        for e in p.get("environmentVariables") or []:
            nome = e.get("name", "")
            secreto = e.get("isSecret") or NOME_SEGREDO.search(nome)
            c["variaveis"] += 1
            c["variaveis_marcadas_secretas"] += bool(e.get("isSecret"))
            c["variaveis_nome_de_segredo_sem_isSecret"] += bool(NOME_SEGREDO.search(nome)) and not e.get("isSecret")
            if secreto:
                pede_segredo = True
                if parece_valor_real(e.get("default")) or parece_valor_real(e.get("value")):
                    segredo_com_valor.append((s["name"], "env", nome))
    c["pede_segredo"] += pede_segredo

crescimento = collections.Counter(por_nome_primeira.values())
resumo = {
    "versoes_no_registro": todas,
    "servidores_distintos": len(por_nome_primeira),
    "contagens": dict(c),
    "segredo_com_valor_preenchido": len(segredo_com_valor),
    "servidores_com_segredo_preenchido": len({n for n, _, _ in segredo_com_valor}),
    "servidores_com_token_de_formato_conhecido_em_alguma_versao": len(token_em_qualquer_versao),
    "oci_com_argumento_docker_perigoso": len(docker_args),
    "registros": registros.most_common(),
    "transportes_remotos": transportes.most_common(),
    "runtimes": runtimes.most_common(10),
    "cabecalhos": cabecalhos.most_common(10),
    "novos_servidores_por_mes": sorted(crescimento.items()),
}
(AQUI / "saida" / "resumo.json").write_text(json.dumps(resumo, ensure_ascii=False, indent=2))
(AQUI / "saida" / "segredos-com-valor.txt").write_text("".join(f"{n}\t{t}\t{v}\n" for n, t, v in segredo_com_valor))
(AQUI / "saida" / "token-conhecido.txt").write_text("".join(f"{n}\n" for n in sorted(token_em_qualquer_versao)))
(AQUI / "saida" / "docker-perigoso.txt").write_text("".join(f"{n}\n" for n in docker_args))
print(json.dumps(resumo, ensure_ascii=False, indent=2))
