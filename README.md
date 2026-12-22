# Skills em português para o Claude

| Skill | O que faz |
|---|---|
| [`carrossel-viral-de-nicho`](plugins/carrossel-viral-de-nicho/skills/carrossel-viral-de-nicho/SKILL.md) | Transforma artigo acadêmico, livro, documento ou post em carrossel em português para Instagram, TikTok e LinkedIn, com roteiro encadeado, arte clássica em domínio público e estética de filme analógico. |
| [`modo-orquestrador`](plugins/modo-orquestrador/skills/modo-orquestrador/SKILL.md) | Configura e roda o "Modo Deus" do Claude Code: um modelo forte planeja e vários executores baratos trabalham em paralelo, cada um no ciclo executa → verifica → corrige. |

## Gabinete de Curiosidades

Dez skills para escrever, pesquisar, estudar e divulgar, instaladas de uma vez no plugin `gabinete`. Veja o [guia completo](plugins/gabinete/README.md).

| Skill | O que faz |
|---|---|
| [`scriptorium`](plugins/gabinete/skills/scriptorium/SKILL.md) | Escreve textos longos com tese, plano e fontes verificadas. |
| [`ourives`](plugins/gabinete/skills/ourives/SKILL.md) | Revisa com intervenção mínima e preserva a voz do autor. |
| [`palimpsesto`](plugins/gabinete/skills/palimpsesto/SKILL.md) | Funde vários documentos em um sem perder conteúdo. |
| [`pedra-de-roseta`](plugins/gabinete/skills/pedra-de-roseta/SKILL.md) | Traduz ou clarifica com fidelidade integral. |
| [`advocatus-diaboli`](plugins/gabinete/skills/advocatus-diaboli/SKILL.md) | Encontra pontos cegos e faz perguntas difíceis. |
| [`astrolabio`](plugins/gabinete/skills/astrolabio/SKILL.md) | Faz busca sistemática, com protocolo e registro. |
| [`lupa-e-lampiao`](plugins/gabinete/skills/lupa-e-lampiao/SKILL.md) | Lê um texto de perto, unidade por unidade. |
| [`sabatina`](plugins/gabinete/skills/sabatina/SKILL.md) | Treina para prova, banca e entrevista. |
| [`vitral`](plugins/gabinete/skills/vitral/SKILL.md) | Transforma conteúdo denso em divulgação honesta. |
| [`golem`](plugins/gabinete/skills/golem/SKILL.md) | Cria, testa e conserta prompts, skills e agentes. |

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

```
/plugin install gabinete@skills-em-portugues
```

## Como usar

Peça normalmente, por exemplo:

- "Transforme este artigo em um carrossel para o Instagram."
- "Ative o modo orquestrador neste projeto."
- "Use o modo orquestrador para criar testes para os 6 serviços em `src/services/`."

O carrossel usa Python e Playwright para tratar imagens e exportar os slides. O instalador do modo orquestrador precisa de Python 3.10 ou mais recente.

## Licença

O plugin `gabinete` usa a licença [MIT](plugins/gabinete/LICENSE), que vale só para ele.
