![Claude Skills: doze métodos de trabalho em português](assets/banner.png)

# Claude Skills em português

Doze skills que ensinam o Claude a escrever, pesquisar, divulgar e automatizar com método: etapas claras, critério de pronto e conferência no fim.

[![Validação](https://github.com/fabinthekid-coder/claude-skills/actions/workflows/validar.yml/badge.svg)](https://github.com/fabinthekid-coder/claude-skills/actions/workflows/validar.yml)

[Instalar](#instalação) · [Skills](#skills) · [Exemplo](#exemplo) · [Qual usar](#qual-usar) · [Como a qualidade é conferida](#como-a-qualidade-é-conferida) · [English](README.en.md)

Uma *skill* é um conjunto de instruções, textos de apoio e scripts que o Claude carrega quando o pedido combina com ela. Em vez de repetir o mesmo prompt longo, a pessoa pede normalmente e o método vem junto.

## Instalação

No Claude Code, adicione a coleção uma vez:

```
/plugin marketplace add fabinthekid-coder/claude-skills
```

Depois instale só o que for usar, trocando o nome:

```
/plugin install ourives@skills-em-portugues
```

**No aplicativo do Claude:** baixe o arquivo `.plugin` da skill na pasta [downloads](downloads) e envie na área de plugins. A disponibilidade depende do plano.

## Skills

Cada nome leva a uma página com o problema que a skill resolve, exemplos de pedido e o que ela entrega.

### Escrever e revisar

| Skill | O que faz |
|---|---|
| [**scriptorium**](plugins/scriptorium) | Escreve textos longos com tese, plano por parágrafo e fontes com nível de verificação. |
| [**ourives**](plugins/ourives) | Revisa com intervenção mínima e preserva a voz de quem escreveu. |
| [**palimpsesto**](plugins/palimpsesto) | Funde vários documentos em um só, sem perder conteúdo nem esconder divergências. |
| [**pedra-de-roseta**](plugins/pedra-de-roseta) | Traduz ou deixa mais claro um documento inteiro, com fidelidade integral. |

### Pesquisar e estudar

| Skill | O que faz |
|---|---|
| [**astrolabio**](plugins/astrolabio) | Planeja e executa buscas sistemáticas, com protocolo e registro que outra pessoa pode repetir. |
| [**lupa-e-lampiao**](plugins/lupa-e-lampiao) | Lê um texto de perto, uma unidade por vez, com intérpretes que divergem. |
| [**advocatus-diaboli**](plugins/advocatus-diaboli) | Encontra pontos cegos e faz as perguntas difíceis antes da banca ou do cliente. |
| [**sabatina**](plugins/sabatina) | Treina para prova, banca e entrevista, com simulação e correção por critérios. |

### Divulgar

| Skill | O que faz |
|---|---|
| [**vitral**](plugins/vitral) | Transforma conteúdo denso em carrossel, roteiro de vídeo, fio ou newsletter, com fidelidade à fonte. |
| [**carrossel-viral-de-nicho**](plugins/carrossel-viral-de-nicho) | Produz o carrossel completo, do roteiro às artes, com estética sacra analógica. |

### Automatizar com IA

| Skill | O que faz |
|---|---|
| [**golem**](plugins/golem) | Cria, testa e conserta prompts, skills e equipes de agentes. |
| [**modo-orquestrador**](plugins/modo-orquestrador) | Um modelo forte planeja e vários executores mais baratos trabalham em paralelo. |

## Exemplo

Modelos de linguagem revisam bem, mas às vezes apagam um dado sem avisar. A skill `ourives` compara as versões com um script. Aqui, a revisão trocou "120 pessoas em Recife" por "várias pessoas":

```console
$ python comparar_versoes.py original.md revisado.md
frases do original alteradas: 1 de 2 (50%)
tamanho: 11 para 9 palavras (-18%)

Números: 1 sumiram, 0 apareceram
  - sumiu: 120

Nomes e siglas: 1 sumiram, 0 apareceram
  - sumiu: Recife
```

A ideia se repete na coleção: o modelo cuida da linguagem, e um script confere o que precisa ser exato.

## Qual usar

```mermaid
flowchart LR
    A[O que você tem?] --> B[Um tema] --> B1[astrolabio: achar fontes]
    B --> B2[scriptorium: escrever]
    A --> C[Um texto pronto] --> C1[ourives: revisar]
    C --> C2[advocatus-diaboli: testar as ideias]
    C --> C3[lupa-e-lampiao: entender a fundo]
    C --> C4[pedra-de-roseta: traduzir ou clarear]
    C --> C5[vitral ou carrossel: divulgar]
    A --> D[Vários documentos] --> D1[palimpsesto: unir]
    A --> E[Prova ou entrevista] --> E1[sabatina: treinar]
    A --> F[Tarefa que se repete] --> F1[golem: criar o prompt]
    A --> G[Tarefa grande e divisível] --> G1[modo-orquestrador: dividir entre agentes]
```

## Como a qualidade é conferida

- **Validação automática** a cada envio: estrutura das skills, manifestos e catálogo.
- **Testes dos scripts** em Python, rodados no GitHub Actions.
- **Casos de avaliação** em dez das doze skills: um pedido típico e um difícil, com critérios escritos. Ainda não há resultados publicados.
- **Scripts sem dependências externas**, para rodar em qualquer máquina com Python 3.10 ou mais recente.

## Princípios

1. **Fonte antes de frase.** O que não foi conferido é marcado como não conferido.
2. **A autoria é da pessoa.** Tese, posição e escolhas são dela.
3. **Mostrar a lacuna.** Limites e falhas aparecem na entrega.
4. **Qualidade, não disfarce.** Nenhuma skill serve para esconder o uso de IA.

## Organização

```
plugins/NOME/          um plugin independente por skill
  README.md            o que é e como pedir
  skills/NOME/
    SKILL.md           instruções
    references/        apoio lido sob demanda
    scripts/           conferências em Python
    evals/             casos de avaliação
downloads/             um arquivo .plugin por skill
ferramentas/           validação e empacotamento
testes/                testes dos scripts
modelo/                ponto de partida para uma skill nova
```

## Contribuir

Problemas e sugestões são bem-vindos em [Issues](https://github.com/fabinthekid-coder/claude-skills/issues). Para propor uma skill, veja [CONTRIBUTING.md](CONTRIBUTING.md).

## Autor e licença

Criado por [Fábio Ferreira Filho](https://github.com/fabinthekid-coder).

As skills com arquivo `LICENSE` na pasta usam a licença MIT. `carrossel-viral-de-nicho` e `modo-orquestrador` ainda não têm licença aberta: fale comigo antes de redistribuir.
