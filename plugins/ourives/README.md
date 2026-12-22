# ourives

Revisa com intervenção mínima e preserva a voz de quem escreveu.

## Que problema resolve

Pede-se um retoque e volta outro texto, correto e sem dono. Aqui se combina antes o que pode mudar, e cada mudança vem com motivo.

## Peça assim

- "Deixa mais fluido, mas não muda as ideias"
- "Vamos revisar parágrafo por parágrafo"

## O que você recebe

Texto revisado, lista de mudanças com motivo e observações sobre o que ficou fora do pedido.

## Scripts

- [`auditar_tiques.py`](skills/ourives/scripts/auditar_tiques.py): localiza frases genéricas ou infladas
- [`comparar_versoes.py`](skills/ourives/scripts/comparar_versoes.py): mostra o que mudou e se algum dado sumiu

## Instalação

```
/plugin marketplace add fabinthekid-coder/claude-skills
```

```
/plugin install ourives@skills-em-portugues
```

Para chamar direto: `/ourives:ourives`

Instruções completas em [SKILL.md](skills/ourives/SKILL.md). Licença [MIT](LICENSE).
