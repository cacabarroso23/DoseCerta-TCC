# Insumos de validação: complemento de 29/11/2026

Este pacote complementa o de 26/11 (`DoseCerta_Insumos_validacao_2026-11-26.zip`) com os ensaios de 27 a 29/11, separados em caixa branca e caixa preta, como no slide de validação da defesa.

**Comece por `RETESTE_E_EFICACIA_2026-11-29.pdf`.** Ele traz:

- a matriz de testes de caixa branca e caixa preta (feito, parcial, pendente, com outro integrante);
- a eficácia de cada etapa;
- os defeitos que os ensaios revelaram e as correções;
- o reteste final;
- um texto sugerido para a monografia (seção 9).

**Situação dos itens 19 a 26 da matriz:**

- **19 a 22** (amostra maior, lotes de 2 e 3, botão Parar, falta de energia física): a rodada já está montada e roda assim que houver comprimidos impressos; o PDF será refeito com o resultado.
- **24** (visão com pessoa): entregue pelo Vinícius.
- **23, 25 e 26:** pendências e trabalhos futuros.

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| `RETESTE_E_EFICACIA_2026-11-29.pdf` | Eficácia por etapa e versão, todas as 13 doses pela agenda, defeitos e correções, Bluetooth e relógio, caixa branca das correções, o que não foi validado e o que falta para uma solução completa |
| `matriz_testes_caixa_branca_preta.csv` | A matriz da seção 1 do PDF (`;`, UTF-8): 26 testes de caixa branca e caixa preta, situação, evidência e como fechar ou quem é o responsável |
| `eficacia_doses_28-29_11.csv` | Uma linha por dose (`;`, UTF-8): etapa, versão, rede, leitura do bolso, resultado do disco, chegada ao servidor, comprimidos que saíram e se o resultado foi o correto |
| `RESULTADOS_ENSAIOS_CAIXA_BRANCA_E_PRETA.pdf` | Resumo de 27 a 29/11 em 5 páginas (antes do reteste) |
| `testes_caixa_branca_27-29_11.csv` | Rodadas de testes automatizados e revisões, com as mesmas colunas de `testes_software_por_rodada.csv` de 26/11 |
| `ensaios_caixa_preta_27-29_11.csv` | Uma linha por ensaio (ou grupo de repetições), com bloco do plano, condição, métrica, resultado, situação e fonte |
| `ENSAIO_PERDA_DE_REDE.pdf` | Relatório completo do ensaio de rede (22 páginas): quedas de 27/11, Wi-Fi real, relógio, correções, noite de 29/11, repetições e bloco C |
| `gerar_insumos.py`, `gerar_reteste.py` | Refazem os PDFs e os CSVs a partir dos dados brutos (pasta `Ensaio_perda_de_rede_2026-11-27`); precisam do Edge |

## Resultado final (reteste de 29/11, runtime 0.9.6)

- **Dispensação pela agenda, rodada final:** 5 de 5 corretas, 3 delas sem rede (servidor fora e Wi-Fi desligado de verdade). Contagem humana do copo: 5, igual ao sensor do disco.
- **Eficácia por etapa:** 25% na noite (0.9.4), 50% no reteste 1 (0.9.5) e 100% na rodada final (0.9.6). Cada falha virou uma correção, testada e verificada no aparelho.
- **Doses sem rede:** 10 de 10 começaram sozinhas no horário, e 10 de 10 resultados chegaram ao servidor na volta.
- **Silo vazio sem rede:** 2 de 2 reconhecidos (o disco percorre os bolsos e não solta nada).
- **Nenhuma dose com mais comprimidos que o pedido.**
- **Bluetooth:** fecha 2 min 17 s depois da volta da rede (antes, até 8 min).
- **Relógio sem comprovação:** o comando de LED é recusado com o código certo e volta a ser aceito depois da sincronização.

## Números principais de 27 a 29/11

- **Caixa branca:**
  - runtime 0.9.4 com 844 testes, 0.9.5 com 861 e 0.9.6 com 873; só falha o antigo `test_can_hardware`;
  - API com 308 testes; só falham os 2 módulos que exigem `pytest`;
  - mutações apanhadas pelos testes novos;
  - 4 revisões independentes sem bloqueio.
- **Rede:** 22 quedas medidas, de 1 a 30 min, mais as repetições no 0.9.4 e as doses do reteste. Em todas, o aparelho percebeu a queda em cerca de 9 s, voltou sozinho e não perdeu nada.
- **Bloco C (noite):** 288 leituras, de 51,5 a 65,0 °C, sem subtensão, sem reinício das placas e sem erro no barramento I²C.

## Limites

Estão no PDF do reteste, seção 6:

- amostra pequena (13 doses pela agenda);
- falta de energia física, troca de rede e recadastramento seguem para o roteiro presencial;
- lotes de 2 e 3 comprimidos não foram repetidos depois das correções;
- a confirmação de tomada é humana;
- o relógio depende do NTP sem RTC com bateria;
- a liberação de dose incerta ainda não tem botão no app.
