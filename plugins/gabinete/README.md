# Gabinete de Curiosidades

Dez skills para Claude, em português, para quem escreve, pesquisa, estuda e divulga com IA.

Os gabinetes de curiosidades reuniam, numa sala só, astrolábios, manuscritos, pedras e autômatos. Este reúne métodos. Cada skill nasceu de um uso repetido e foi generalizada para servir a qualquer área: direito, teologia, história, saúde, engenharia, negócios, literatura.

## O acervo

| Skill | O que faz | Peça assim |
|---|---|---|
| [scriptorium](skills/scriptorium/SKILL.md) | Escreve textos longos com tese, plano e fontes verificadas | "Me ajuda a escrever um artigo sobre..." |
| [ourives](skills/ourives/SKILL.md) | Revisa com intervenção mínima e preserva a voz do autor | "Deixa mais fluido, mas não muda as ideias" |
| [palimpsesto](skills/palimpsesto/SKILL.md) | Funde vários documentos em um sem perder conteúdo | "Junta esses três cadernos sem excluir nada" |
| [pedra-de-roseta](skills/pedra-de-roseta/SKILL.md) | Traduz ou clarifica com fidelidade integral | "Deixa mais claro, não mais resumido" |
| [advocatus-diaboli](skills/advocatus-diaboli/SKILL.md) | Encontra pontos cegos e faz perguntas difíceis | "Onde essa pesquisa quebra?" |
| [astrolabio](skills/astrolabio/SKILL.md) | Faz busca sistemática, com protocolo e registro | "Pesquisa esses termos em cada tribunal" |
| [lupa-e-lampiao](skills/lupa-e-lampiao/SKILL.md) | Lê um texto de perto, unidade por unidade | "Vamos estudar esse capítulo, um versículo por vez" |
| [sabatina](skills/sabatina/SKILL.md) | Treina para prova, banca e entrevista | "Tenho entrevista quinta, simula comigo" |
| [vitral](skills/vitral/SKILL.md) | Transforma conteúdo denso em divulgação honesta | "Faz um carrossel desse artigo" |
| [golem](skills/golem/SKILL.md) | Cria, testa e conserta prompts, skills e agentes | "Quero um prompt que sempre faça..." |

## Qual usar

```mermaid
flowchart TD
    A[O que você tem?] --> B[Só um tema ou fontes soltas]
    A --> C[Um texto pronto]
    A --> D[Vários documentos]
    A --> E[Uma data marcada]
    A --> F[Uma tarefa que se repete]
    B --> B1[Falta encontrar material: astrolabio]
    B --> B2[Hora de escrever: scriptorium]
    C --> C1[É meu, quero melhorar a escrita: ourives]
    C --> C2[É meu, quero testar as ideias: advocatus-diaboli]
    C --> C3[Quero entender a fundo: lupa-e-lampiao]
    C --> C4[Outra língua ou linguagem mais clara: pedra-de-roseta]
    C --> C5[Quero divulgar: vitral]
    D --> D1[palimpsesto]
    E --> E1[sabatina]
    F --> F1[golem]
```

As skills também se encadeiam. Um percurso completo para um artigo:

**astrolabio** (achar) → **lupa-e-lampiao** (ler) → **scriptorium** (escrever) → **advocatus-diaboli** (atacar) → **ourives** (lapidar) → **sabatina** (defender) → **vitral** (divulgar)

## Instalação

**Claude Code, como plugin (as dez de uma vez)**

```
/plugin marketplace add fabinthekid-coder/claude-skills
/plugin install gabinete@skills-em-portugues
```

**Claude Code, manualmente**

```bash
git clone https://github.com/fabinthekid-coder/claude-skills.git
mkdir -p ~/.claude/skills
cp -r claude-skills/plugins/gabinete/skills/ourives ~/.claude/skills/      # uma
cp -r claude-skills/plugins/gabinete/skills/* ~/.claude/skills/            # todas
```

Para usar só num projeto, copie para `.claude/skills/` dentro dele.

**Aplicativo do Claude (web, desktop, celular)**

Na pasta `plugins/gabinete`:

```bash
python ferramentas/empacotar.py          # gera dist/NOME.skill
```

Envie o arquivo `.skill` na área de skills das configurações. A disponibilidade depende do plano e das permissões da organização.

**Outras IAs.** O corpo de cada `SKILL.md` é texto comum e pode ser colado como instrução. Os scripts são Python puro e rodam em qualquer lugar.

## Uso

Fale normalmente. A skill é acionada quando o pedido combina com a descrição dela. Para garantir, chame pelo nome: `/ourives` ou, instalada como plugin, `/gabinete:ourives`.

## Scripts

Seis verificações que modelos de linguagem fazem mal e um script faz bem. Exigem Python 3.10 ou mais recente, sem dependências.

| Script | Responde |
|---|---|
| `scriptorium/scripts/conferir_citacoes.py` | Toda citação está nas referências, e vice-versa? |
| `ourives/scripts/auditar_tiques.py` | Onde há frases genéricas ou infladas? |
| `ourives/scripts/comparar_versoes.py` | O que a revisão mudou, e algum dado sumiu? |
| `palimpsesto/scripts/cobertura.py` | Que trecho das fontes ficou de fora? |
| `pedra-de-roseta/scripts/conferir_fidelidade.py` | A versão preservou estrutura, números e tamanho? |
| `astrolabio/scripts/triagem.py` | Quantos itens únicos há, e o fluxo fecha? |

Eles apontam onde olhar. Nenhum substitui a leitura.

## Organização

```
skills/            uma pasta por skill
  NOME/
    SKILL.md       instruções
    references/    textos de apoio, lidos sob demanda
    scripts/       verificações
    assets/        moldes
    evals/         casos de teste
modelo/            ponto de partida para uma skill nova
ferramentas/       validação e empacotamento
testes/            testes dos scripts
.claude-plugin/    manifesto para instalar como plugin
```

## Princípios da casa

1. **Fonte antes de frase.** O que não foi conferido é marcado como não conferido.
2. **A autoria é da pessoa.** Tese, posição e escolhas interpretativas são dela.
3. **Mostrar a lacuna.** Limites e falhas aparecem na entrega.
4. **Qualidade, não disfarce.** Nenhuma skill serve para esconder o uso de IA de quem pediu que ele fosse declarado.

## Contribuir

Veja [CONTRIBUTING.md](CONTRIBUTING.md). Licença [MIT](LICENSE).
