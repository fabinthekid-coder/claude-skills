#!/usr/bin/env python3
"""Remove duplicatas de um registro de pesquisa e calcula o fluxo de números.

O CSV segue assets/registro.csv. Colunas usadas: titulo, base, link,
identificador (DOI ou número do processo), status e motivo_exclusao.
Status aceitos: incluido, excluido_titulo, excluido_leitura, pendente.
Dois itens com identificadores diferentes nunca são fundidos.

Uso: python triagem.py registro.csv [--saida registro_limpo.csv]
Saída 0 se o fluxo fecha, 1 se há pendências ou erros, 2 em erro de uso.
"""
import argparse
import csv
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

STATUS = {"incluido", "excluido_titulo", "excluido_leitura", "pendente"}


def norm(s: str) -> str:
    s = unicodedata.normalize("NFD", s or "")
    s = "".join(c for c in s if unicodedata.category(c) != "Mn").lower()
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def chave_link(u: str) -> str:
    u = re.sub(r"^https?://(www\.)?", "", (u or "").strip(), flags=re.I)
    u = re.sub(r"([?&])(utm_[a-z]+|fbclid|gclid)=[^&#]*", r"\1", u)
    return u.split("#")[0].rstrip("/?&").lower()


def chave_id(s: str) -> str:
    s = re.sub(r"^(https?://(dx\.)?doi\.org/|doi:\s*)", "", (s or "").strip(), flags=re.I)
    return re.sub(r"[\s.\-/]", "", s).lower()


def deduplicar(itens: list[dict]) -> tuple[list[dict], list[tuple[dict, dict]]]:
    unicos, dups = [], []
    indices = ({}, {}, {})
    for it in itens:
        chaves = (chave_id(it.get("identificador")), chave_link(it.get("link")), norm(it.get("titulo")))
        par = None
        for idx, ch in zip(indices, chaves):
            cand = idx.get(ch) if ch else None
            if cand is not None:
                outro = chave_id(cand.get("identificador"))
                # "Acórdão" se repete em títulos: identificador diferente manda.
                if chaves[0] and outro and chaves[0] != outro:
                    continue
                par = cand
                break
        if par is not None:
            dups.append((it, par))
            continue
        unicos.append(it)
        for idx, ch in zip(indices, chaves):
            if ch:
                idx.setdefault(ch, it)
    return unicos, dups


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("registro", type=Path)
    ap.add_argument("--saida", type=Path)
    a = ap.parse_args()
    try:
        with a.registro.open(encoding="utf-8-sig", newline="") as f:
            leitor = csv.DictReader(f)
            campos, itens = leitor.fieldnames or [], list(leitor)
    except OSError as e:
        print(f"erro: {e}", file=sys.stderr)
        return 2
    faltam = {"titulo", "link", "status"} - set(campos)
    if faltam:
        print(f"erro: colunas ausentes: {', '.join(sorted(faltam))}", file=sys.stderr)
        return 2

    unicos, dups = deduplicar(itens)
    st = Counter((i.get("status") or "pendente").strip().lower() or "pendente" for i in unicos)
    lidos = st["incluido"] + st["excluido_leitura"]
    print(f"encontrados: {len(itens)}")
    print(f"duplicados removidos: {len(dups)}")
    print(f"triados: {len(unicos)}")
    print(f"excluídos por título: {st['excluido_titulo']}")
    print(f"lidos: {lidos}")
    print(f"excluídos após leitura: {st['excluido_leitura']}")
    print(f"incluídos: {st['incluido']}")
    if any(i.get("base") for i in unicos):
        print("incluídos por base:", ", ".join(f"{b}: {n}" for b, n in sorted(Counter(
            i.get("base", "") for i in unicos if (i.get("status") or "").strip().lower() == "incluido").items())) or "nenhum")

    problemas = [f"status desconhecido: {s} ({n})" for s, n in st.items() if s not in STATUS]
    if st["pendente"]:
        problemas.append(f"itens pendentes de triagem: {st['pendente']}")
    for i in unicos:
        s = (i.get("status") or "").strip().lower()
        if s == "incluido" and not (i.get("link") or i.get("identificador")):
            problemas.append(f"incluído sem link nem identificador: {i.get('titulo', '')[:70]}")
        if s == "excluido_leitura" and not (i.get("motivo_exclusao") or "").strip():
            problemas.append(f"excluído após leitura sem motivo: {i.get('titulo', '')[:70]}")
    for d, o in dups:
        print(f"  duplicado: {d.get('titulo', '')[:60]} ({d.get('base', '')}) = {o.get('titulo', '')[:60]} ({o.get('base', '')})")
    for p in problemas:
        print("  !!", p)
    if a.saida:
        with a.saida.open("w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=campos, extrasaction="ignore")
            w.writeheader()
            w.writerows(unicos)
        print(f"registro sem duplicatas: {a.saida}")
    return 1 if problemas else 0


if __name__ == "__main__":
    sys.exit(main())
