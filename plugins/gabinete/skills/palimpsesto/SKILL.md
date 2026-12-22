---
name: palimpsesto
description: Funde vários documentos sobre o mesmo assunto (cadernos, anotações, transcrições, atas, relatórios, versões de um texto) em um só, organizado e completo, sem perder nenhum conteúdo, exemplo ou divergência entre as fontes. Use sempre que a pessoa pedir para consolidar, juntar, unificar, mesclar ou organizar materiais, fazer um caderno único, reunir anotações de colegas ou montar uma base a partir de vários arquivos, sobretudo quando disser "sem excluir nada", "todas as informações" ou "completo". Funciona para estudo, trabalho, pesquisa e gestão. Não use para resumir nem para reescrever um único documento (pedra-de-roseta).
license: MIT
---

# Palimpsesto

Palimpsesto é o pergaminho raspado e reescrito em que ainda se lê o texto de baixo. A boa consolidação funciona assim: há um texto novo por cima, limpo e ordenado, e por baixo dele cada fonte continua localizável.

O risco aqui é silencioso. Quando um modelo junta três cadernos, o resultado parece ótimo, e ninguém percebe que um exemplo do segundo sumiu ou que dois professores disseram coisas contrárias e só uma ficou. Esta skill troca "junte tudo" por inventário, fusão e prova de cobertura.

## Princípios

1. **Consolidar não é resumir.** O documento final pode ser longo. Só sai o que é repetição real, e repetição real quer dizer a mesma informação, não o mesmo assunto.
2. **Divergência é conteúdo.** Se as fontes discordam, registre as duas versões com a origem. Não escolha em silêncio.
3. **O detalhe pequeno é o que se perde.** Exemplo, exceção, data, dica de prova, piada do professor que explica o conceito: trate cada um como unidade.
4. **Nada entra sem fonte.** Complemento seu vai marcado como `[Acréscimo]`, e só se a pessoa quiser.

## Fluxo

### 1. Reconhecer as fontes
Abra todos os arquivos por inteiro. Se um for longo, leia em partes até o fim: não trabalhe com a amostra inicial. Dê uma letra a cada um e apresente:

| Fonte | Arquivo | Extensão | Cobre | Estilo | Problemas |
|---|---|---|---|---|---|
| A | caderno_ana.pdf | 40 p. | aulas 1 a 12 | esquemático | p. 7 ilegível |

Diga logo o que não conseguiu ler. Trecho ilegível entra no documento final como `[ilegível: fonte A, p. 7]`.

### 2. Inventariar as unidades
Percorra cada fonte e liste as unidades de conteúdo. Uma unidade é a menor coisa que alguém sentiria falta: definição, regra, exceção, exemplo, caso, número, citação, referência, observação do autor.

```
A-014 | definição | custeio direto e indireto | p. 6
A-015 | exemplo   | contribuição do empregador rural | p. 6
B-009 | exceção   | regra não vale para MEI | p. 3
```

Para material muito longo, inventarie e funda por tema, um de cada vez, e mantenha a lista num arquivo.

### 3. Desenhar a estrutura
Escolha **uma** lógica de organização e diga qual:
- **didática** (do conceito simples ao dependente), para estudo;
- **cronológica**, para atas, processos e projetos;
- **por tema**, para pesquisa;
- **por decisão ou responsável**, para gestão.

Não adote automaticamente a ordem da fonte A: a fonte mais organizada pode ser a menos completa. Mostre o sumário à pessoa quando o trabalho for grande.

### 4. Fundir
Para cada tópico, reúna as unidades de todas as fontes e classifique a relação entre elas:

| Relação | O que fazer |
|---|---|
| Idênticas | Fique com a formulação mais clara |
| Complementares | Una numa redação só, sem perder nenhuma parte |
| Uma mais detalhada | Use a detalhada e confira se a curta traz algo próprio |
| Divergentes | Registre as duas em destaque |
| Exclusiva de uma fonte | Mantenha, mesmo parecendo lateral |

Formato para divergência:

> **Divergência.** A fonte A (p. 12) registra prazo de 5 anos. A fonte B (p. 4) registra 10 anos. Vale conferir na lei ou com o professor.

Quando a divergência puder ser resolvida em fonte oficial e houver busca, confira e informe o resultado **ao lado** das duas versões. Não apague a versão errada: a pessoa precisa saber que o caderno dela está errado.

### 5. Provar a cobertura
1. Marque no inventário em que seção cada unidade foi parar. Unidade sem destino ou volta ao texto ou ganha justificativa.
2. Com as fontes em texto, rode `python scripts/cobertura.py final.md fonte_a.md fonte_b.md`. O script procura, parágrafo a parágrafo, o que não deixou rastro no documento final, com atenção especial a números e nomes.
3. Leia cada apontamento. Muitos serão reescritas legítimas. Os que forem omissão, corrija.

O script compara palavras, então não vê sentido invertido. A leitura humana das divergências continua necessária.

### 6. Entregar
- O documento consolidado, com sumário e, se a pessoa quiser rastreabilidade, a origem entre colchetes: `[A, p. 6; B, p. 3]`.
- **Quadro de divergências** reunido no fim, com o que precisa ser conferido.
- **Nota de cobertura** curta: quantas fontes, o que não pôde ser lido, o que ficou de fora e por quê.

Para PDF ou DOCX, extraia o texto antes de rodar o script (`pdftotext`, `pandoc`) e entregue no formato pedido.

## Adaptações

| Situação | Lógica | Atenção especial |
|---|---|---|
| Cadernos de colegas | didática | exemplos e dicas de prova |
| Atas de várias reuniões | cronológica com índice de decisões | decisão revogada por outra posterior |
| Notas de leitura | por tema | manter autor e página de cada ideia |
| Versões de um mesmo texto | ordem da versão mais recente | trechos cortados que valem recuperar |
| Relatórios de áreas diferentes | por tema | o mesmo indicador com valores diferentes |

## Armadilhas

- **Compressão progressiva:** o começo sai detalhado e o fim, telegráfico. Compare a proporção entre extensão da fonte e extensão da seção no início e no final.
- **Falsa repetição:** dois exemplos do mesmo conceito são dois exemplos.
- **Harmonização:** escrever "em regra, 5 anos" para acomodar 5 e 10. Isso cria uma terceira informação que ninguém registrou.
- **Voz perdida:** se um caderno explica com uma imagem boa, preserve a imagem.

## Pronto quando

Toda unidade tem destino ou justificativa; as divergências estão visíveis; os apontamentos do script foram examinados; e quem escreveu qualquer uma das fontes encontraria nela tudo o que anotou.

## Arquivos

- `scripts/cobertura.py`: mostra trechos das fontes sem rastro no documento final (Python puro).
