"""Baixa as issues (vagas) de backend-br/vagas e frontendbr/vagas criadas de 2021 em diante.

Usa a API do GitHub com o token de GH_TOKEN (só leitura de dados públicos).
Saída: dados/vagas.jsonl (uma vaga por linha: repo, número, data, título, rótulos, corpo).
"""
import json, os, time, urllib.request
from pathlib import Path

REPOS = ["backend-br/vagas", "frontendbr/vagas"]
DESDE = "2021-01-01T00:00:00Z"
saida = Path(__file__).parent / "dados"; saida.mkdir(exist_ok=True)
cab = {"Accept": "application/vnd.github+json", "User-Agent": "analise-vagas-dev",
       "Authorization": f"Bearer {os.environ['GH_TOKEN']}"}

total = 0
with open(saida / "vagas.jsonl", "w") as f:
    for repo in REPOS:
        url = f"https://api.github.com/repos/{repo}/issues?state=all&since={DESDE}&per_page=100&sort=created&direction=desc"
        while url:
            with urllib.request.urlopen(urllib.request.Request(url, headers=cab), timeout=60) as r:
                itens = json.load(r)
                link = r.headers.get("Link", "")
            for i in itens:
                if "pull_request" in i or i["created_at"] < DESDE:
                    continue
                f.write(json.dumps({"repo": repo, "numero": i["number"], "criada": i["created_at"],
                                    "estado": i["state"], "titulo": i["title"],
                                    "rotulos": [l["name"] for l in i["labels"]],
                                    "corpo": i["body"] or ""}, ensure_ascii=False) + "\n")
                total += 1
            url = next((p.split(";")[0].strip(" <>") for p in link.split(",") if 'rel="next"' in p), None)
            time.sleep(0.3)
(saida / "coleta.txt").write_text(f"{time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())} {total} vagas\n")
print(total)
