# Equipes de agentes

## Vale a pena quando
- há partes independentes que rodam ao mesmo tempo (ler 30 fontes, revisar 12 capítulos);
- o volume não cabe bem num só contexto;
- quem confere não deve ser quem fez.

## Não vale quando
- cada etapa depende da anterior;
- a tarefa cabe numa conversa;
- o "agente" é só um nome para um passo do processo.

## Desenho básico

Um **orquestrador** (modelo mais forte) planeja, decide e integra. **Executores** (modelos mais baratos) leem, buscam, rascunham e conferem. Um **revisor** que não viu a produção avalia o resultado.

Decisões de tese, escolha entre interpretações e verificação final ficam com o orquestrador. Se tudo for delegado, ninguém entende o conjunto.

## Ficha de cada agente

```
Nome e missão: (uma frase)
Recebe: (arquivos e decisões, o mínimo que basta)
Faz: (passos)
Entrega: (arquivo e formato)
Pronto quando: (critério verificável)
Não faz: (o que é de outro agente)
Se travar: devolve "bloqueado" e diz o que falta
```

## Regras que evitam desastre

1. **Um arquivo, um dono por rodada.** Dois agentes no mesmo arquivo se sobrescrevem.
2. **Relatório curto, conteúdo em arquivo.** Senão o contexto do orquestrador enche.
3. **Limite de voltas.** Executa, verifica, corrige, no máximo 3 vezes. Depois, sobe o problema.
4. **Portões.** O orquestrador abre o arquivo e confere antes da fase seguinte. Relatório de sucesso não é prova.
5. **Orçamento.** Defina quantos agentes e quanto cada um pode gastar.
6. **Decisões registradas**, para que ninguém reabra o que já foi resolvido.

## Exemplo: produção de e-book

| Fase | Agente | Em paralelo? |
|---|---|---|
| Localizar fontes | pesquisador, um por tema | sim |
| Fichar | leitor, um por lote | sim |
| **Decidir tese e sumário** | orquestrador | não |
| Redigir | redator, um por capítulo | sim |
| Conferir citações | verificador | sim |
| Parecer | revisor que só lê o final | não |
| Integrar e uniformizar a voz | orquestrador | não |

Comece com dois agentes e acrescente só quando um gargalo aparecer.
