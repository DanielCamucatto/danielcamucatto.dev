"""Baixa o registro oficial do MCP inteiro (todas as versões) para dados/servidores.jsonl."""
import json, time, urllib.parse, urllib.request
from pathlib import Path

BASE = "https://registry.modelcontextprotocol.io/v0/servers"
saida = Path(__file__).parent / "dados"; saida.mkdir(exist_ok=True)
cursor, total = None, 0
with open(saida / "servidores.jsonl", "w") as f:
    while True:
        q = {"limit": 100}
        if cursor: q["cursor"] = cursor
        req = urllib.request.Request(f"{BASE}?{urllib.parse.urlencode(q)}", headers={"User-Agent": "registro-mcp-analise/1.0"})
        with urllib.request.urlopen(req, timeout=60) as r:
            d = json.load(r)
        for s in d["servers"]:
            f.write(json.dumps(s, ensure_ascii=False) + "\n")
        total += len(d["servers"])
        cursor = d.get("metadata", {}).get("nextCursor")
        if not cursor: break
        time.sleep(0.2)
(saida / "coleta.txt").write_text(f"{time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())} {total} entradas\n")
print(total)
