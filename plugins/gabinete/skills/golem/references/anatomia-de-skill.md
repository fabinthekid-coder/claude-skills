# Anatomia de uma skill

```
nome-da-skill/
├── SKILL.md        obrigatório: cabeçalho e instruções
├── references/     textos lidos só quando necessários
├── scripts/        código para o que deve ser exato ou repetido
├── assets/         moldes e arquivos usados na saída
└── evals/          casos de teste
```

## Cabeçalho

```yaml
---
name: nome-em-minusculas-com-hifens
description: O que faz e quando usar.
---
```

O nome usa letras minúsculas, números e hífens, com até 64 caracteres. A descrição tem até 1024 caracteres e não aceita os sinais de menor e maior.

## A descrição decide tudo

O modelo vê só o nome e a descrição para decidir se abre a skill. Inclua:
1. o que ela produz;
2. situações de uso com as palavras que a pessoa usaria de verdade;
3. casos implícitos ("mesmo que só diga...");
4. quando **não** usar, com o nome da alternativa.

Uma descrição tímida faz a skill nunca disparar. Uma ampla demais faz disparar sempre.

## O corpo

- Até cerca de 500 linhas. O excedente vai para `references/`, com indicação de quando ler.
- Imperativo e com motivos.
- Pelo menos um exemplo de entrada e saída.
- Uma seção "Pronto quando", com critérios verificáveis.

## Quando criar um script

Quando a tarefa é contar, comparar, converter ou validar. O modelo erra contagens longas, e o script não. O script deve ter ajuda de uso, mensagem de erro clara e, se possível, nenhuma dependência externa. Diga na skill como agir se não houver terminal.

## Testar

Escreva pedidos como as pessoas escrevem, com pressa e detalhes soltos. Inclua os que **não** deveriam disparar a skill, sobretudo os parecidos.

## Publicar

- Nenhum dado pessoal, nome real de cliente ou trecho de documento privado.
- Licença no repositório.
- README com instalação e um exemplo por skill.
