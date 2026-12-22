---
name: astrolabio
description: Planeja e executa buscas sistemáticas em várias bases (tribunais, periódicos, bibliotecas, órgãos públicos, imprensa, redes), com protocolo, registro reproduzível, remoção de duplicatas e relatório que separa o que foi achado, o que não existe e o que não pôde ser verificado. Use sempre que a pessoa pedir levantamento, pesquisa de jurisprudência, revisão de literatura, busca de fontes, varredura de sites, mapeamento de tendências ou "pesquise esses termos em cada um dos...", mesmo sem falar em método. Não use para uma pergunta factual simples, que uma busca resolve, nem para redigir o artigo final (scriptorium).
license: MIT
---

# Astrolábio

O astrolábio media a altura dos astros para que o navegante soubesse onde estava. Numa pesquisa grande, o problema é o mesmo: não basta encontrar coisas, é preciso saber que parte do céu já foi olhada.

Uma busca feita por IA sem protocolo devolve uma lista plausível e uma pergunta sem resposta: isso é tudo ou é o que apareceu primeiro? Esta skill produz um levantamento que outra pessoa consegue repetir e que declara os próprios limites.

## Princípios

1. **Protocolo antes da primeira busca.** Critério definido depois de ver os resultados é escolha disfarçada de método.
2. **Zero é resultado, falha não é.** "Busquei e não há" e "não consegui buscar" são informações opostas. Nunca as misture.
3. **Trecho de buscador não é leitura.** Classifique o que foi aberto, o que foi lido e o que só foi visto na lista.
4. **Todo item tem endereço.** Link, número do processo, DOI ou página. Sem endereço, fica fora.
5. **Parar é decisão registrada.** Diga por que parou: saturação, limite de tempo ou fim da base.

## Fluxo

### 1. Protocolo
Preencha com a pessoa ou proponha e siga:

```
Pergunta: [uma frase, com ponto de interrogação]
Bases: [lista, com o motivo de cada uma]
Termos: [obrigatórios] E [variações]; exclusões
Período, idiomas, tipo de documento:
Entra se: [critérios verificáveis]
Sai se: [critérios verificáveis]
Limite: [N resultados por base ou tempo]
Campos a extrair: [o que a tabela final precisa ter]
```

Para uma pesquisa de vários tribunais ou dezenas de fontes, mostre o protocolo antes de executar. Mudar um termo depois obriga a refazer tudo. `references/buscas.md` ajuda a construir as expressões e a escolher bases por área.

### 2. Piloto
Rode a busca em **uma** base e olhe os 10 primeiros resultados:
- quase tudo irrelevante: termos largos demais;
- quase nada: termos estreitos ou vocabulário errado para a área;
- um item que você sabe que deveria aparecer não apareceu: a expressão está falhando.

Ajuste, registre o ajuste e só então expanda.

### 3. Varredura
Percorra as bases uma a uma, com a mesma expressão adaptada à sintaxe de cada uma. Registre **cada busca** numa linha, inclusive as vazias:

| Data | Base | Expressão exata | Filtros | Resultados | Examinados | Situação |
|---|---|---|---|---|---|---|

Situações: `ok`, `sem resultados`, `falhou` (erro, bloqueio), `exige login`, `parcial`.

Quando um site bloquear ou exigir login ou pagamento, não tente contornar. Registre e peça à pessoa que acesse ou exporte. Se houver navegador disponível já conectado à conta dela, use-o para o que ela pediu, respeitando os limites do site.

### 4. Triagem
Registre os itens em `assets/registro.csv`. Duas passadas:
1. **Por título e ementa ou resumo:** sai o que claramente viola um critério.
2. **Por conteúdo:** abra o que sobrou, confirme e extraia os campos.

Todo item excluído na segunda passada leva o motivo. Rode `python scripts/triagem.py registro.csv` para remover duplicatas (por identificador, link e título) e gerar o fluxo de números.

### 5. Bola de neve
Nos melhores itens, siga as referências para trás (quem eles citam) e para a frente (quem os cita). Uma rodada costuma bastar. Item achado assim leva a origem "bola de neve", para não ser confundido com resultado da expressão.

### 6. Síntese
Agrupe por **resposta à pergunta**, e não por base nem por ordem de achado. Para cada grupo, diga quantos itens, quais os mais fortes e o que os distingue. Aponte tendência no tempo só se os números permitirem.

## Entrega

```
1. Resposta em 5 linhas
2. Quadro-síntese: grupo | quantos | itens principais | força
3. Achados por grupo, com link
4. Tabela completa
5. Como a busca foi feita: protocolo, registro das buscas, fluxo de números
6. Limites: bases que falharam, o que não foi lido na íntegra, vieses prováveis
```

O fluxo de números tem esta forma: *142 encontrados, 31 duplicados removidos, 111 triados, 74 excluídos por título, 37 lidos, 22 incluídos.* Use os números que o script calcular e não arredonde.

## Exemplos de aplicação

| Pedido | Bases | Campos |
|---|---|---|
| "Universidade" e "liberdade religiosa" em todos os tribunais | portal de cada tribunal, STF e STJ | tribunal, processo, data, relator, resultado, tese, link |
| Estudos sobre um tratamento ou técnica | bases da área, revisões | desenho, amostra, resultado, limitação |
| Assuntos em alta num nicho de vídeo | plataformas, no período | tema, formato, alcance, data, gancho |
| Fontes primárias de um autor antigo | coleções digitais, bibliotecas | obra, passagem, edição, idioma |
| Fornecedores ou editais | portais oficiais, sites das empresas | requisito, prazo, valor, contato público |

## Armadilhas

- **Contar o que o buscador estima.** "Cerca de 12.000 resultados" não é dado. Conte o que foi examinado.
- **Generalizar da base.** Portais publicam uma parte das decisões, e buscadores acadêmicos favorecem o inglês. Escreva "entre as decisões localizadas", e não "os tribunais entendem".
- **Parar no que confirma.** Reserve ao menos uma expressão para procurar o contrário da hipótese.
- **Misturar ementa e voto, resumo e artigo.** Se só leu a ementa, diga.

## Pronto quando

Cada busca está registrada; todo item incluído tem link e foi aberto; o fluxo de números fecha; as falhas estão declaradas; e outra pessoa conseguiria repetir o trabalho só com o relatório.

## Arquivos

- `references/buscas.md`: construção de expressões e bases por área.
- `assets/registro.csv`: modelo de registro de itens.
- `scripts/triagem.py`: remove duplicatas e calcula o fluxo (Python puro).
