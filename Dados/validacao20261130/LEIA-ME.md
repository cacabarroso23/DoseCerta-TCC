# Insumos de validação: complemento de 29/11/2026

Este pacote complementa o de 26/11 (`DoseCerta_Insumos_validacao_2026-11-26.zip`) com os ensaios de 27 a 29/11, separados em caixa branca e caixa preta, como no slide de validação da defesa.

**Comece por `RETESTE_E_EFICACIA_2026-11-29.pdf`.** Ele traz:

- a matriz de testes de caixa branca e caixa preta (feito, parcial, pendente, com outro integrante);
- a eficácia de cada etapa;
- os defeitos que os ensaios revelaram e as correções;
- o reteste final;
- um texto sugerido para a monografia (seção 9).

**Situação dos itens 19 a 26 da matriz:**

- **19 a 22:** feitos em 29/11 à noite:
  - amostra na versão final 0.9.8: 9 de 9 doses, 15 comprimidos;
  - lotes de 2 e 3: 4 de 4;
  - botão Parar;
  - falta de energia física.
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

## Resultado final (29/11/2026, runtime 0.9.8)

- **Versão final (0.9.8):** 9 de 9 doses pela agenda corretas, com 15 comprimidos.
  - Lotes de 1, 2 e 3 comprimidos; 3 doses sem rede, uma com o Wi-Fi desligado de verdade.
  - Contagem humana do copo: 19 (4 da amostra 2 + 15 da amostra 3), igual ao sensor do disco.
- **Todas as doses com comprimido depois das correções (0.9.6 a 0.9.8):** 18 de 22. As 4 falhas foram seguras, sem comprimido a mais:
  - 2 com o disco parado depois de o aparelho ser manuseado (limitação de hardware: sem sensor de rotação);
  - 2 recusas por bolso vazio lido logo abaixo da faixa de furo (corrigido na 0.9.8).
- **Eficácia por versão:** 25% (0.9.4), 50% (0.9.5) e 100% na versão final (0.9.8).
- **Doses sem rede:** 16 de 16 começaram sozinhas no horário e enviaram o resultado na volta.
- **Nenhuma dose com mais comprimidos que o pedido.**
- **Botão Parar no meio da dose:** parou em 4 s; nada saiu.
- **Falta de energia física:**
  - boot em 37 s, relógio em cerca de 40 s, de volta ao servidor em 33 s;
  - nada perdido.
- **Bluetooth:** fecha 2 min 17 s depois da volta da rede (antes, até 8 min).
- **Relógio sem comprovação:** o comando de LED é recusado com o código certo e volta a ser aceito depois.

## Números principais de 27 a 29/11

- **Caixa branca:**
  - runtime 0.9.4 com 844 testes, 0.9.5 com 861, 0.9.6 com 873, 0.9.7 com 875 e 0.9.8 com 878; só falha o antigo `test_can_hardware`;
  - API com 308 testes; só falham os 2 módulos que exigem `pytest`;
  - mutações apanhadas pelos testes novos;
  - 4 revisões independentes sem bloqueio.
- **Rede:** 22 quedas medidas, de 1 a 30 min, mais as repetições no 0.9.4 e as doses do reteste. Em todas, o aparelho percebeu a queda em cerca de 9 s, voltou sozinho e não perdeu nada.
- **Bloco C (noite):** 288 leituras, de 51,5 a 65,0 °C, sem subtensão, sem reinício das placas e sem erro no barramento I²C.

## Limites

Estão no PDF do reteste, seção 7:

- amostra de bancada (9 doses na versão final, 22 depois das correções);
- troca de rede e recadastramento seguem para o roteiro presencial;
- sem sensor de rotação;
- a confirmação de tomada é humana;
- o relógio depende do NTP sem RTC com bateria;
- a liberação de dose incerta ainda não tem botão no app.
