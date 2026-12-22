# modo-orquestrador

Um modelo forte planeja e vários executores mais baratos trabalham em paralelo.

## Que problema resolve

Em tarefas grandes, o modelo caro gasta tokens com trabalho braçal. Aqui ele planeja e confere, e os executores fazem o resto até bater um critério verificável.

## Peça assim

- "Ative o modo orquestrador neste projeto"
- "Use o modo orquestrador para testar os 6 serviços"

## O que você recebe

Projeto configurado ou tarefa concluída, com relato do que foi verificado.

## Scripts

- [`instalar.py`](skills/modo-orquestrador/scripts/instalar.py): configura um projeto do Claude Code sem sobrescrever o que já existe

## Instalação

```
/plugin marketplace add fabinthekid-coder/claude-skills
```

```
/plugin install modo-orquestrador@skills-em-portugues
```

Para chamar direto: `/modo-orquestrador:modo-orquestrador`

Instruções completas em [SKILL.md](skills/modo-orquestrador/SKILL.md). Parte da coleção [claude-skills](https://github.com/fabinthekid-coder/claude-skills).
