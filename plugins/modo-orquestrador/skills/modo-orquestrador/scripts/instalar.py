#!/usr/bin/env python3
"""Configura um projeto do Claude Code no modo orquestrador.

Cria .claude/agents/executor.md, acrescenta as regras do orquestrador ao
CLAUDE.md e ajusta .claude/settings.json (limite de auto-compactação e,
opcionalmente, o modelo principal). Não sobrescreve nada sem --force.

Uso:
  python instalar.py <pasta-do-projeto> [--compactacao 40|60|nenhuma|<n>]
                     [--modelo-principal opus|sonnet|haiku] [--force]
"""
import argparse
import json
import sys
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
ASSETS = SKILL_DIR / "assets"
MARCADOR = "<!-- modo-orquestrador:inicio -->"


def instalar_executor(projeto: Path, force: bool) -> str:
    destino = projeto / ".claude" / "agents" / "executor.md"
    if destino.exists() and not force:
        return f"mantido (já existia): {destino}"
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text((ASSETS / "agents" / "executor.md").read_text(encoding="utf-8"), encoding="utf-8")
    return f"criado: {destino}"


def atualizar_claude_md(projeto: Path) -> str:
    destino = projeto / "CLAUDE.md"
    trecho = (ASSETS / "CLAUDE-orquestrador.md").read_text(encoding="utf-8")
    atual = destino.read_text(encoding="utf-8") if destino.exists() else ""
    if MARCADOR in atual:
        return f"mantido (regras já presentes): {destino}"
    separador = "\n\n" if atual and not atual.endswith("\n\n") else ""
    destino.write_text(atual + separador + trecho, encoding="utf-8")
    return f"{'atualizado' if atual else 'criado'}: {destino}"


def atualizar_settings(projeto: Path, compactacao: str, modelo: str | None) -> str:
    destino = projeto / ".claude" / "settings.json"
    dados = {}
    if destino.exists():
        try:
            dados = json.loads(destino.read_text(encoding="utf-8") or "{}")
        except json.JSONDecodeError:
            return f"NÃO alterado (JSON inválido, corrija à mão): {destino}"
    mudou = []
    if compactacao != "nenhuma":
        dados.setdefault("env", {})["CLAUDE_AUTOCOMPACT_PCT_OVERRIDE"] = str(compactacao)
        mudou.append(f"CLAUDE_AUTOCOMPACT_PCT_OVERRIDE={compactacao}")
    if modelo:
        dados["model"] = modelo
        mudou.append(f"model={modelo}")
    if not mudou:
        return "settings.json: nada a alterar"
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(json.dumps(dados, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return f"atualizado: {destino} ({', '.join(mudou)})"


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("projeto", type=Path)
    p.add_argument("--compactacao", default="40",
                   help="40 (normal), 60 (tarefas maiores), nenhuma, ou outro número de 1 a 100")
    p.add_argument("--modelo-principal", choices=["opus", "sonnet", "haiku"])
    p.add_argument("--force", action="store_true", help="sobrescreve executor.md existente")
    a = p.parse_args()

    if a.compactacao != "nenhuma":
        try:
            n = int(a.compactacao)
            assert 1 <= n <= 100
        except (ValueError, AssertionError):
            p.error("--compactacao deve ser 'nenhuma' ou um número de 1 a 100")

    projeto = a.projeto.expanduser().resolve()
    if not projeto.is_dir():
        p.error(f"pasta não encontrada: {projeto}")

    for linha in (
        instalar_executor(projeto, a.force),
        atualizar_claude_md(projeto),
        atualizar_settings(projeto, a.compactacao, a.modelo_principal),
    ):
        print("-", linha)

    if a.compactacao != "nenhuma":
        print(
            "\nObs.: em algumas versões do Claude Code o valor no settings.json é ignorado.\n"
            f"Se não surtir efeito, rode no shell: export CLAUDE_AUTOCOMPACT_PCT_OVERRIDE={a.compactacao}"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
