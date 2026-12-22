#!/usr/bin/env python3
"""Compara um documento com sua tradução ou versão clarificada, em Markdown.

Verifica contagem de títulos, notas, linhas de tabela e imagens; números e
links ausentes ou novos; e a proporção de tamanho por seção, que denuncia
trechos encurtados. Não avalia sentido.

Uso: python conferir_fidelidade.py original.md versao.md [--minimo 0.8]
Saída 0 se nada foi apontado, 1 se houver algo a examinar, 2 em erro de uso.
"""
import argparse
import re
import sys
from collections import Counter
from pathlib import Path

URL = re.compile(r"https?://[^\s)>\]]+")


def canonico(n: str) -> str:
    """Iguala formatos: 1,000.50, 1.000,50 e 1000.50 viram a mesma chave."""
    n = n.rstrip(".,")
    m = re.fullmatch(r"(\d{1,3}(?:([.,])\d{3})+)(?:[.,](\d{1,2}))?", n)
    if m:
        return re.sub(r"[.,]", "", m.group(1)) + ("." + m.group(3) if m.group(3) else "")
    return n.replace(",", ".")


def numeros(t: str) -> Counter:
    t = re.sub(r"\[\^[^\]]+\]:?", " ", URL.sub(" ", t))  # links e marcas de nota
    t = re.sub(r"^\s*\d+[.)]\s+", "", t, flags=re.M)  # numeração de listas
    return Counter(canonico(x) for x in re.findall(r"\d[\d.,]*", t))


def secoes(t: str) -> list[tuple[str, int]]:
    out, titulo, n = [], "(abertura)", 0
    for linha in t.splitlines():
        if re.match(r"#{1,6}\s", linha):
            out.append((titulo, n))
            titulo, n = linha.lstrip("# ").strip(), 0
        else:
            n += len(linha.split())
    return out + [(titulo, n)]


def contagens(t: str) -> dict:
    return {
        "títulos": len(re.findall(r"^#{1,6}\s", t, re.M)),
        "notas": len(re.findall(r"^\[\^[^\]]+\]:", t, re.M)),
        "linhas de tabela": len(re.findall(r"^\s*\|.*\|\s*$", t, re.M)),
        "imagens": len(re.findall(r"!\[", t)),
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("original", type=Path)
    ap.add_argument("versao", type=Path)
    ap.add_argument("--minimo", type=float, default=0.8, help="proporção mínima de palavras por seção (padrão 0.8)")
    a = ap.parse_args()
    try:
        o, v = a.original.read_text(encoding="utf-8"), a.versao.read_text(encoding="utf-8")
    except OSError as e:
        print(f"erro: {e}", file=sys.stderr)
        return 2
    problemas = 0
    print("Estrutura")
    co, cv = contagens(o), contagens(v)
    for k in co:
        ok = co[k] == cv[k]
        problemas += not ok
        print(f"  {'ok ' if ok else '!! '}{k}: {co[k]} para {cv[k]}")

    no, nv = numeros(o), numeros(v)
    faltam, sobram = sorted(set(no) - set(nv)), sorted(set(nv) - set(no))
    problemas += len(faltam) + len(sobram)
    print(f"Números\n  ausentes na versão: {', '.join(faltam) or 'nenhum'}\n  novos na versão: {', '.join(sobram) or 'nenhum'}")

    links = sorted(set(URL.findall(o)) - set(URL.findall(v)))
    problemas += len(links)
    print(f"Links ausentes: {', '.join(links) or 'nenhum'}")

    print("Tamanho por seção")
    so, sv = secoes(o), secoes(v)
    if len(so) == len(sv):
        for (t, x), (_, y) in zip(so, sv):
            if x >= 20:
                curto = y / x < a.minimo
                problemas += curto
                print(f"  {'!! ' if curto else 'ok '}{t[:50]}: {x} para {y} palavras ({y / x:.0%})")
    else:
        x, y = len(o.split()), len(v.split())
        problemas += y / max(x, 1) < a.minimo
        print(f"  seções não correspondem; total {x} para {y} palavras ({y / max(x, 1):.0%})")
    print(f"\n{problemas} ponto(s) a examinar")
    return 1 if problemas else 0


if __name__ == "__main__":
    sys.exit(main())
