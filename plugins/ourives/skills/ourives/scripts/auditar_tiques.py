#!/usr/bin/env python3
"""Localiza candidatos a tique de escrita genérica em textos em português.

Aponta onde olhar; não julga autoria nem qualidade. Ver references/tiques.md.

Uso: python auditar_tiques.py texto.md [outro.md ...]
"""
import argparse
import re
import statistics
import sys
import unicodedata
from pathlib import Path

# As expressões rodam sobre texto minúsculo e sem acento.
PADROES = [
    ("1 importância declarada", r"\bpapel (?:crucial|fundamental|central|essencial|vital)\b|\bsuma importancia\b|\bmarco (?:indelevel|historico)\b|\bdivisor de aguas\b"),
    ("2 gerúndio de significado", r",\s*(?:refletindo|evidenciando|destacando|ressaltando|reforcando|demonstrando|revelando|consolidando)\b"),
    ("3 paralelismo de efeito", r"\bnao (?:apenas|so|somente)\b[^.;]{1,120}?\bmas (?:tambem|sim|ainda)\b|\bnao se trata (?:apenas )?de\b|\bmais do que (?:um|uma|mero|mera|simples)\b"),
    ("4 atribuição vaga", r"\b(?:muitos|diversos|varios|alguns) (?:estudiosos|especialistas|autores|pesquisadores)\b|\ba literatura (?:aponta|mostra|indica)\b|\bamplamente reconhecid"),
    ("5 moldura editorial", r"\be (?:importante|fundamental|essencial|interessante|crucial) (?:notar|ressaltar|destacar|observar|mencionar|lembrar|salientar)\b|\b(?:vale|cabe|convem) (?:ressaltar|destacar|lembrar|mencionar|notar|salientar)\b"),
    ("9 fecho de resumo", r"\b(?:em suma|em sintese|em ultima analise|diante do exposto|por fim, conclui-se)\b"),
    ("10 abertura panorâmica", r"\bdesde (?:os primordios|tempos imemoriais)\b|\bem um mundo cada vez mais\b|\bno cenario atual\b|\bnos dias de hoje\b"),
    ("resto de conversa", r"\b(?:espero que (?:isso )?ajude|como modelo de linguagem|aqui esta o texto|se quiser, posso)\b"),
]
TRANSICOES = ("alem disso", "ademais", "outrossim", "nesse sentido", "dessa forma", "desse modo",
              "nesse contexto", "por outro lado", "diante disso", "sendo assim", "portanto")


def norm(s: str) -> str:
    """Tira acentos sem mudar o comprimento, para que as posições coincidam."""
    s = unicodedata.normalize("NFC", s)
    return "".join(unicodedata.normalize("NFD", c)[0] for c in s).lower()


def variacao(v: list[int]) -> float:
    return statistics.pstdev(v) / statistics.mean(v) if len(v) > 1 else 0.0


def auditar(texto: str) -> dict:
    texto = unicodedata.normalize("NFC", texto)
    achados = []
    for n, linha in enumerate(texto.splitlines(), 1):
        ln = norm(linha)
        for nome, rx in PADROES:
            for m in re.finditer(rx, ln):
                achados.append((nome, n, linha[max(0, m.start() - 25): m.end() + 25].strip()))
    pars = [p.strip() for p in re.split(r"\n\s*\n", texto) if p.strip() and not re.match(r"\s*(?:#|\||[-*]\s)", p)]
    frases = [f for p in pars for f in re.split(r"(?<=[.!?])\s+", p) if len(f.split()) >= 3]
    tam = [len(f.split()) for f in frases]
    palavras = len(re.findall(r"\w+", texto))
    trav = texto.count("—") + len(re.findall(r"(?<=\s)–(?=\s)", texto))
    avisos = []
    if trav:
        avisos.append(f"7 travessões: {trav} ({1000 * trav / max(palavras, 1):.1f} por mil palavras)")
    abre = [t for p in pars for t in TRANSICOES if norm(p).startswith(t)]
    if len(abre) >= 2:
        avisos.append(f"8 transição mecânica: {len(abre)} parágrafos abrem com conectivo ({', '.join(sorted(set(abre)))})")
    if len(tam) >= 10 and variacao(tam) < 0.35:
        avisos.append(f"11 ritmo uniforme: variação {variacao(tam):.2f} (abaixo de 0.35)")
    neg = len(re.findall(r"\*\*[^*\n]+\*\*", texto))
    if neg > max(3, len(pars)):
        avisos.append(f"12 negrito em excesso: {neg} ocorrências")
    return {"palavras": palavras, "frases": len(tam), "media": statistics.mean(tam) if tam else 0,
            "travessoes": trav, "avisos": avisos, "achados": achados}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("arquivos", nargs="+", type=Path)
    for arq in ap.parse_args().arquivos:
        try:
            r = auditar(arq.read_text(encoding="utf-8"))
        except OSError as e:
            print(f"erro: {e}", file=sys.stderr)
            return 2
        print(f"== {arq}: {r['palavras']} palavras, {r['frases']} frases, média {r['media']:.0f} palavras por frase")
        for a in r["avisos"]:
            print("  !", a)
        for nome, n, trecho in sorted(r["achados"]):
            print(f"  - [{nome}] L{n}: ...{trecho}...")
        if not r["avisos"] and not r["achados"]:
            print("  nada a apontar")
    return 0


if __name__ == "__main__":
    sys.exit(main())
