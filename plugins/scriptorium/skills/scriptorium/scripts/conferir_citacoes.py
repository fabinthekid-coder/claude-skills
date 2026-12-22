#!/usr/bin/env python3
"""Cruza citações autor-data com a lista de referências de um texto em Markdown.

Aponta: citação sem referência, referência sem citação, citação direta sem
página e marcações pendentes. Reconhece (SILVA, 2019, p. 3), (Silva; Souza,
2020) e Silva (2019). Em "A apud B", exige só B na lista. Não cobre notas de
rodapé nem estilo numérico, e pode tomar "Lisboa (1755)" por citação.

Uso: python conferir_citacoes.py texto.md [--referencias refs.md]
Saída 0 se nada foi apontado, 1 se houver algo a revisar, 2 em erro de uso.
"""
import argparse
import re
import sys
import unicodedata
from pathlib import Path

ANO = r"(?:1[0-9]{3}|20[0-9]{2})[a-z]?"
NOME = r"[A-ZÀ-Þ][\wÀ-ÿ'’\-]+"
TITULO_REFS = re.compile(r"^#{0,6}\s*\**(refer[êe]ncias|bibliografia|references)\b.*$", re.I | re.M)
PENDENTE = re.compile(r"\[(?:FONTE PENDENTE|VERIFICAR|INSERIR)[^\]]*\]", re.I)
# Palavras capitalizadas que podem preceder "(1998)" sem serem autores.
NAO_AUTOR = {"em", "no", "na", "lei", "constituicao", "decreto", "resolucao", "seculo", "brasil"}
PARTICULAS = {"da", "de", "do", "dos", "das", "e", "van", "von"}


def norm(s: str) -> str:
    s = unicodedata.normalize("NFD", s)
    return "".join(c for c in s if unicodedata.category(c) != "Mn").lower().strip()


def separar(texto: str) -> tuple[str, str]:
    achados = list(TITULO_REFS.finditer(texto))
    if not achados:
        return texto, ""
    m = achados[-1]
    return texto[: m.start()], texto[m.end():]


def sobrenome(autor: str) -> str:
    """Primeiro sobrenome do primeiro autor, sem partículas."""
    autor = re.sub(r"\b(apud|cf\.?|ver|et al\.?)\b", " ", autor, flags=re.I)
    primeiro = re.split(r";|&|,|\s+e\s+", autor.strip())[0]
    partes = [p for p in re.findall(r"[\wÀ-ÿ'’\-]+", primeiro) if norm(p) not in PARTICULAS]
    return norm(partes[-1]) if partes else ""


def citacoes(corpo: str) -> list[tuple[str, str, int]]:
    out = []
    linha = lambda pos: corpo.count("\n", 0, pos) + 1
    for m in re.finditer(r"\(([^()]*?\b" + ANO + r"[^()]*)\)", corpo):
        # Vários autores com um só ano usam ";" também: só separa após um ano.
        pedacos = re.split(r"(?<=[0-9a-z]);\s*(?=" + NOME + r"[^;]*,\s*" + ANO + ")", m.group(1))
        for p in pedacos:
            p = re.split(r"\bapud\b", p)[-1]  # em "A apud B", só B vai às referências
            c = re.match(r"\s*(?:cf\.?\s+|ver\s+)?(.+?),?\s+(" + ANO + r")\b", p)
            if c and re.search(NOME, c.group(1)):
                s = sobrenome(c.group(1))
                if s and s not in NAO_AUTOR:
                    out.append((s, c.group(2), linha(m.start())))
    for m in re.finditer(r"(" + NOME + r")(?:\s+et al\.?|\s+e\s+" + NOME + r")?\s+\((" + ANO + r")\b(?!\s+apud)", corpo):
        s = norm(m.group(1))
        if s not in NAO_AUTOR:
            out.append((s, m.group(2), linha(m.start())))
    return out


def referencias(bloco: str) -> list[tuple[str, set[str], str]]:
    itens = []
    for bruto in re.split(r"\n\s*\n|\n(?=\s*[-*]\s)", bloco):
        t = re.sub(r"^\s*(?:[-*]|\d+[.)])\s+", "", " ".join(bruto.split()))
        anos = set(re.findall(r"\b" + ANO + r"\b", t))
        if t and anos and not t.startswith("#"):
            itens.append((norm(t), anos, t))
    return itens


def diretas_sem_pagina(corpo: str) -> list[tuple[int, str]]:
    out = []
    for m in re.finditer(r"[“\"]([^”\"\n]{25,})[”\"]\s*(\([^()]*\))?", corpo):
        par = m.group(2) or ""
        antes = corpo[max(0, m.start() - 140): m.start()]
        fonte = par if re.search(ANO, par) else antes + par
        if re.search(ANO, fonte) and not re.search(r"\b(p|pp|v|art|cap|§)\.?\s*\d|§\s*\d|\b\d+[,:]\d+", fonte):
            out.append((corpo.count("\n", 0, m.start()) + 1, m.group(1)[:60]))
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("texto", type=Path)
    ap.add_argument("--referencias", type=Path)
    a = ap.parse_args()
    try:
        corpo, refs = separar(a.texto.read_text(encoding="utf-8"))
        if a.referencias:
            refs = a.referencias.read_text(encoding="utf-8")
    except OSError as e:
        print(f"erro: {e}", file=sys.stderr)
        return 2
    cits, itens = citacoes(corpo), referencias(refs)
    usados, orfas = set(), []
    for s, ano, ln in cits:
        # O sobrenome tem de estar no começo da referência, onde ficam os autores.
        acha = [i for i, (t, anos, _) in enumerate(itens)
                if ano in anos and re.search(r"\b" + re.escape(s) + r"\b", t[:120])]
        usados.update(acha)
        if not acha:
            orfas.append((ln, s, ano))
    sem_uso = [r[2] for i, r in enumerate(itens) if i not in usados]
    sem_pag = diretas_sem_pagina(corpo)
    pend = [(corpo.count("\n", 0, m.start()) + 1, m.group(0)) for m in PENDENTE.finditer(corpo)]

    print(f"{len(cits)} citações, {len(itens)} referências")
    if not itens:
        print("AVISO: nenhuma lista de referências encontrada")
    for titulo, linhas in (
        ("Citação sem referência", [f"L{l}: {s}, {y}" for l, s, y in orfas]),
        ("Referência sem citação", [r[:110] for r in sem_uso]),
        ("Citação direta sem página", [f"L{l}: {t}..." for l, t in sem_pag]),
        ("Marcação pendente", [f"L{l}: {t}" for l, t in pend]),
    ):
        print(f"\n{titulo}: {len(linhas)}")
        for x in linhas:
            print("  -", x)
    return 1 if (orfas or sem_uso or sem_pag or pend) else 0


if __name__ == "__main__":
    sys.exit(main())
