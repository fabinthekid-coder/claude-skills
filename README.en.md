![Claude Skills: twelve working methods in Portuguese](assets/banner.png)

# Claude Skills in Portuguese

Twelve skills that teach Claude to write, research, communicate and automate with method: clear steps, a definition of done and a final check. The skills themselves are written in Brazilian Portuguese.

[![Validação](https://github.com/fabinthekid-coder/claude-skills/actions/workflows/validar.yml/badge.svg)](https://github.com/fabinthekid-coder/claude-skills/actions/workflows/validar.yml)

[Português](README.md)

## Install

In Claude Code:

```
/plugin marketplace add fabinthekid-coder/claude-skills
```

```
/plugin install ourives@skills-em-portugues
```

## Skills

### Writing and editing

| Skill | What it does |
|---|---|
| [**scriptorium**](plugins/scriptorium) | Writes long, source-based texts with a thesis, a paragraph plan and verification levels for sources. |
| [**ourives**](plugins/ourives) | Edits with minimal intervention and keeps the author's voice. |
| [**palimpsesto**](plugins/palimpsesto) | Merges several documents into one without losing content or hiding disagreements. |
| [**pedra-de-roseta**](plugins/pedra-de-roseta) | Translates or clarifies a whole document with full fidelity. |

### Research and study

| Skill | What it does |
|---|---|
| [**astrolabio**](plugins/astrolabio) | Runs systematic searches with a protocol and a reproducible log. |
| [**lupa-e-lampiao**](plugins/lupa-e-lampiao) | Close reading, one unit at a time, with interpreters who disagree. |
| [**advocatus-diaboli**](plugins/advocatus-diaboli) | Finds blind spots and asks the hard questions first. |
| [**sabatina**](plugins/sabatina) | Trains for exams, thesis defences and interviews. |

### Communication

| Skill | What it does |
|---|---|
| [**vitral**](plugins/vitral) | Turns dense content into social posts, video scripts and newsletters, faithful to the source. |
| [**carrossel-viral-de-nicho**](plugins/carrossel-viral-de-nicho) | Produces complete carousels, from script to artwork. |

### AI automation

| Skill | What it does |
|---|---|
| [**golem**](plugins/golem) | Creates, tests and repairs prompts, skills and agent teams. |
| [**modo-orquestrador**](plugins/modo-orquestrador) | A strong model plans while cheaper ones execute in parallel. |

## How quality is checked

- Automatic validation of skills, manifests and catalogue on every push.
- Python tests for the helper scripts, run on GitHub Actions.
- Evaluation cases for ten of the twelve skills, with written criteria. No results published yet.

## Author and licence

Created by [Fábio Ferreira Filho](https://github.com/fabinthekid-coder). Skills with a `LICENSE` file in their folder are MIT licensed. `carrossel-viral-de-nicho` and `modo-orquestrador` have no open licence yet.
