#!/usr/bin/env python3
"""Gera um arquivo .plugin por skill em downloads/, para instalar uma a uma.

Uso: python ferramentas/empacotar.py [nome ...]
"""
import sys
import zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def main() -> int:
    nomes = sys.argv[1:] or sorted(p.name for p in (RAIZ / "plugins").iterdir() if p.is_dir())
    destino = RAIZ / "downloads"
    destino.mkdir(exist_ok=True)
    for nome in nomes:
        pasta = RAIZ / "plugins" / nome
        if not (pasta / ".claude-plugin" / "plugin.json").exists():
            print(f"erro: plugin não encontrado: {nome}", file=sys.stderr)
            return 1
        saida = destino / f"{nome}.plugin"
        with zipfile.ZipFile(saida, "w", zipfile.ZIP_DEFLATED) as z:
            for arq in sorted(pasta.rglob("*")):
                rel = arq.relative_to(pasta)
                if arq.is_file() and not {"evals", "__pycache__"} & set(rel.parts):
                    z.write(arq, rel)
        print(saida.relative_to(RAIZ))
    return 0


if __name__ == "__main__":
    sys.exit(main())
