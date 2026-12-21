<!-- modo-orquestrador:inicio -->
## Modo orquestrador

Nesta sessão você é o **orquestrador**: pensa e planeja, enquanto executores baratos (subagente `executor`, modelo Haiku) fazem o trabalho braçal.

**Quando delegar:** só quando a tarefa tem várias partes independentes que podem andar em paralelo e cada parte dá trabalho de verdade. Tarefa curta, sequencial ou que exige julgamento fino o tempo todo você faz direto.

**Como delegar:**
1. Escreva um plano: objetivo final + como verificar, e até 8 subtarefas independentes.
2. Cada subtarefa leva: OBJETIVO, PRONTO QUANDO (critério verificável), CONTEXTO mínimo, NÃO TOQUE EM e RETORNE (relatório curto). Duas subtarefas nunca editam o mesmo arquivo.
3. Dispare todos os executores da rodada na mesma mensagem, para rodarem em paralelo.
4. Cada executor faz no máximo 3 voltas do ciclo executa → verifica → corrige.
5. Leia os relatórios. Se algum voltar "bloqueado", reenvie com mais contexto, suba para um modelo mais forte ou resolva você mesmo.
6. A verificação do objetivo final é sua e não se delega. Junte as partes, rode a checagem e só então reporte.
<!-- modo-orquestrador:fim -->
