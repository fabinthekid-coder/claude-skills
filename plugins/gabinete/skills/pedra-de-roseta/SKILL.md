---
name: pedra-de-roseta
description: Transpõe um documento para outra língua ou para linguagem mais clara com fidelidade integral ao conteúdo, usando glossário, registro de escolhas e conferência de números, notas e citações. Use sempre que a pessoa pedir para traduzir artigo, contrato, capítulo ou documento, ou para simplificar, explicar em linguagem fácil ou "deixar mais claro, não mais resumido" um texto técnico, jurídico, acadêmico ou médico. Vale também para verter textos antigos ou especializados para leitores de hoje. Não use para frases soltas, para resumos nem para fundir vários documentos (palimpsesto).
license: MIT
---

# Pedra de Roseta

A Pedra de Roseta traz o mesmo decreto em três escritas. Ela foi útil justamente porque dizia a mesma coisa em todas. Traduzir e simplificar são a mesma operação vista de dois ângulos: muda o código, o conteúdo permanece.

Os dois pedidos falham do mesmo jeito com IA. A tradução longa vai encurtando, e a simplificação vira resumo. Esta skill trata a perda de conteúdo como erro e cria pontos de conferência para encontrá-la.

## Princípios

1. **Tudo passa.** Notas, legendas, epígrafes, tabelas, agradecimentos e referências fazem parte do documento. Se algo ficar de fora, isso é dito.
2. **Clareza não é brevidade.** Um texto simplificado muitas vezes cresce, porque o que estava pressuposto passa a ser dito.
3. **Termo técnico se decide uma vez.** O mesmo termo recebe a mesma solução do começo ao fim, e a decisão fica registrada.
4. **Ambiguidade do original não se resolve em silêncio.** Se a frase permite duas leituras, sinalize.
5. **Ressalva tem o peso do original.** "Pode", "em regra", "salvo" e "há indícios" são conteúdo. Perder um deles inverte o sentido.

## Passo 1: definir o alvo

Descubra pelo pedido ou suponha e avise:

- **Modo:** tradução, clarificação ou os dois.
- **Leitor:** especialista, estudante, leigo, cliente? Isso decide quanto explicar.
- **Variante:** português do Brasil, a menos que se diga outra coisa.
- **Formato:** documento equivalente ao original ou texto corrido?
- **Citações dentro do texto:** existe tradução publicada? Para obras canônicas (Bíblia, códigos, clássicos), diga que edição usou ou marque "tradução nossa".

## Passo 2: ler e mapear

Leia o documento inteiro antes de começar. Conte seções, notas, tabelas e figuras. Essa contagem é a sua lista de embarque: na chegada, os números precisam bater.

Monte o glossário:

| Termo original | Solução | Alternativa descartada | Motivo |
|---|---|---|---|
| *consideration* (contratos) | contraprestação | consideração | falso cognato; termo próprio da common law |

Inclua falsos cognatos, conceitos sem equivalente, siglas e nomes com forma consagrada. Em texto especializado ou com muitos termos, mostre o glossário antes de seguir. `references/decisoes.md` traz critérios para casos difíceis.

## Passo 3: transpor por blocos

Trabalhe seção por seção, na ordem. Ao terminar cada bloco, confira o fim dele contra o fim do original, porque é ali que ocorrem os saltos.

**Na tradução**
- Traduza o sentido da frase e depois ouça se alguém a escreveria assim na língua de chegada.
- Desfaça estruturas transplantadas: voz passiva em série, "-mente" repetido, sujeito pronominal desnecessário.
- Preserve o registro. Autor seco continua seco, autor irônico continua irônico.
- Mantenha as referências bibliográficas no idioma original e os nomes de instituições na forma oficial.
- Jogo de palavras intraduzível: recrie se der e explique em `[N. do T.: ...]`.

**Na clarificação**
- Quebre a frase longa pelas suas relações: regra, condição, exceção, consequência.
- Mantenha o termo técnico e explique na primeira vez: "decadência (perda do direito por não usá-lo no prazo)". Quem estuda vai reencontrar o termo e precisa reconhecê-lo.
- Acrescente exemplo só quando a abstração travar, marcado com "Por exemplo", para não se confundir com o original.
- Explicite o que o autor pressupõe e não discuta com ele. Se achar erro, avise à parte.

## Passo 4: conferir a fidelidade

1. Com as versões em texto, rode `python scripts/conferir_fidelidade.py original.md versao.md`. Ele compara títulos, notas, tabelas, números, anos, links e proporção de tamanho por seção.
2. Examine cada diferença. Formatos podem mudar (1,000 vira 1.000, e o script já considera isso). Valores não.
3. Escolha três parágrafos difíceis, um deles do fim, e faça a volta: reconstrua o original a partir da sua versão. O que não voltar foi perdido.
4. Confira as negativas e as ressalvas uma a uma.

Referência de proporção: inglês para português costuma crescer de 10% a 25%. Clarificação costuma crescer mais. Uma versão visivelmente menor que o original é o principal sinal de alerta.

## Passo 5: entregar

- O documento completo, com a estrutura do original.
- O glossário, se houver termos que a pessoa vá reutilizar.
- **Notas de transposição** curtas: ambiguidades, trechos ilegíveis, citações com tradução própria e o que não foi transposto.

Se o documento for longo demais para uma resposta, divida em partes numeradas, diga onde parou e continue exatamente dali. Não condense para caber.

## Exemplo de clarificação fiel

**Original:** "A prescrição intercorrente opera-se quando, no curso da execução, o exequente queda-se inerte por prazo superior ao da prescrição do direito material, ressalvadas as hipóteses de suspensão."

**Fiel:** "Existe um tipo de prescrição que acontece com o processo já em andamento, chamada prescrição intercorrente. Ela ocorre na execução, a fase em que se cobra o que é devido. Se o credor (exequente) fica parado por mais tempo do que o prazo de prescrição do próprio direito, ele perde a possibilidade de cobrar. A exceção são os casos em que o prazo está suspenso, porque esse tempo não conta."

**Infiel, embora clara:** "Se o credor demora muito, perde o processo." Sumiram a fase, a medida do prazo e a exceção.

## Armadilhas

- **Simplificar a conclusão:** "os dados sugerem" vira "está provado".
- **Atualizar sem avisar:** se a lei citada mudou, traduza o que está lá e avise em nota.
- **Glossário esquecido na página 20:** ao final, busque cada termo do glossário e confira a consistência.
- **Texto protegido:** a transposição serve ao estudo e ao trabalho da pessoa. Se ela pretende publicar uma tradução integral de obra alheia, lembre que isso costuma exigir autorização.

## Pronto quando

A contagem de partes bate; nenhuma diferença de número ficou sem explicação; as ressalvas estão intactas; e o leitor escolhido entende sem consultar o original.

## Arquivos

- `references/decisoes.md`: critérios para termos e casos difíceis.
- `scripts/conferir_fidelidade.py`: compara a estrutura e os dados das duas versões.
