# DoseCerta — correções das 22 pendências

Revisão de 30/11/2026. A base consultada é o snapshot `bbeb3cb7f8a8bb64abb00ff5f5007e40be3ae257` do repositório DoseCerta-TCC. Não houve publicação no GitHub nem modificação de serviços externos.

## Como foi reconstruída a numeração

O projeto contém 22 avisos técnicos ativos, além de três pré-textuais. Os itens 1–22 abaixo seguem a ordem dos avisos técnicos nos capítulos e apêndices atuais. O inventário antigo de 31 avisos não correspondia mais às chamadas ativas: BE02-AGENDA, por exemplo, já não aparecia como aviso no fonte atual. Por isso, o item 7 foi associado a BE05-IMPLANTACAO, e o 8 a BE03-SEGURANCA. A numeração e os identificadores ficam juntos para tornar essa correspondência auditável.

## O que saiu dos avisos vermelhos

**1, 2, 3, 8, 10, 12, 14, 17, 18, 19, 20 e 22.** São 12 encerramentos editoriais por confirmação, decisão de escopo ou atualização desta revisão. Isso não significa aprovação experimental integral.

**Continuam técnicos:** 4, 5, 6, 7, 9, 11, 13, 15, 16 e 21. Parte dos itens 5, 6 e 9 já foi atendida; os avisos foram reduzidos ao que falta. Os itens delegados não foram apagados por estarem apenas solicitados.

## Registro item a item

| Nº | Identificador | Situação | Tratamento |
|---|---|---|---|
| 1 | `ARQ01` | Encerrada por confirmação | A autora confirmou a arquitetura; aviso ARQ01 removido. |
| 2 | `MEC03` | Encerrada por confirmação | Correspondência com desenho V75 registrada como declaração da equipe, sem inventar medidas instrumentais. |
| 3 | `MEC04` | Encerrada no escopo de fabricação | Impressão 3D em PLA, Bambu Lab informada como Bambu Lab 1 e Creality K1C registradas. Parâmetros não recuperados permanecem uma limitação, não valores presumidos. |
| 4 | `ELE02` | Aguardando Toca | Conferência final de vias, polaridade, continuidade, bitolas e proteções; aviso ELE02 mantido. |
| 5 | `ELE01` | Complementada; aguardando Toca | Lista prevê fonte 5 V/10 A; medida registrada de 5 V no driver parado. Corrente, transientes e confirmação da fonte instalada ainda ausentes. |
| 6 | `EMB01` | Complementada; aguardando Toca | Documento recebido identifica versões, linguagem, USB inicial e atualização I²C. Restam manifestos/hashes e registros de gravação da configuração apresentada. |
| 7 | `BE05-IMPLANTACAO` | Verificada; não comprovada | No fonte atual, corresponde a BE05-IMPLANTACAO: incorporação do hot patch em imagem/commit. A transcrição TCC1 foi consultada e não comprova essa implantação posterior; aviso mantido. A operação local/RTC, tratada em outro contexto, foi atualizada com os retestes disponíveis. |
| 8 | `BE03-SEGURANCA` | Retirada por decisão de escopo | No fonte atual, corresponde a BE03-SEGURANCA. Aviso removido conforme pedido; limitações de segurança permanecem na narrativa. Não houve rotação de chaves ou alteração de serviços. |
| 9 | `APP01` | Complementada; parcialmente aberta | Duas capturas reais inseridas: formato inválido de e-mail e login recusado. Restam versão publicada, sessão válida e expiração; não se presume auditoria integral de autorização. |
| 10 | `APP04` | Encerrada por confirmação | APP04 retirado conforme relato de resolução. Contagens históricas preservadas, sem criar um novo resultado de suíte. |
| 11 | `VIS02` | Aguardando Vineco | Capturas finais do algoritmo de visão solicitadas; aviso VIS02 mantido. |
| 12 | `VIS01` | Retirada por decisão de apresentação | VIS01 removido conforme decisão de incluir códigos no apêndice. Não foram fabricados códigos-fonte nem afirmada sua inclusão integral: os arquivos das implementações não foram fornecidos nesta revisão. |
| 13 | `VIS05` | Aguardando Vineco | Avaliação independente da visão, sequências rotuladas e métricas ainda não fornecidas; VIS05 mantido. |
| 14 | `AG01` | Encerrada por confirmação | AG01 retirado conforme informação de que já foi feito. Registros antigos de versão/relay tratados como históricos, sem inventar versão atual ou reteste novo. |
| 15 | `AG03` | Aguardando Thi | Compatibilidade do manual, voz ponta a ponta e limpeza: AG03 mantido. |
| 16 | `TST01` | Aguardando retorno | TST01 mantido para protocolo final, instrumentos, condições de parada e aprovação dos critérios. |
| 17 | `RES01` | Atualizada nesta revisão | Caixa branca/caixa preta separados de simulação/hardware e contagem física; dados de 29/11 efetivamente incluídos em resultados; RES01 removido. |
| 18 | `DIS01` | Atualizada nesta revisão | Discussão revisada para rede, contagem física, correções por versão, leitura estática de 5 V, contraste, fabricação e limitações; DIS01 removido. |
| 19 | `CON01` | Atualizada nesta revisão | Coerência revista em metodologia, fabricação, embarcados, resultados, discussão, conclusão, resumo e abstract; CON01 removido. PDF visual não verificado. |
| 20 | `TST05` | Atualizada nesta revisão | Matriz com os 25 requisitos originais e casos T01--T25, evidência, situação e limite; CSV incluído. TST05 removido como tarefa editorial, sem declarar aceite da orientação. |
| 21 | `BOM01` | Aguardando Toca | Inventário instalado e quantidades reais continuam abertos. Quantidades da aquisição não foram convertidas em uso físico; BOM01 mantido. |
| 22 | `AP-V75` | Atualizada nesta revisão | PLA confirmado na lista e no relato; texto mecânico e apresentação das pranchas V75 corrigidos. AP-V75 removido. Parâmetros, tolerâncias e consumo não foram presumidos. |

## Alterações efetivas nos fontes

- Acrescentados notebook, multímetro, escala de tensão contínua e leitura de 5 V no driver com o motor parado. Corrente em ampères permaneceu explicitamente sem medição registrada.
- Descritos os scripts Python de acompanhamento de quedas/reconexão, o papel branco no teste funcional do sensor e a contagem manual no coletor.
- Registrado o ajuste de contraste com fita isolante preta, sem criar um percentual de acurácia.
- Confirmados PLA, processo de impressão 3D e as duas impressoras informadas. “Bambu Lab 1” não foi transformada por suposição em “Bambu Lab A1”. O nome Creality K1C foi normalizado. Não é necessário obter ficha genérica da impressora para registrar esses fatos; seus parâmetros efetivos de fabricação não foram recuperados e não foram inventados.
- Confirmadas na lista de aquisição cinco bobinas de PLA branco de 1 kg e uma fonte especificada em 5 V/10 A. Quantidades de compra não são consumo real nem inventário instalado.
- Integrado o documento Software e Firmware: runtime 0.9.8, INT-01 0.3.1, SUB-01 0.6.1, linguagens, versões e manutenção. A gravação USB inicial de uma ESP32 foi distinguida da atualização I²C e da possibilidade ainda não ensaiada de pendrive pela porta traseira da central.
- Inseridas as duas capturas recebidas em figuras distintas, com legendas de validação de e-mail e login recusado. Não foram rebatizadas como prova de todos os acessos proibidos ou expiração de sessão.
- Incluído efetivamente `15b_reteste_rede_20261129.tex` na cadeia de resultados. O arquivo existia na base, mas não era chamado por `main.tex` nem por outro fonte ativo.
- Atualizadas discussão, conclusão, resumo e abstract: os ensaios sem rede não são mais descritos como inteiramente ausentes. As cinco doses finais da 0.9.6, incluindo três sem rede, permanecem separadas das versões anteriores e dos dois testes de silo vazio.
- Distintos testes de caixa branca/preta, simulação, comunicação física, contagem física e protocolos propostos. Reinício de software não foi reclassificado como retirada da tomada.
- Substituída a matriz desatualizada por 25 linhas, com os identificadores originais RF01–RF12, RNF01–RNF08 e os cinco complementares. Acrescentados casos T01–T25 e CSV de consulta.
- Inserida a correção de diagramação da folha de aprovação solicitada anteriormente: título em caixa alta, disposição dos blocos e banca sem cargos/instituições repetidos. Nomes, orientador, examinadores e data de 02/12/2026 preservados conforme os dados fornecidos. A página não declara nem substitui a formalização institucional.

## O que a consulta à apresentação de TCC1 resolveu

A transcrição descreve concepção de persistência local e sincronização, mas não documenta um commit ou imagem que incorpore o hot patch posterior. Não foi utilizada para declarar a pendência de implantação encerrada. Ela também não comprova comissionamento atual de RTC com bateria. Os resultados de operação sem rede foram atualizados com o reteste efetivo de 29/11, não com uma intenção anunciada na apresentação.

## Pendências fora das 22

Agradecimentos (PRE-AGR) e decisão de epígrafe (PRE-EPI) continuam visíveis. O lembrete genérico PRE-APROV foi substituído pela folha diagramada, mantendo no guia a necessidade de formalização institucional. Assim, restam **12 avisos ativos**: dez técnicos e dois pré-textuais.

## Conferência final

A verificação estática final passou sem erros: 48 arquivos TeX ativos, 68 recursos referenciados, 153 rótulos, 68 chaves bibliográficas distintas, 12 avisos ativos e 25 linhas de requisitos. Os dois inventários foram confrontados com os avisos efetivos, incluindo seus textos.

A auditoria foi ajustada para não confundir parâmetros de macros, como `#1`, com nomes de arquivos ou chaves de referências. A entrada `MEDACUBE_IMAGEM`, existente no arquivo auxiliar de fontes de imagens, foi incorporada à bibliografia efetivamente carregada, sem carregar entradas duplicadas. Nas menções narrativas ao IBGE, a citação foi ajustada para apresentar somente o ano junto do nome já escrito.

A conferência não é compilação nem validação visual. O manifesto SHA-256 e a integridade do ZIP são verificados separadamente no fechamento do pacote.

## Conteúdo e limites do ZIP

O pacote reúne todos os fontes e recursos efetivamente utilizados pela entrada `main.tex`, mais documentos, dados e históricos recuperados. Não é espelho bit a bit do GitHub: não inclui o `main.pdf` compilado antigo nem a imagem histórica não utilizada `Figuras/Artigo/arquitetura_artigo.png`, cujo download foi bloqueado por limite de tamanho. Nenhuma figura ativa depende desse recurso.

Não foi produzido PDF novo: não há motor TeX disponível no ambiente. As verificações desta entrega são estáticas; não certificam paginação, quebras, diagramação renderizada, saída BibTeX ou aceite da orientação. O relatório automático informa exatamente o que foi conferido.

Os códigos das implementações não foram criados nem alegados como anexados. Sua inclusão nos apêndices permanece como decisão editorial registrada pela autora, para quando os arquivos integrais forem incorporados.
