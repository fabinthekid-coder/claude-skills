#!/usr/bin/env python3
"""Procura trechos das fontes que não deixaram rastro no documento consolidado.

Para cada parágrafo ou item das fontes, mede quantas palavras relevantes
reaparecem na melhor janela do documento final e lista números e nomes
ausentes. É uma triagem lexical: reescrita forte gera falso alarme e sentido
trocado passa despercebido.

Uso: python cobertura.py final.md fonte1.md fonte2.md ... [--limiar 0.5]
Saída 0 se não houver suspeitas, 1 se houver, 2 em erro de uso.
"""
import argparse
import re
import sys
import unicodedata
from pathlib import Path

VAZIAS = set("""a o as os um uma uns umas de do da dos das em no na nos nas por pelo pela pelos pelas para
com sem sob sobre entre ate e ou mas que se como quando onde qual quais ser sao foi era sua seu suas seus isso esta
este esse essa aquele aquela ao aos mais menos muito ja nao sim tambem ha ter tem the of and to in is for""".split())
NUM = re.compile(r"\d+(?:[.,/:]\d+)*%?")


def norm(s: str) -> str:
    s = unicodedata.normalize("NFD", s)
    return "".join(c for c in s if unicodedata.category(c) != "Mn").lower()


def raiz(p: str) -> str:
    """Corte simples para aproximar flexões (contribuição, contribuições)."""
    return p[:6]


def termos(s: str) -> set[str]:
    return {raiz(p) for p in re.findall(r"[a-z]{3,}", norm(s)) if p not in VAZIAS}


def unidades(t: str) -> list[tuple[int, str]]:
    """Parágrafos e itens de lista, com a linha em que começam."""
    out, atual, ini = [], [], 0
    for n, linha in enumerate(t.splitlines() + [""], 1):
        novo_item = re.match(r"\s*(?:[-*•]|\d+[.)])\s+", linha)
        if atual and (not linha.strip() or novo_item or linha.startswith("#")):
            out.append((ini, " ".join(atual)))
            atual = []
        if linha.strip() and not linha.startswith("#"):
            if not atual:
                ini = n
            atual.append(linha.strip())
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("final", type=Path)
    ap.add_argument("fontes", nargs="+", type=Path)
    ap.add_argument("--limiar", type=float, default=0.5, help="fração mínima de termos reencontrados (padrão 0.5)")
    a = ap.parse_args()
    try:
        final = a.final.read_text(encoding="utf-8")
        fontes = [(f, f.read_text(encoding="utf-8")) for f in a.fontes]
    except OSError as e:
        print(f"erro: {e}", file=sys.stderr)
        return 2
    fin = [termos(u) for _, u in unidades(final)]
    # Janelas de duas unidades: a fusão pode ter dividido um parágrafo em dois.
    janelas = fin + [x | y for x, y in zip(fin, fin[1:])]
    nums_final = set(NUM.findall(final))
    total = suspeitas = 0
    for arq, texto in fontes:
        us = unidades(texto)
        achados = []
        for ln, u in us:
            t = termos(u)
            faltam = sorted(set(NUM.findall(u)) - nums_final)
            melhor = max((len(t & j) / len(t) for j in janelas), default=0) if t else 1.0
            if melhor < a.limiar or faltam:
                achados.append((ln, melhor, faltam, u))
        total += len(us)
        suspeitas += len(achados)
        print(f"== {arq}: {len(us)} unidades, {len(achados)} a examinar")
        for ln, melhor, faltam, u in achados:
            extra = f" | números ausentes: {', '.join(faltam)}" if faltam else ""
            print(f"  - L{ln} ({melhor:.0%} dos termos){extra}: {u[:130]}")
    print(f"\n{total - suspeitas} de {total} unidades com rastro no documento final")
    return 1 if suspeitas else 0


if __name__ == "__main__":
    sys.exit(main())
