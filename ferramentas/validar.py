#!/usr/bin/env python3
"""Valida todas as skills do repositório. Requer pyyaml.

Uso: python ferramentas/validar.py
"""
import json
import re
import sys
from pathlib import Path

import yaml

RAIZ = Path(__file__).resolve().parent.parent
# Anteriores ao padrão da coleção: ainda sem casos em evals/ e sem "Pronto quando".
ANTERIORES = {"carrossel-viral-de-nicho", "modo-orquestrador"}


def validar(pasta: Path, readme: str) -> list[str]:
    erros = []
    arq = pasta / "SKILL.md"
    if not arq.exists():
        return ["falta SKILL.md"]
    texto = arq.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", texto, re.S)
    if not m:
        return ["cabeçalho ausente ou malformado"]
    try:
        cab = yaml.safe_load(m.group(1))
    except yaml.YAMLError as e:
        return [f"cabeçalho inválido: {e}"]
    if not isinstance(cab, dict):
        return ["cabeçalho inválido"]
    nome, desc = str(cab.get("name", "")), str(cab.get("description", ""))
    if nome != pasta.name:
        erros.append(f"name '{nome}' difere da pasta")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", nome) or len(nome) > 64:
        erros.append("name fora do padrão")
    if not 50 <= len(desc) <= 1024:
        erros.append(f"description com {len(desc)} caracteres (use de 50 a 1024)")
    if "<" in desc or ">" in desc:
        erros.append("description contém < ou >")
    if len(texto.splitlines()) > 500:
        erros.append("SKILL.md passa de 500 linhas")
    if pasta.name not in ANTERIORES and "## Pronto quando" not in texto:
        erros.append("falta a seção 'Pronto quando'")
    # Todo arquivo de apoio citado existe, e todo arquivo existente é citado.
    citados = set(re.findall(r"\b((?:references|scripts|assets)/[\w.\-/]+\.\w+)", texto))
    existentes = {str(p.relative_to(pasta).as_posix()) for d in ("references", "scripts", "assets")
                  for p in (pasta / d).rglob("*") if p.is_file() and "__pycache__" not in p.parts}
    erros += [f"citado e inexistente: {c}" for c in sorted(citados - existentes)]
    erros += [f"existe e não é citado: {c}" for c in sorted(existentes - citados)]
    casos = [c for c in (pasta / "evals").glob("*") if c.is_dir()]
    if pasta.name not in ANTERIORES and len(casos) < 2:
        erros.append("menos de dois casos em evals/")
    for c in casos:
        for obrig in ("prompt.md", "case.yaml"):
            if not (c / obrig).exists():
                erros.append(f"evals/{c.name}: falta {obrig}")
        if not list((c / "graders").glob("*.md")):
            erros.append(f"evals/{c.name}: sem critérios em graders/")
    if f"(plugins/{pasta.name})" not in readme:
        erros.append("não aparece no README")
    return erros


def validar_plugin(raiz: Path, catalogo: dict) -> list[str]:
    erros = []
    for obrig in ("README.md", ".claude-plugin/plugin.json"):
        if not (raiz / obrig).exists():
            return [f"falta {obrig}"]
    man = json.loads((raiz / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
    if man.get("name") != raiz.name:
        erros.append("name do plugin.json difere da pasta")
    if man.get("license") and not (raiz / "LICENSE").exists():
        erros.append("plugin.json declara licença, mas falta LICENSE")
    item = catalogo.get(raiz.name)
    if not item:
        erros.append("não aparece no marketplace.json")
    elif item["source"] != f"./plugins/{raiz.name}" or item["description"] != man.get("description"):
        erros.append("marketplace.json e plugin.json divergem")
    return erros


def main() -> int:
    readme = (RAIZ / "README.md").read_text(encoding="utf-8")
    mercado = json.loads((RAIZ / ".claude-plugin/marketplace.json").read_text(encoding="utf-8"))
    catalogo = {p["name"]: p for p in mercado["plugins"]}
    pastas = sorted(p for p in (RAIZ / "plugins").iterdir() if p.is_dir())
    falhas = 0
    for nome in sorted(set(catalogo) - {p.name for p in pastas}):
        falhas += 1
        print(f"FALHA  {nome}: está no marketplace.json, mas não existe a pasta")
    for p in pastas:
        erros = validar_plugin(p, catalogo) + validar(p / "skills" / p.name, readme)
        falhas += len(erros)
        print(("ok     " if not erros else "FALHA  ") + p.name)
        for e in erros:
            print("         -", e)
    print(f"{len(pastas)} skills, {falhas} problema(s)")
    return 1 if falhas or not pastas else 0


if __name__ == "__main__":
    sys.exit(main())
