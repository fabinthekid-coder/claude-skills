#!/usr/bin/env python3
"""Compara um texto original com a versão revisada.

Mostra quantas frases ficaram intactas, a variação de tamanho e os números,
nomes próprios e citações diretas que sumiram ou apareceram.

Uso: python comparar_versoes.py original.md revisado.md [--frases]
"""
import argparse
import re
import sys
from collections import Counter
from pathlib import Path


def frases(t: str) -> list[str]:
    return [" ".join(f.split()) for f in re.split(r"(?<=[.!?])\s+|\n\s*\n", t) if f.strip()]


def numeros(t: str) -> Counter:
    return Counter(re.findall(r"\d+(?:[.,:/]\d+)*%?", t))


def citacoes(t: str) -> Counter:
    return Counter(" ".join(c.split()) for c in re.findall(r"[“\"]([^”\"]{8,})[”\"]", t))


def nomes(t: str) -> Counter:
    """Palavras capitalizadas fora do início de frase."""
    return Counter(re.findall(r"(?<=[a-zà-ÿ,;] )([A-ZÀ-Þ][\wÀ-ÿ\-]{2,})", t))


def diferenca(rotulo: str, a: Counter, b: Counter) -> None:
    sumiu, surgiu = sorted(set(a) - set(b)), sorted(set(b) - set(a))
    print(f"\n{rotulo}: {len(sumiu)} sumiram, {len(surgiu)} apareceram")
    for x in sumiu:
        print("  - sumiu:", x[:100])
    for x in surgiu:
        print("  + novo: ", x[:100])


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("original", type=Path)
    ap.add_argument("revisado", type=Path)
    ap.add_argument("--frases", action="store_true", help="lista as frases do original que mudaram ou saíram")
    a = ap.parse_args()
    try:
        o, r = a.original.read_text(encoding="utf-8"), a.revisado.read_text(encoding="utf-8")
    except OSError as e:
        print(f"erro: {e}", file=sys.stderr)
        return 2
    fo, fr = frases(o), set(frases(r))
    mudou = [f for f in fo if f not in fr]
    po, pr = len(o.split()), len(r.split())
    print(f"frases do original alteradas: {len(mudou)} de {len(fo)} ({100 * len(mudou) / max(len(fo), 1):.0f}%)")
    print(f"tamanho: {po} para {pr} palavras ({100 * (pr - po) / max(po, 1):+.0f}%)")
    diferenca("Números", numeros(o), numeros(r))
    diferenca("Nomes e siglas", nomes(o), nomes(r))
    diferenca("Citações entre aspas", citacoes(o), citacoes(r))
    if a.frases:
        print("\nFrases alteradas ou retiradas:")
        for f in mudou:
            print("  -", f[:160])
    return 0


if __name__ == "__main__":
    sys.exit(main())
