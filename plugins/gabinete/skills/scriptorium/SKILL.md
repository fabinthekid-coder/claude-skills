---
name: scriptorium
description: Conduz a escrita de textos longos que dependem de fontes, do recorte do tema à versão final, com tese explícita, plano por parágrafo e um nível de verificação para cada fonte. Use sempre que a pessoa pedir para escrever, estruturar ou continuar um artigo acadêmico, ensaio, capítulo, TCC, dissertação, relatório de pesquisa, parecer, e-book ou reportagem de fundo, em qualquer área (direito, teologia, história, saúde, administração, engenharia), mesmo que só diga "me ajuda com esse trabalho" ou "continue esse texto". Também quando houver um tema sem recorte ou um conjunto de fontes sem tese. Não use para polir um texto já pronto (ourives) nem para posts e carrosséis (vitral).
license: MIT
---

# Scriptorium

No scriptorium medieval, o copista não trabalhava sozinho: um escolhia a obra, outro preparava o pergaminho, outro copiava, outro conferia. A qualidade vinha da separação das tarefas. Esta skill aplica a mesma ideia à escrita com IA, porque o erro mais comum é pedir "escreva um artigo sobre X" e receber, de uma vez só, tema, tese, fontes e prosa misturados e sem conferência.

O resultado é um texto em que cada parágrafo tem uma função, cada afirmação factual tem uma fonte com nível de verificação conhecido, e a tese é da pessoa, não do modelo.

## Princípios

1. **Fonte antes de frase.** Modelos de linguagem escrevem com a mesma fluência sobre o que leram e sobre o que não leram. Por isso, decida o que a fonte sustenta antes de redigir. Use os níveis V0 a V3 de `references/niveis-de-fonte.md`.
2. **Tese antes de tópicos.** Uma lista de tópicos produz um texto que descreve. Uma tese produz um texto que argumenta. Se não dá para discordar da frase, ela ainda não é tese.
3. **A pessoa decide, você propõe.** Tema, tese, postura e método são decisões autorais. Ofereça opções com consequências e registre a escolha.
4. **Lacuna visível é melhor que lacuna disfarçada.** Quando faltar fonte, escreva `[FONTE PENDENTE: o que procurar]`. Nunca complete autor, página, DOI, lei, julgado ou data de memória.

## Antes de começar: a ficha

Leia tudo o que a pessoa enviou e preencha `assets/ficha-do-projeto.md`. O que já estiver no material não vira pergunta. Pergunte, numa única mensagem, só o que muda o trabalho, sempre com uma resposta padrão sugerida:

- **Destino:** disciplina, periódico, banca, publicação própria? Há edital ou norma?
- **Extensão e norma:** páginas ou palavras; ABNT, APA, Chicago, Vancouver?
- **Obrigações:** livro-texto, autores, eixos ou perguntas que precisam aparecer?
- **Posição da pessoa:** o que ela já pensa sobre o tema? Mesmo uma frase solta vale mais que qualquer tese que você inventaria.

Se ela não responder ou pedir autonomia, siga com os padrões e liste as suposições no topo da entrega.

**Regras de quem vai receber o texto.** Se a pessoa disser que a disciplina, o periódico ou o edital proíbe o uso de IA na redação, não redija por ela. Ofereça o que costuma ser aceito: discutir a tese, apontar lacunas, montar perguntas, comentar um rascunho dela. Se o uso é permitido com declaração, inclua o registro de uso da etapa 6.

## Fluxo

### 1. Recorte
Parta do tema largo e afunile por quatro cortes: **objeto** (o quê), **tempo e lugar** (quando, onde), **ângulo** (por qual lente) e **tensão** (o que nele é disputado, mal explicado ou contraditório). A tensão é o corte que mais importa, porque sem ela o texto vira verbete.

Quando o tema estiver aberto, apresente de 2 a 4 recortes nesta tabela:

| Recorte | Pergunta que responde | Por que interessa | Fontes necessárias | Risco |
|---|---|---|---|---|

### 2. Tese provisória
Escreva em uma frase: **"Defendo que [afirmação], porque [razão], embora [objeção mais forte]."** O "embora" obriga a considerar o outro lado desde o início.

Teste a tese: alguém informado poderia discordar? Existe evidência que a derrubaria? Cabe na extensão pedida? Se alguma resposta for não, ajuste agora, e não depois de redigir.

### 3. Fontes e fichas
Comece pelo material da pessoa, depois busque fora, com as ferramentas disponíveis. Priorize fontes primárias, revisões recentes e pelo menos uma voz contrária à tese. Para cada fonte usada, faça uma ficha curta:

```
[ID] Autor, título, ano, onde foi acessada | nível: V0 a V3
Afirma: (com suas palavras, com página)
Citação útil: "..." (p. N), só se o trecho foi lido
Serve para: (parágrafo ou argumento)
Limite: (o que a fonte NÃO sustenta)
```

O campo "Limite" evita o erro mais frequente em trabalhos com IA: atribuir à fonte uma conclusão que é do redator.

### 4. Plano por parágrafo
Antes de escrever, monte a tabela e mostre à pessoa. Mudar uma linha aqui custa segundos, e mudar um capítulo pronto custa uma tarde.

| § | Função | Afirmação central | Fonte (nível) | Liga ao próximo por |
|---|---|---|---|---|

Funções possíveis: situar, definir, afirmar, provar, exemplificar, objetar, responder, ampliar, concluir. Confira:
- todo parágrafo serve à tese, e o que não serve sai;
- existe ao menos uma objeção séria, na versão mais forte dela, com resposta;
- as proporções batem com a extensão (referência: introdução 10%, desenvolvimento 80%, conclusão 10%);
- nenhum parágrafo factual depende de fonte abaixo de V2.

O arquivo `references/generos.md` traz a arquitetura típica de cada gênero. Leia só a seção do gênero em questão.

### 5. Redação
Redija por seção, seguindo o plano. Se houver textos anteriores da pessoa, observe neles o tamanho das frases, o uso de "eu", "nós" ou impessoal, o vocabulário e o grau de ironia, e escreva nessa voz.

- Comece o parágrafo pela ideia dele, e não por conectivo.
- Varie o tamanho das frases conforme o raciocínio pede.
- Prefira o verbo concreto ("a lei proibiu") à nominalização ("houve a proibição").
- Diga quem afirma: "Silva (2019) sustenta", e não "muitos autores apontam".
- Escreva a introdução por último, porque só então se sabe o que o texto introduz.
- Na conclusão, não recapitule. Diga o que muda se a tese estiver certa.

### 6. Conferência e fechamento
1. Rode `python scripts/conferir_citacoes.py texto.md`. O script cruza as citações autor-data com a lista de referências e aponta citação sem referência, referência sem citação, citação direta sem página e marcações pendentes. Sem terminal, faça a mesma conferência à mão.
2. Para cada citação, volte à ficha e pergunte: a fonte sustenta **esta** frase?
3. Releia só a primeira frase de cada parágrafo, em sequência. Se elas não contam o argumento, a estrutura ainda falha.
4. Escreva título (3 opções: uma descritiva, uma com imagem, uma mista), resumo e palavras-chave se o gênero pedir.

## Entrega

- O texto completo com as referências.
- Uma nota de até 15 linhas com: suposições feitas, pendências abertas, fontes que não puderam ser lidas na íntegra e **registro de uso de IA** (em que etapas ela atuou), que a pessoa pode aproveitar se precisar declarar.

## Exemplo de tema bruto virando tese

| Área | Pedido | Tese possível |
|---|---|---|
| Direito | "algo sobre fundos de investimento" | A responsabilidade limitada do cotista transfere risco ao credor sem que a norma preveja a publicidade equivalente, embora o mercado argumente que o preço já o absorve. |
| História da religião | "Reforma e pobreza" | A crítica à esmola como mérito não eliminou o cuidado com o pobre, mas trocou o critério da gratuidade pelo da necessidade comprovada, embora haja exceções locais relevantes. |
| Engenharia | "brita mista no concreto" | Em obras de médio porte, a variabilidade do fornecimento pesa mais na resistência final que a escolha entre brita mista e brita 1, embora ensaios de laboratório isolem melhor o segundo fator. |

São hipóteses a investigar, e não conclusões. As etapas 3 e 4 podem derrubá-las, e isso é sinal de que o método funciona.

## Armadilhas

- **Fonte decorativa:** citar para parecer embasado. Se o parágrafo sobrevive igual sem a citação, uma das duas coisas está sobrando.
- **Falso equilíbrio:** dar o mesmo espaço a posições com evidência muito desigual. Diga qual é majoritária.
- **Citação de segunda mão escondida:** se você leu A citando B, a referência é "B apud A".
- **Texto de tópicos ligados por "além disso":** sintoma de plano sem argumento. Volte à etapa 4.

## Pronto quando

A tese aparece com clareza na introdução e é a mesma na conclusão; nenhuma fonte V0 ou V1 sustenta afirmação; o script não aponta citação órfã; as pendências estão declaradas; e a pessoa conseguiria defender cada parágrafo sem consultar a IA.

## Arquivos

- `assets/ficha-do-projeto.md`: modelo a preencher no início.
- `references/niveis-de-fonte.md`: escala V0 a V3 e como subir de nível.
- `references/generos.md`: arquitetura por gênero.
- `scripts/conferir_citacoes.py`: cruza citações e referências (Python puro).
