---
name: modo-orquestrador
description: Configura e roda o "Modo Deus" do Claude Code, com um modelo forte (Opus) como orquestrador que planeja e vários executores baratos (Haiku) em paralelo, cada um num ciclo executa → verifica → corrige até bater um objetivo. Use sempre que o usuário pedir "modo deus", "modo orquestrador", orquestrador + executores, Opus planejando e Haiku executando, subagentes em paralelo, economizar tokens em tarefas grandes, configurar .claude/agents ou o limite de auto-compactação, ou quando chegar uma tarefa grande e divisível (refatorar vários módulos, pesquisar muitas fontes, gerar muitos arquivos) num ambiente que tem a ferramenta de subagentes.
---

# Modo Orquestrador ("Modo Deus")

Um modelo caro pensa e vários modelos baratos executam. O orquestrador (Opus, ou o modelo da sessão principal) entende o pedido, quebra em subtarefas independentes e define para cada uma um **objetivo verificável**. Os executores (Haiku) trabalham em paralelo, cada um no ciclo **executa → verifica → corrige** até o objetivo ser cumprido ou o limite de tentativas acabar. No fim o orquestrador junta tudo e faz a verificação final.

Isso funciona porque a maior parte dos tokens de uma tarefa grande vai em trabalho braçal (ler arquivos, escrever, rodar testes), e esse trabalho custa bem menos no Haiku. O raciocínio caro fica concentrado no plano e na revisão. É o mesmo padrão que a Anthropic descreve em "How we built our multi-agent research system": um agente líder planeja e cria subagentes paralelos.

A skill tem dois modos. Descubra qual o usuário quer:

- **Configurar**: preparar um projeto do Claude Code para trabalhar assim (arquivos de agente, CLAUDE.md, settings).
- **Executar**: usar o padrão agora, numa tarefa concreta.

Se o pedido for só "ativa o modo deus" sem tarefa, é Configurar. Se vier uma tarefa grande, é Executar (e pode oferecer Configurar no final).

---

## Modo 1: Configurar o projeto

Estrutura que o vídeo de origem mostra e que esta skill instala:

```
meu-projeto/
├── CLAUDE.md              ← regras do orquestrador (a sessão principal lê sempre)
└── .claude/
    ├── settings.json      ← modelo principal + limite de auto-compactação
    ├── agents/
    │   └── executor.md    ← subagente Haiku com o ciclo executa/verifica/corrige
    └── skills/            ← skills do projeto (opcional)
```

**Por que não existe `orquestrador.md` como subagente:** no Claude Code um subagente não pode criar outros subagentes. Se o orquestrador fosse um arquivo em `.claude/agents/`, ele não conseguiria chamar os executores. Por isso o papel de orquestrador fica com a sessão principal, e as regras dele vão no `CLAUDE.md`, que ela carrega sempre. Explique isso ao usuário se ele esperar o arquivo do vídeo.

### Passos

1. Pergunte (ou deduza do contexto) três coisas:
   - pasta do projeto;
   - limite de auto-compactação: **40** para uso normal, **60** para tarefas maiores (os valores do vídeo), ou não mexer;
   - se a sessão principal deve usar Opus por padrão.
2. Rode o instalador. Ele não sobrescreve arquivos que já existem, a menos que receba `--force`:
   ```bash
   python <caminho-da-skill>/scripts/instalar.py <pasta-do-projeto> --compactacao 40 --modelo-principal opus
   ```
   Use `--compactacao nenhuma` para não mexer no limite e omita `--modelo-principal` para manter o modelo atual.
3. Se não puder rodar Python, copie à mão: `assets/agents/executor.md` vai para `.claude/agents/executor.md`, e o conteúdo de `assets/CLAUDE-orquestrador.md` entra no fim do `CLAUDE.md` do projeto.
4. Mostre ao usuário o que foi criado ou alterado e explique como usar: abrir o Claude Code nessa pasta e pedir a tarefa grande normalmente. O orquestrador decide sozinho quando vale delegar.

### Sobre a auto-compactação (avise o usuário)

A auto-compactação resume a conversa quando o contexto enche. Com um limite mais baixo ela dispara mais cedo, então o orquestrador trabalha com um contexto mais enxuto e gasta menos por turno. O preço é perder detalhes antigos mais cedo. Essa é a lógica dos valores 40/60 do vídeo.

A variável é `CLAUDE_AUTOCOMPACT_PCT_OVERRIDE`, colocada no bloco `env` do `settings.json`. Dois cuidados que valem dizer ao usuário:
- em várias versões do Claude Code, o valor posto no `settings.json` foi ignorado pela lógica de compactação. Se não surtir efeito, ele pode exportar a variável no shell (`export CLAUDE_AUTOCOMPACT_PCT_OVERRIDE=40` no `~/.zshrc` ou `~/.bashrc`);
- ela só consegue **antecipar** a compactação. Valores acima do padrão interno não atrasam nada.

---

## Modo 2: Executar uma tarefa

### Primeiro, vale a pena?

Orquestrar tem custo fixo: escrever o plano, criar os agentes, juntar os resultados. Só compensa quando a tarefa tem **várias partes que podem andar em paralelo** e cada parte dá trabalho de verdade. Faça você mesmo, sem delegar, quando:
- a tarefa tem poucos passos ou mexe em um ou dois arquivos;
- cada passo depende do resultado do anterior (não dá para paralelizar);
- o trabalho exige julgamento fino o tempo todo (decisão de arquitetura, texto delicado).

Se não houver ferramenta de subagentes no ambiente (por exemplo, fora do Claude Code), siga o mesmo plano em sequência e aplique o ciclo executa → verifica → corrige você mesmo em cada parte.

### 1. Planejar (orquestrador)

Antes de criar qualquer executor, escreva um plano curto com:

- **Objetivo final** e como saber que ele foi atingido (ex.: "todos os testes passam e `npm run build` termina sem erro").
- **Subtarefas**, até 8 por rodada. Cada uma precisa ser independente das outras e ter:
  - **Objetivo**: uma frase, no imperativo.
  - **Critério de pronto verificável**: algo que o executor consegue checar sozinho (comando que passa, arquivo que existe com tal conteúdo, contagem que bate). "Ficar bom" não serve como critério.
  - **Contexto mínimo**: só os arquivos, trechos e decisões de que ele precisa. Executor com contexto demais fica mais caro e se perde.
  - **Limites**: o que ele não deve tocar. Duas subtarefas nunca editam o mesmo arquivo, porque edições paralelas no mesmo arquivo se sobrescrevem.
  - **Formato de retorno**: pedir um resumo curto e não o conteúdo inteiro. Assim o contexto do orquestrador fica limpo.

Mostre o plano ao usuário em poucas linhas se ele estiver acompanhando. Se a tarefa for cara de refazer e o pedido for ambíguo, confirme antes de disparar.

### 2. Disparar os executores em paralelo

Crie todos os executores da rodada **na mesma mensagem** (várias chamadas da ferramenta de subagente juntas) para que rodem ao mesmo tempo. Use o subagente `executor` se o projeto estiver configurado. Se não estiver, use um subagente genérico com `model: haiku` e cole o ciclo abaixo no prompt.

Modelo de prompt para cada executor:

```
OBJETIVO: <uma frase>
PRONTO QUANDO: <critério verificável>
CONTEXTO: <arquivos/trechos/decisões relevantes>
NÃO TOQUE EM: <arquivos ou áreas proibidas>
CICLO: execute, verifique contra o critério, corrija o que falhou. No máximo 3 voltas.
RETORNE: STATUS (concluído | bloqueado), o que mudou (arquivos), como verificou, e se bloqueado o motivo e o que falta.
```

### 3. O ciclo do executor

Cada executor:
1. **Executa** a subtarefa.
2. **Verifica** contra o critério de pronto, rodando de fato o teste, o comando ou a checagem. "Parece certo" não conta como verificação.
3. **Corrige** o que falhou e volta ao passo 2.

Ele para quando o critério passa ou quando completa 3 voltas. Se parar sem cumprir, devolve "bloqueado" com o motivo. Executor que insiste além disso costuma andar em círculos e gastar à toa.

### 4. Integrar e verificar (orquestrador)

- Leia os relatórios. Para cada "bloqueado", decida: reescrever a subtarefa com mais contexto e mandar de novo uma vez, subir essa subtarefa para um modelo mais forte (Sonnet ou Opus), ou fazer você mesmo.
- Junte as partes e rode a **verificação do objetivo final**. Ela é sua responsabilidade e não pode ser delegada, porque cada executor só enxerga o próprio pedaço.
- Se surgirem problemas de integração, faça uma nova rodada curta com subtarefas de correção.

### 5. Relatar ao usuário

Diga o que foi feito, como foi verificado e o que ficou pendente. Não repasse os relatórios dos executores na íntegra.

---

## Exemplo rápido

Pedido: "Adiciona testes unitários para os 6 serviços em `src/services/`."

- Plano: 6 subtarefas, uma por serviço. Cada uma tem como objetivo "criar `tests/<servico>.test.ts` cobrindo as funções públicas", como critério "`npx vitest run tests/<servico>.test.ts` passa", só pode tocar no próprio arquivo de teste e lê apenas o serviço correspondente.
- Os 6 executores Haiku rodam juntos, cada um no seu ciclo.
- O orquestrador roda a suíte inteira no fim e corrige conflitos (por exemplo, um mock global duplicado).

## Arquivos desta skill

- `scripts/instalar.py`: configura um projeto (executor, CLAUDE.md, settings.json).
- `assets/agents/executor.md`: definição do subagente executor.
- `assets/CLAUDE-orquestrador.md`: regras do orquestrador para o CLAUDE.md.
