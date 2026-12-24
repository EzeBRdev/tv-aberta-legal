#!/usr/bin/env python3
"""Confere se os links oficiais do catalogo.json continuam vivos.

Nunca adiciona canal novo: só atualiza status.json com o resultado
e a data da conferência. Canal novo exige ficha de prova e revisão
humana (ver CONTRIBUTING.md).
"""
import json
import urllib.request
import urllib.error
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def conferir(url: str) -> dict:
    req = urllib.request.Request(url, method="GET", headers={"User-Agent": "tv-aberta-legal-checker/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            return {"vivo": resp.status < 400, "status_http": resp.status}
    except urllib.error.HTTPError as e:
        # 403/405 de proteção anti-bot não prova que o canal morreu.
        return {"vivo": e.code in (401, 403, 405), "status_http": e.code}
    except Exception as e:  # rede, DNS, timeout
        return {"vivo": False, "erro": str(e)[:200]}


def main() -> None:
    catalogo = json.loads((ROOT / "catalogo.json").read_text(encoding="utf-8"))
    hoje = date.today().isoformat()
    resultados = []
    for canal in catalogo["canais"]:
        r = conferir(canal["url_oficial"])
        resultados.append({"nome": canal["nome"], "url_oficial": canal["url_oficial"],
                           "conferido_em": hoje, **r})
        print(canal["nome"], r)
    status = {"ultima_conferencia": hoje, "canais": resultados}
    (ROOT / "status.json").write_text(
        json.dumps(status, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
