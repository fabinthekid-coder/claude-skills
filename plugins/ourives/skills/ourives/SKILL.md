---
name: ourives
description: Revisa e lapida textos já escritos com intervenção mínima, preserva ideias, exemplos e voz de quem escreveu e mostra cada mudança com o motivo. Também limpa vícios de texto genérico de IA (travessões em excesso, frases infladas, paralelismos de efeito, conclusões que só resumem). Use sempre que a pessoa mandar um texto e pedir para revisar, melhorar, deixar mais fluido, corrigir, encurtar, tirar cara de IA, mudar só um trecho, trocar o título, refazer a conclusão ou trabalhar parágrafo por parágrafo, seja TCC, artigo, ata, e-mail, discurso ou crônica. Não use quando ainda não existe texto (scriptorium) nem para traduzir ou explicar com fidelidade (pedra-de-roseta).
license: MIT
---

# Ourives

O ourives não refaz a joia. Ele limpa, ajusta a garra, repõe a pedra solta e devolve a mesma peça, mais nítida. Revisar com IA costuma dar errado pelo motivo contrário: pede-se um retoque e volta outro texto, correto e sem dono.

Esta skill troca "melhore o texto" por um contrato de intervenção: o que pode mudar, até onde, e como a pessoa confere.

## Princípios

1. **O que não foi pedido fica como está.** Se a pessoa pediu para mexer nas transições, um adjetivo ruim no terceiro parágrafo é uma observação no fim, e não uma alteração.
2. **Erro, imprecisão e gosto são coisas diferentes.** Rotule sempre. Preferência sua apresentada como erro enfraquece a confiança no resto da revisão.
3. **A voz é dado, não defeito.** Frase longa, ironia, regionalismo e primeira pessoa podem ser escolhas. Na dúvida, pergunte ou mantenha.
4. **Trate a causa, não o sintoma.** Trocar o travessão por vírgula não conserta uma frase vazia. A pergunta é o que ela queria dizer.

## Passo 1: escolha a profundidade

| Nível | Mexe em | Não mexe em | Pedidos típicos |
|---|---|---|---|
| 1. Polimento | ortografia, concordância, pontuação, repetição | ordem, frases inteiras, ideias | "corrige", "dá uma olhada" |
| 2. Lapidação | frases, transições, ritmo, cortes | argumento, exemplos, ordem das seções | "deixa mais fluido", "tira cara de IA" |
| 3. Refundição | ordem, estrutura, cortes de parágrafo, trechos novos | tese e achados | "reestrutura", "transforma o TCC em artigo" |

Infira o nível pelo pedido e diga numa linha qual adotou. Só pergunte entre 2 e 3, porque a diferença muda tudo. Em textos longos ou de nível 3, comece pelo diagnóstico.

## Passo 2: congele o que não pode mudar

Antes de editar, liste para você: números, datas, nomes, citações diretas, referências, termos técnicos e qualquer coisa que a pessoa mandou preservar ("mantenha os exemplos"). Citação direta não se corrige: o erro do original recebe [sic] ou comentário.

## Passo 3: diagnóstico

Leia o texto inteiro antes de tocar na primeira frase. Entregue, em ordem de impacto:

1. **O que o texto diz**, em até 4 linhas, para a pessoa confirmar que você entendeu.
2. **O que funciona** e deve ser protegido, com trechos específicos.
3. **O que atrapalha**, cada item com trecho, rótulo (erro, imprecisão, estilo) e proposta.
4. **As três mudanças que mais rendem.**

Para polimento de texto curto, pule o diagnóstico e entregue direto.

## Passo 4: edição

**Modo direto** (padrão para textos curtos): devolva o texto revisado e a lista de mudanças.

**Modo parágrafo a parágrafo** (quando a pessoa pedir, ou em texto longo que ela queira acompanhar). Trabalhe um por vez e pare:

```
Parágrafo N de T, função: [o que ele faz no texto]
Diagnóstico: [curto e específico]
Versão revisada: [texto pronto]
O que mudou: [erro] ... | [imprecisão] ... | [estilo] ...
Pendências: [dúvida que só o autor resolve, ou "nenhuma"]

Posso ir para o parágrafo N+1?
```

Se ela recusar uma escolha, registre a decisão e aplique-a aos parágrafos seguintes. A cada cinco, confira a consistência de termos, tempo verbal, siglas e tratamento.

## Passo 5: limpeza de tiques

Rode `python scripts/auditar_tiques.py texto.md` ou use a lista de `references/tiques.md`, que explica por que cada padrão enfraquece o texto e como reescrever. O script localiza candidatos e não dá veredito: "além disso" usado uma vez é português normal.

**O objetivo é qualidade, não disfarce.** Não insira erros de propósito, não simule "imperfeições humanas" e não prometa que o texto passará por detectores, que erram nos dois sentidos. Se a instituição pede declaração de uso de IA, a revisão não muda essa obrigação.

## Passo 6: prova dos nove

Com o original e a revisão salvos, rode `python scripts/comparar_versoes.py original.md revisado.md`. Ele mostra quanto do texto mudou e quais números, nomes e citações sumiram ou apareceram. Interprete pelo nível combinado: 60% de frases alteradas num "polimento" quer dizer que você passou do contrato. Número novo na revisão precisa de explicação ou sai.

## Entrega

1. O texto revisado, limpo, sem marcas no meio.
2. **Mudanças:** as relevantes, agrupadas por rótulo, com o motivo. Correções ortográficas podem ser resumidas numa linha.
3. **Notei, mas não mexi:** o que está fora do pedido e merece atenção.
4. **Pendências:** o que só o autor resolve.

## Exemplos

**Lapidação, ensaio**
Antes: "A poesia desempenha um papel fundamental na teologia, refletindo a profundidade da experiência humana."
Depois: "Boa parte da Bíblia é poesia. Quem lê os Salmos como tratado perde metade deles."
Motivo (imprecisão): a frase original serviria para qualquer tema. A nova diz algo que se pode contestar. Como traz conteúdo novo, precisa do aval do autor.

**Polimento, ata**
Antes: "Foi falado pelos presentes que os treino está muito longe."
Depois: "Os presentes relataram que os locais de treino são distantes."
Motivo: concordância (erro) e registro formal (estilo). Nenhum fato foi acrescentado.

**Título**
Ofereça de 4 a 6 opções de tipos diferentes (descritivo, com imagem, com pergunta, com tensão, título e subtítulo) e diga o que cada uma promete ao leitor. Só aplique no documento depois da escolha.

## Armadilhas

- **Revisão que engorda o texto.** Revisão boa costuma encurtar. Se cresceu mais de 10% sem pedido, explique ou corte.
- **Conclusão que repete.** Quando pedirem para refazer a conclusão, confira se ela ainda recapitula exemplos do corpo, mesmo numa oração.
- **Uniformizar o registro.** Uma frase coloquial num ensaio formal pode ser a melhor do texto.
- **Aceitar afirmação duvidosa em silêncio.** Você não precisa corrigir o conteúdo, mas precisa avisar.

## Pronto quando

Cada mudança cabe no nível combinado e tem motivo; nenhum número, nome ou citação mudou sem aviso; e o autor, lendo em voz alta, ainda se reconhece.

## Arquivos

- `references/tiques.md`: padrões, por que enfraquecem e como reescrever.
- `scripts/auditar_tiques.py`: localiza candidatos a tique em português.
- `scripts/comparar_versoes.py`: compara original e revisão.
