# Skills em português para o Claude

| Skill | O que faz |
|---|---|
| [`carrossel-viral-de-nicho`](plugins/carrossel-viral-de-nicho/skills/carrossel-viral-de-nicho/SKILL.md) | Transforma artigo acadêmico, livro, documento ou post em carrossel em português para Instagram, TikTok e LinkedIn, com roteiro encadeado, arte clássica em domínio público e estética de filme analógico. |
| [`modo-orquestrador`](plugins/modo-orquestrador/skills/modo-orquestrador/SKILL.md) | Configura e roda o "Modo Deus" do Claude Code: um modelo forte planeja e vários executores baratos trabalham em paralelo, cada um no ciclo executa → verifica → corrige. |

## Instalação no Claude Code

Adicione este repositório:

```
/plugin marketplace add fabinthekid-coder/claude-skills
```

Depois instale a skill que quiser:

```
/plugin install carrossel-viral-de-nicho@skills-em-portugues
```

```
/plugin install modo-orquestrador@skills-em-portugues
```

## Como usar

Peça normalmente, por exemplo:

- "Transforme este artigo em um carrossel para o Instagram."
- "Ative o modo orquestrador neste projeto."
- "Use o modo orquestrador para criar testes para os 6 serviços em `src/services/`."

O carrossel usa Python e Playwright para tratar imagens e exportar os slides. O instalador do modo orquestrador precisa de Python 3.10 ou mais recente.
