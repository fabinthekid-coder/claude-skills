#!/usr/bin/env python3
"""Gera um arquivo .skill por skill em dist/, para enviar ao aplicativo do Claude.

Uso: python ferramentas/empacotar.py [nome-da-skill ...]
"""
import sys
import zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def main() -> int:
    nomes = sys.argv[1:] or sorted(p.name for p in (RAIZ / "skills").iterdir() if p.is_dir())
    destino = RAIZ / "dist"
    destino.mkdir(exist_ok=True)
    for nome in nomes:
        pasta = RAIZ / "skills" / nome
        if not (pasta / "SKILL.md").exists():
            print(f"erro: skill não encontrada: {nome}", file=sys.stderr)
            return 1
        saida = destino / f"{nome}.skill"
        with zipfile.ZipFile(saida, "w", zipfile.ZIP_DEFLATED) as z:
            for arq in sorted(pasta.rglob("*")):
                rel = arq.relative_to(pasta)
                if arq.is_file() and rel.parts[0] != "evals" and "__pycache__" not in rel.parts:
                    z.write(arq, Path(nome) / rel)
        print(saida.relative_to(RAIZ))
    return 0


if __name__ == "__main__":
    sys.exit(main())
