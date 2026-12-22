# pedra-de-roseta

Traduz ou deixa mais claro um documento inteiro, com fidelidade integral.

## Que problema resolve

Tradução longa vai encurtando, e simplificação vira resumo. Aqui a perda de conteúdo é tratada como erro.

## Peça assim

- "Traduz esse artigo para o português"
- "Deixa mais claro, não mais resumido"

## O que você recebe

Documento completo, glossário e notas sobre ambiguidades e escolhas.

## Scripts

- [`conferir_fidelidade.py`](skills/pedra-de-roseta/scripts/conferir_fidelidade.py): compara estrutura, números, links e tamanho das duas versões

## Instalação

```
/plugin marketplace add fabinthekid-coder/claude-skills
```

```
/plugin install pedra-de-roseta@skills-em-portugues
```

Para chamar direto: `/pedra-de-roseta:pedra-de-roseta`

Instruções completas em [SKILL.md](skills/pedra-de-roseta/SKILL.md). Licença [MIT](LICENSE).
