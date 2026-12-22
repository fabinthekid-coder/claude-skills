# Como contribuir

## Criar uma skill

1. Copie `modelo/` para `skills/nome-da-skill/` e renomeie `SKILL.modelo.md` para `SKILL.md`.
2. Escolha um nome que seja uma imagem do método, com letras minúsculas, sem acento e com hífens.
3. Escreva a descrição com: o que produz, quando usar (com palavras reais) e quando não usar.
4. Preencha o corpo. Cada regra vem com o motivo.
5. Acrescente pelo menos dois casos em `evals/`: um típico e um difícil.
6. Inclua a skill na tabela do `README.md`.

## Antes de enviar

Na pasta `plugins/gabinete`:

```bash
pip install pyyaml
python ferramentas/validar.py
python -m unittest discover testes
```

A mesma verificação roda no GitHub a cada envio.

## Critérios

- **Geral:** exemplos em pelo menos três áreas diferentes.
- **Necessária:** não repete skill existente. Se for próxima, diga na descrição o que as separa.
- **Verificável:** tem uma seção "Pronto quando".
- **Enxuta:** `SKILL.md` com menos de 500 linhas. O resto vai para `references/`.
- **Limpa:** nenhum dado pessoal, nome de cliente, documento privado, senha ou chave.

## Relatar um problema

Diga qual skill, o pedido que você fez, o que veio e o que esperava. Remova dados pessoais antes de colar.
