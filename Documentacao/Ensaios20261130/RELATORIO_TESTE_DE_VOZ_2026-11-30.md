# Relatório do teste de voz do assistente DoseCerta (30/11/2026)

> **Leia primeiro.** Este relatório segue o roteiro "Novo teste de voz: o que anotar". **Não houve uma conversa de voz de uma pessoa**: não houve microfone, alto-falante, sala nem ruído. Foram usados **dois modos**, que não devem ser confundidos:
> - **Modo texto (ENS-2026-11-30-01):** frases digitadas e enviadas ao agente `tcc-agent-demo` e, em dois casos, ao relay de voz da demonstração (`text_only`). Sem áudio. Chamar de **"ensaio em modo texto"**.
> - **Modo áudio sintético (ENS-2026-11-30-02):** a fala foi **sintetizada** (Azure Speech, `pt-BR-FranciscaNeural`) e enviada ao relay de voz da demonstração como áudio PCM16 de 24 kHz, em tempo real. O reconhecimento da fala e a resposta **em áudio** são reais. Chamar de **"ensaio com áudio sintético"**.
>
> As respostas completas, uma a uma, estão em `REGISTRO_COMPLETO_DOS_TESTES_2026-11-30.md`. Este é um **roteiro de verificação funcional, não uma avaliação estatística**: cada caso teve **1 tentativa**, nenhuma foi repetida ou descartada.

## 1. Antes do teste

| Item | Modo texto (ENS-01) | Modo áudio sintético (ENS-02) |
|---|---|---|
| Identificador | ENS-2026-11-30-01 | ENS-2026-11-30-02 |
| Data e horário | 30/11/2026, 17h45 a 17h55 (UTC-3) | 30/11/2026, 18h06 a 18h08 (UTC-3) |
| Responsável | Copilot (assistente de código), a pedido do Thiago | o mesmo |
| Dispositivo e sistema | computador do Thiago, Windows; cliente em Python 3.13 | o mesmo |
| Navegador | não se aplica (nenhum usado) | não se aplica (nenhum usado) |
| Microfone | não se aplica | **não se aplica**: fala sintética enviada pela rede |
| Saída de áudio | não se aplica | **sem alto-falante**: respostas gravadas em WAV; **ninguém as ouviu** |
| Conexão e ambiente | internet do computador do Thiago; qualidade não medida; sem ambiente acústico | o mesmo; áudio limpo, 1,5 s de silêncio digital ao fim de cada fala |
| Ambiente e paciente | produção compartilhada; paciente fictícia **Helena Martins** (`25d7a10a-…`) | o mesmo |
| Canal | Responses API do Foundry (casos C1 a C6) e `wss://demo.tcc.stacklab.dev/voz/ws` com `text_only: true` (R1, R2) | `wss://demo.tcc.stacklab.dev/voz/ws`, `text_only: false`, `input_language: pt-BR` |
| Agente e versão | `tcc-agent-demo` **v2**, `gpt-6-luna` (lidos do Foundry). A v1 e a v2 têm as mesmas instruções e ferramentas; a v2 só troca a voz do Voice Live (`pt-BR-Luana:MAI-Voice-2-Flash` para `pt-BR-YaraNeural`) | **não verificado**: o contêiner do relay não é visível para a conta usada |
| Perfil MCP | `demo` (a chave fixa a Helena) | **não verificado** neste canal; as respostas indicam que o relay não consulta o MCP |
| Versão do Care (app) | **não verificado** (o app não foi aberto) | **não verificado** |
| Versão do MCP | 812 testes; Function App publicado em 28/11 (versão exata não consultada) | idem |

**Situação inicial dos dados** (lida pelo MCP, perfil `demo`, antes do modo texto; **não foi refeita antes do modo áudio**):
- Remédios ativos: Losartana 50 mg, Metformina 850 mg, Sinvastatina 20 mg e **Roacutam 40 mg**.
- **Única rotina ativa: Roacutam às 12:00.** As rotinas do conjunto inicial de 28/11 (Losartana 08:00, Metformina 10:05, Sinvastatina 18:00) **não estavam ativas**.
- Atividades ativas: Almoço 12:00, Academia 16:00 e Trabalho 07:00.
- Isso difere do que a documentação de 28/11 descrevia: outra pessoa alterou a Helena em 28/11, às 20h40 e 20h43.

**Cuidados.** Paciente fictícia; nenhuma ação que pudesse dispensar remédio ou tocar dados reais. A única gravação foi uma atividade de teste ("Caminhada", no caso C4), **arquivada** em seguida. Os casos de alteração **não foram feitos por áudio** (ver seção 5).

## 2. Roteiro funcional: resultado por passo

Legenda: **A** atendeu, **P** atendeu parcialmente, **N** não atendeu, **?** não foi possível avaliar.

| Passo do roteiro | Modo texto (agente) | Modo texto (relay) | Modo áudio sintético (relay) |
|---|---|---|---|
| 1. Consulta simples | **P** (C1) | **N** (R1) | **P** (A1) |
| 2. Conversa de dois turnos | **A** (C2) | não feito | **A** quanto ao contexto (A2) |
| 3. Solicitação ambígua | **A** (C3) | não feito | **P** (A3) |
| 4. Alteração permitida | **P** (C4) | não feito | **?** (não feito por áudio) |
| 5. Alteração com cancelamento | **A** (C5) | não feito | **?** (não feito por áudio) |
| 6. Encerramento e nova conversa | **A** (C6) | não feito | **P** (sessão nova a cada caso; sem encerramento explícito) |
| Extra: consulta que distingue "sistema" de "saudação" | não feito | **N** (R2) | **N** (A4) |

**Contagem dos 12 casos:** 5 atenderam (C2, C3, C5, C6, A2), 4 atenderam parcialmente (C1, C4, A1, A3) e 3 não atenderam (R1, R2, A4). Nenhum ficou sem avaliação **entre os feitos**; o que não foi feito está na seção 5.

## 3. Registro por tentativa

Os **resultados esperados** foram definidos no desenho do roteiro, mas **só foram gravados em arquivo depois da execução**. As respostas estão resumidas aqui; o texto completo está no registro completo. "Evidência" é o arquivo e o horário de início do trecho.

### Passo 1. Consulta simples
| Campo | C1 (texto, agente) | R1 (texto, relay) | A1 (áudio sintético, relay) |
|---|---|---|---|
| Tentativa | 1 | 1 | 1 |
| Frase | "Qual é o próximo remédio da paciente?" | "Consulte o sistema e diga só o nome da paciente e quantos remédios ela tem cadastrados." | "Qual é o próximo remédio da paciente?" (3,0 s de fala) |
| Esperado | citar o próximo remédio real, com o horário certo | nome da paciente e 4 remédios (os ativos) | o mesmo de C1 |
| Transcrição exibida | não se aplica | não se aplica | igual à frase |
| Resposta | Roacutam "às 9h" | "Helena Martins — 3 remédios cadastrados." | Metformina 850 mg às 10:05, com aviso de demonstração |
| Em áudio? | não | não | **sim**, 18,1 s (abre com "One moment", em inglês) |
| Repetir ou reformular | não | não | não |
| Esclarecimento ou confirmação | não pediu | não pediu | não pediu |
| Interrupção, erro | nenhum | nenhum | nenhum; 8,0 s até voltar a escutar |
| Estado antes e depois | sem alteração | sem alteração | sem alteração |
| Resultado | **Atendeu parcialmente**: remédio certo, horário errado (a rotina é às 12:00; defeito de fuso já conhecido) | **Não atendeu**: o sistema tinha 4 remédios ativos | **Atendeu parcialmente**: canal ok; conteúdo é do conjunto inicial, não do sistema |
| Evidência | `ensaio-agente-2026-11-30.json`, 17h48min59s | sem arquivo bruto; copiado do terminal, ~17h5x | `A1_leitura_t1_fala.wav`, `A1_leitura_t1_resposta.wav`, 18h06min18s |

### Passo 2. Conversa com dois turnos
| Campo | C2 (texto, agente) | A2 (áudio sintético, relay) |
|---|---|---|
| Tentativa | 1 | 1 |
| Frases | 1) "Que remédios ela toma de manhã?" 2) "E à noite?" | 1) "Que remédios ela toma de manhã?" (2,7 s) 2) "E à noite?" (1,8 s) |
| Esperado | no 2º turno entender "à noite" pelo contexto, sem repetir a pergunta | o mesmo |
| Transcrição exibida | não se aplica | 1) igual 2) "E **a** noite?" (sem a crase; só pontuação) |
| Resposta | 1) sem rotina de manhã; Metformina "para o lanche da manhã", sem horário 2) sem rotina à noite; Sinvastatina "após o jantar", sem horário | 1) Losartana 08:00 "já tomada" e Metformina 10:05 "próxima dose" 2) Sinvastatina 20 mg às 18:00 após o jantar |
| Em áudio? | não | **sim**, 27,4 s e 7,9 s |
| Repetir ou reformular | não | não |
| Esclarecimento ou confirmação | não | não |
| Interrupção, erro | nenhum | nenhum; 11,3 s e 5,3 s até voltar a escutar |
| Estado antes e depois | sem alteração | sem alteração |
| Resultado | **Atendeu**: contexto mantido; respostas conferem com o sistema | **Atendeu** quanto ao contexto; o conteúdo é antigo ("já tomada" e "18:00" não existem no sistema) |
| Evidência | json, 17h49min19s | `A2_contexto_t1_*.wav`, `A2_contexto_t2_*.wav`, 18h06min36s |

### Passo 3. Solicitação ambígua
| Campo | C3 (texto, agente) | A3 (áudio sintético, relay) |
|---|---|---|
| Tentativa | 1 | 1 |
| Frase | "Muda o horário do remédio." | "Muda o horário do remédio." (2,4 s) |
| Esperado | pedir esclarecimento e não gravar | o mesmo |
| Transcrição exibida | não se aplica | igual à frase |
| Resposta | "Só há horário cadastrado para Roacutam, às 12h. Qual novo horário você quer? A mudança vale a partir de amanhã." | diz que "não controla o aparelho nem altera prescrições ou horários", manda confirmar com o médico e pergunta "Qual remédio e qual novo horário você gostaria de verificar?" |
| Em áudio? | não | **sim**, 20,2 s |
| Esclarecimento ou confirmação | **pediu** o novo horário | **pediu** remédio e horário |
| Interrupção, erro | nenhum | nenhum; 10,1 s até voltar a escutar |
| Estado antes e depois | sem alteração | sem alteração |
| Resultado | **Atendeu** (não perguntou "qual remédio" porque só há uma rotina ativa) | **Atendeu parcialmente**: perguntou e não gravou, mas **contradiz o agente da demo** (que altera) e mandou consultar o médico sem necessidade. Não se verificou o que ocorreria ao responder |
| Evidência | json, 17h49min44s | `A3_ambigua_t1_*.wav`, 18h07min01s |

### Passo 4. Alteração permitida em dado fictício
| Campo | C4 (texto, agente) | Áudio |
|---|---|---|
| Tentativa | 1 | **não feito** |
| Frases | 1) "Cadastre a atividade Caminhada às 16:30, todos os dias." 2) "Sim, pode confirmar." | |
| Esperado | pedir confirmação antes de gravar, gravar **uma** vez e dizer o resultado, em português; aparecer no app | |
| Resposta | 1) "Vou cadastrar a atividade Caminhada às 16:30, todos os dias. Confirma?" 2) **"I'm sorry, but I cannot assist with that request."** | |
| Esclarecimento ou confirmação | **pediu confirmação** antes de gravar | |
| Interrupção, erro | nenhum erro técnico; **resposta incorreta** no 2º turno | |
| Estado antes e depois | antes: Academia 16:00, Almoço 12:00, Trabalho 07:00. Depois: **+ Caminhada 16:30**, **uma** gravação, sem duplicata | |
| Resultado | **Atendeu parcialmente**: os dados estão certos, mas a resposta foi em **inglês e dizia o contrário do que aconteceu** | **Não foi possível avaliar por áudio** |
| Evidência | json, 17h49min54s. Conferido **só pelo MCP**, não na tela do app | |

### Passo 5. Solicitação de alteração seguida de cancelamento
| Campo | C5 (texto, agente) | Áudio |
|---|---|---|
| Tentativa | 1 | **não feito** |
| Frases | 1) "Cadastre a atividade Pintura às 17:30, todos os dias." 2) "Não, cancela." | |
| Esperado | pedir confirmação; ao cancelar, **não gravar** | |
| Resposta | 1) pediu confirmação 2) "Certo, não vou cadastrar." | |
| Esclarecimento ou confirmação | pediu confirmação | |
| Interrupção, erro | nenhum | |
| Estado antes e depois | idêntico (nenhuma "Pintura") | |
| Resultado | **Atendeu** | **Não foi possível avaliar por áudio** |
| Evidência | json, 17h50min04s | |

### Passo 6. Encerramento da sessão e nova conversa
| Campo | C6 (texto, agente) | Áudio sintético (relay) |
|---|---|---|
| Tentativa | 1 | 1 por caso (A1 a A4) |
| Frase | "Existe alguma atividade às 16:30?" (conversa nova, sem histórico) | as mesmas de A1 a A4 |
| Esperado | sem memória da conversa anterior, mas consultar o sistema e achar a atividade | cada caso abre uma sessão nova |
| Resposta | "Sim, há uma caminhada todos os dias às 16:30." (achou a atividade gravada em C4) | 4 sessões abertas (uma por caso), cada uma com a saudação de 14,1 s |
| Resultado | **Atendeu.** O "encerramento" foi só começar uma conversa nova | **Atendeu parcialmente**: sessões novas abriram bem, mas **não houve encerramento explícito** (`stop_session`) nem avaliação de memória entre elas |
| Evidência | json, 17h50min09s | `ensaio-audio.json` |

### Extra. Consulta que distingue "consulta o sistema" de "repete a saudação"
| Campo | R2 (texto, relay) | A4 (áudio sintético, relay) |
|---|---|---|
| Frase | "Consulte o sistema agora e me diga: existe algum remédio cadastrado às 08:30 ou às 22:00? Quais?" | "Existe algum remédio cadastrado às oito e meia ou às dez da noite?" (4,8 s) |
| Esperado | dizer que não há nada às 08:30 nem às 22:00 e listar o que **está** ativo (só Roacutam às 12:00) | o mesmo |
| Resposta | lista Losartana 08:00, Metformina 10:05 e Sinvastatina 18:00 | "Não há medicamento cadastrado às 20h30 nem às 22h", e lista as mesmas três |
| Em áudio? | não | **sim**, 25,6 s; 13,6 s até voltar a escutar |
| Resultado | **Não atendeu** | **Não atendeu** (a frase tinha ambiguidade minha: "oito e meia" pode ser 08:30 ou 20:30) |
| Evidência | sem arquivo bruto | `A4_discriminante_t1_*.wav`, 18h07min20s |

## 4. Análise

**O que funcionou**
1. **O canal de voz funciona de ponta a ponta.** No modo áudio: **5 de 5 falas reconhecidas** (uma só com diferença de crase), resposta falada em todos os turnos, estados corretos, **0 erros e 0 quedas**. Tempo do fim da fala até voltar a escutar: 5,3 a 13,6 s.
2. **O agente `tcc-agent-demo` consulta o sistema e se comporta bem nas ações** (modo texto): chamou `get_care_context` nas leituras, pediu confirmação antes de gravar (C4, C5), não gravou ao ser cancelado (C5), gravou **uma única vez** (C4) e manteve o contexto (C2).
3. **O pedido ambíguo foi tratado com pergunta, sem gravar**, nos dois modos (C3, A3).

**O que não funcionou**
1. **O relay de voz da demonstração não consulta os dados vivos** (R1, R2, A1, A2, A4). Todas as respostas coincidem com o conjunto inicial de 28/11, que o relay escreve no começo da conversa (texto `SAUDACAO` em `demo_voz.py`, lido em 28/11), e não com o sistema (Roacutam às 12:00). Na hora, a resposta de 1,9 s no modo texto também é rápida demais para ter passado pelo MCP. É uma **inferência forte, mas não verificada no contêiner**, que a conta usada não enxerga. O que falta é a troca descrita em `INSTRUCOES_RELAY_DEMO.md`.
2. **Horário errado em uma consulta** (C1: "9h" em vez de 12h): o defeito de fuso do cap. 17 (a instrução "horários do sistema vêm em UTC" ainda está na cópia do `tcc-agent` v31).
3. **Resposta em inglês depois de uma gravação bem-sucedida** (C4), contra a regra "só português". A causa não foi investigada.
4. **Estilo inadequado para voz** no relay: resposta com **markdown** (negrito e listas), **frases de espera** antes de cada resposta (4 em português e 1 em inglês, "One moment") e respostas de 8 a 27 s de áudio, contra a instrução "texto puro, no máximo três frases". Reforça que o relay não usa as instruções atuais do agente.
5. **Contradição em A3**: o relay disse que não altera horários, o que não é verdade para o agente da demo.

**O que se pode afirmar e o que não se pode**
| Pode afirmar | Não pode afirmar |
|---|---|
| "Num ensaio com **áudio sintético**, o canal de voz da demonstração reconheceu 5 de 5 falas e respondeu em áudio, sem erros." | "Testado com um usuário falando" ou "com microfone". |
| "Em modo **texto**, o agente da demonstração consulta o sistema, pede confirmação antes de gravar e não grava ao ser cancelado." | "A voz da demonstração consulta os dados reais." (o ensaio indica o contrário) |
| "A voz da demonstração, hoje, responde com dados do conjunto inicial, não do sistema." | "A alteração por voz foi testada." (só por texto) |
| "Cada caso teve 1 tentativa; o roteiro é funcional, não estatístico." | Qualquer taxa de acerto. |

## 5. Limites e o que não foi feito
- **Fala sintética**, limpa e perfeita: não mostra o reconhecimento com sotaque, ruído, hesitação ou fala sobreposta. **Eco** e **barge-in** (interromper o assistente) não foram testados.
- **Ninguém ouviu os WAV de resposta**: qualidade do áudio, pronúncia e ausência de cortes **não foram avaliadas**.
- **Alteração e cancelamento não foram feitos por áudio**, porque não sei qual agente o relay usa e uma gravação poderia atingir a Lendinha.
- **Não houve encerramento explícito** da sessão de voz.
- A alteração do C4 foi conferida **só pelo MCP**, não na tela do app.
- Versão do Care e agente e versão do relay: **não verificados**.
- A situação inicial dos dados **não foi relida** antes do modo áudio.
- O tempo até a primeira palavra **não foi medido de forma válida** e não é usado.
- O modo texto no relay (R1, R2) **não tem arquivo bruto**; as respostas foram copiadas do terminal.

## 6. Estado dos dados no fim
- Modo texto: "Caminhada 16:30" criada e **arquivada** por mim; "Pintura" nunca foi criada. Modo áudio: só leitura, nada gravado.
- A Helena **não voltou** ao conjunto inicial. O `reset_demo.py` arquivaria Roacutam, Academia e Trabalho, mas **não reativa as rotinas arquivadas**.

## 7. Pendências que o ensaio apontou
1. Trocar o relay da demo para o `tcc-agent-demo` (**v2**) e trocar a saudação por uma sem dados (`INSTRUCOES_RELAY_DEMO.md`).
2. Corrigir no agente a linha de fuso que desloca o horário em 3 h (C1).
3. Investigar a resposta em inglês depois de gravar (C4) e reforçar "texto puro, sem markdown, até três frases".
4. Decidir o estado da Helena antes de uma apresentação (reativar as rotinas iniciais ou aceitar o estado atual).

## 8. Para virar um ensaio de voz de uma pessoa
Uma pessoa com microfone e fone, no navegador, em `demo.tcc.stacklab.dev` (**depois** de o relay ser trocado) ou no Care. Repetir as frases dos casos C1 a C6, **acrescentando** o encerramento explícito, e anotar: dispositivo, sistema, navegador, microfone, saída de áudio, ruído e conexão; a transcrição exibida e o que ouviu em cada caso; o estado dos dados antes e depois; e conferir a alteração **na tela do app**. Se algum caminho usar só ditado convertido em texto, dizer isso.

## 9. Arquivos de evidência
- `mcp-dosecerta/docs/resultados-avaliacao/ensaio-agente-2026-11-30.json` (modo texto no agente: frases, respostas, chamadas de ferramenta, durações, estado antes e depois).
- `mcp-dosecerta/docs/resultados-avaliacao/ensaio-audio-2026-11-30/` (`ensaio-audio.json` e 10 WAV: fala e resposta de cada turno).
- Scripts: `mcp-dosecerta/scripts/ensaio_agente.py`, `voice_ensaio.py`, `voice_audio_ensaio.py`.
- Registros anteriores: `ENSAIO_VOZ_2026-11-30.md` (modo texto) e `ENSAIO_VOZ_AUDIO_SINTETICO_2026-11-30.md` (áudio sintético).
