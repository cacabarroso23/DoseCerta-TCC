# DoseCerta — status e guia das próximas versões

Versão: README-01 | Atualização: 29/11/2026 | Entrada do LaTeX: `main.tex`

Esta é uma cópia de revisão. O projeto não foi compilado nesta atualização, conforme solicitado; não há PDF novo validado nesta entrega. Este README inicia o controle de versões por status e deve ser atualizado em toda nova entrega. Os pacotes anteriores não receberam retrospectivamente este controle.

## Situação rápida

* Fundamentação teórica — Pronto (texto).
* Introdução e objetivos — Pronto (texto).
* Soluções existentes — Pronto (texto); conferir origem e reprodução das imagens.
* Metodologia e desenvolvimento — Pronto (texto); faltam conferências técnicas indicadas em vermelho.
* Resultados e discussão — Pronto (texto); conferência final das evidências pendente.
* Conclusão, resumo e abstract — Pronto (texto); conferir coerência após fechar os resultados.
* Agradecimentos — Pendente. Falta a equipe redigir e aprovar o texto.
* Folha de aprovação — Pendente. Falta o documento oficial.
* Epígrafe — Pendente de decisão. É opcional.
* Citações — Redação revisada nos fontes; conferência no PDF pendente.
* Compilação e revisão visual — Não verificadas nesta entrega.

## O que cada status significa

| Status | Significado |
|---|---|
| Pronto (texto) | A redação está presente nos fontes. Não significa aprovação da orientação, validação do protótipo ou conferência visual do PDF. |
| Em revisão | O conteúdo existe, mas ainda requer correção ou conferência específica. |
| Pendente | Falta texto, documento, decisão ou evidência. A ação não deve ser marcada como concluída por suposição. |
| Não verificado | A verificação não foi executada. Não equivale a aprovado. |

## Status por parte do trabalho

| Parte | Status nesta versão | O que falta / onde editar |
|---|---|---|
| Capa e folha de rosto | Pronto (fonte) | Conferir dados e apresentação após compilar. Metadados em `FEI-pre-textual.tex`; montagem em `main.tex`. |
| Folha de aprovação | Pendente | Incluir documento institucional e dados oficiais da defesa. `PreTextual/folhadeaprovacao.tex`; PRE-APROV. |
| Dedicatória | Pronto (texto) | Texto inserido. `PreTextual/dedicatoria.tex`. |
| Agradecimentos | Pendente | Falta escrever e aprovar o texto. `PreTextual/agradecimentos.tex`; PRE-AGR. |
| Epígrafe | Pendente de decisão | Escolher texto e fonte ou decidir não usar o elemento opcional. `PreTextual/epigrafe.tex`; PRE-EPI. |
| Resumo e abstract | Pronto (texto) | Conferir coerência com os resultados finais. `PreTextual/resumo.tex` e `abstract.tex`. |
| Listas e sumário | Não verificado no PDF | Dependem da compilação e de suas passagens auxiliares. Não editar arquivos gerados manualmente. |
| Introdução e objetivos | Pronto (texto) | `Capitulos/01_introducao.tex`. Citação do IBGE integrada à frase. |
| Fundamentação teórica | Pronto (texto) | Entrada: `Capitulos/02_base_teorica.tex`; inclui problemática, estado da arte, armazenamento, fundamentos técnicos e diretrizes. |
| Soluções existentes e imagens | Pronto (texto); em revisão documental | Conferir origem e condições de reprodução das imagens. `Capitulos/03_estado_da_arte.tex`; IMG-FONTES. |
| Armazenamento de medicamentos | Pronto (texto); validação pendente | Teoria em `02d_armazenamento.tex`, proposta em `07a_proposta_armazenamento.tex` e continuidade em `17a_validacao_armazenamento.tex`. Não há estabilidade do silo demonstrada. |
| Metodologia | Pronto (texto); em revisão | Conferir responsáveis/registros dos ensaios, versões e declaração de uso de IA. `Capitulos/04_metodologia.tex`; MET01-ACEITE, MET02-VERSOES, MET03-IA. |
| Requisitos e arquitetura | Pronto (texto); em revisão | Conferir critérios de aceite e diagramas da configuração apresentada. `05_requisitos.tex` e `06_arquitetura.tex`; REQ02, ARQ01. |
| Projeto mecânico | Pronto (texto); em revisão | Conferir dimensões fabricadas, materiais e parâmetros reais. `07_projeto_mecanico.tex`; MEC03, MEC04. |
| Projeto eletrônico | Pronto (texto); em revisão | Conferir fiação, proteções e medições da montagem. `08_projeto_eletronico.tex`; ELE02, ELE01. |
| Firmware e embarcados | Pronto (texto); em revisão | Conferir versões gravadas e evidências físicas. `09_embarcados.tex`; EMB01. |
| Central, backend e dados | Pronto (texto); em revisão | Conferir agenda/RTC, implantação reproduzível e tratamento das credenciais. `10_backend.tex` e `10b_dados_rastreabilidade.tex`; BE02-AGENDA, BE05-IMPLANTACAO, BE03-SEGURANCA. |
| Aplicativo Care | Pronto (texto); em revisão | Conferir versão publicada, fluxos autenticados, falhas e retestes. `11_aplicativo.tex`; APP01, APP04. |
| Visão computacional | Pronto (texto); avaliação quantitativa pendente | Conferir implantação e capturas reais; não inventar métricas da versão final. `12_visao_computacional.tex`; VIS02, VIS01, VIS05. |
| Agente de IA | Pronto (texto); em revisão | Conferir integração efetiva, horário, relay, manual e voz ponta a ponta. `13_agente_ia.tex`; AG01, AG03. |
| Testes | Pronto (texto); em revisão | Conferir protocolo e critérios com a orientação; campanha proposta não é campanha realizada. `14_testes.tex`; TST01. |
| Resultados e discussão | Pronto (texto); em revisão | Conferir evidências e interpretação final sem alterar denominadores nem somar rodadas sobrepostas. `15_resultados.tex`, `16_discussao.tex` e atualização `18_atualizacoes_demo.tex`; RES01, DIS01. |
| Conclusão | Pronto (texto); em revisão | Conferir correspondência entre objetivos, resultados, resumo e conclusão. `17_conclusao.tex`; CON01. |
| Referências e citações | Em revisão final | Chamadas integradas à redação e chaves checadas estaticamente. Falta conferir a saída BibTeX e o PDF; a checagem não certifica integralmente os metadados de cada fonte. `FEI-bib/dosecerta-referencias.bib` e `referencias.tex`. |
| Apêndices e anexo | Pronto (texto/documentos); em revisão | Conferir matriz de evidências, lista instalada e desenhos de fabricação. `PosTextual/`; TST05, BOM01, AP-V75. |
| PDF final e aceite para depósito | Pendente | Compilar, inspecionar as páginas e obter aprovação. Não existe aceite implícito nesta entrega. |

Os nomes de capítulos sem prefixo de pasta nesta tabela ficam em `Capitulos/`. Permanecem 31 avisos de revisão com identificadores próprios; a relação está em `REVISAO/avisos_revisao_restaurados.json`. A página inicial apenas repete o alerta de agradecimentos para facilitar sua localização; não encerra nem substitui PRE-AGR.

## Onde estão as pastas

| Pasta | Conteúdo e uso |
|---|---|
| `Capitulos/` | Corpo do TCC. Alguns arquivos organizam outros por `\input`; não são capítulos duplicados. A ordem efetiva parte de `main.tex`. |
| `PreTextual/` | Avisos iniciais da revisão, aprovação, dedicatória, agradecimentos, epígrafe, resumo, abstract, siglas e símbolos. |
| `PosTextual/` | Apêndices autorais, detalhamento elétrico, desenhos V75 e anexo de documentação externa. |
| `FEI-bib/` | Base bibliográfica `.bib`. Corrigir autoria, título, ano, DOI, URL e acesso aqui, não em `.bbl` gerado. |
| `classe/` | Classe e estilos institucionais FEI/USPSC, incluindo o estilo bibliográfico `.bst`. Não trocar para corrigir apenas uma frase. |
| `Figuras/` | Imagens usadas ou preservadas no projeto. O uso efetivo é determinado por `\includegraphics` nos fontes. |
| `Figuras/SharePoint/` | Diagramas e imagens de apoio técnico incorporados à monografia. |
| `Figuras/App/` | Capturas do aplicativo Care. |
| `Figuras/Validacao20261126/` | Fotografias e gráficos da documentação de validação. |
| `Figuras/SolucoesExistentes/` | Imagens das soluções comerciais e materiais históricos dessa revisão. |
| `Dados/` | Evidências e registros de apoio aos resultados. Não alterar dados para fazer uma conclusão parecer aprovada. |
| `Documentacao/` | Documentos técnicos autorais, como ficha e desenhos V75. |
| `REVISAO/` | Auditorias, inventário de pendências, registros de alterações e históricos. Relatórios antigos descrevem versões antigas, não o status atual. |
| `REVISAO/fontes_armazenamento/` | Materiais originais de apoio à discussão do armazenamento. |
| `REVISAO/fontes_visao/` | Material de apoio à revisão da visão computacional. |

## Arquivos principais da raiz

* `main.tex`: arquivo principal. Definir como documento principal no Overleaf.
* `FEI-pre-textual.tex`: autores, título, instituição, orientador e demais metadados.
* `pendencias_dosecerta.tex`: apresentação dos avisos vermelhos; não desativar enquanto houver pendências abertas.
* `dosecerta_estrutura_capitulos.tex`: ajustes de hierarquia dos títulos da estrutura integrada.
* `referencias.tex`: inclusão da bibliografia.
* `.latexmkrc` e `compilar.sh`: configuração e rotina de compilação; não executadas nesta atualização.
* `verificar_fontes.py`: integridade estática de inclusões, figuras, rótulos, chaves e avisos.
* `auditar_citacoes.py`: integridade bibliográfica e regressões do padrão editorial de chamadas.
* `testar_revisao.py`: testes de regressão das citações, dos avisos e deste README.
* `verificar_compilacao.py`: verificações posteriores à compilação; não substituem leitura visual.
* `MANIFESTO_SHA256.json`: hashes dos arquivos do pacote, exceto do próprio manifesto.
* `00_LEIA_PRIMEIRO.txt`: orientações históricas. Para o status atual, prevalece este README.

## Citações: padrão editorial a manter

Quando o autor institucional já estiver escrito, usar somente o ano após seu nome:

```latex
Segundo o Instituto Brasileiro de Geografia e Estatística \citeyearpar{IBGE2023}, o Censo Demográfico registrou ...
```

Saída pretendida: “Segundo o Instituto Brasileiro de Geografia e Estatística (2023), o Censo Demográfico registrou …”. Não acrescentar outra chamada que repita o autor ou sua sigla depois do nome completo.

Para autores de artigos, integrar a chamada à oração:

```latex
A revisão de \citeonline{MIRA2015} encontrou ...
```

* Não deixar uma chamada isolada depois do ponto entre duas frases.
* Não substituir uma chamada solta por outra chamada igualmente solta; reescrever a oração para identificar quem sustenta a informação.
* Nas tabelas, identificar expressamente a fonte na célula ou em nota de fonte.
* Separar os achados da fonte das limitações e propostas próprias do DoseCerta.
* Paráfrases não devem ganhar aspas como se fossem transcrições. Não inventar transcrições nem páginas.
* Manter cada chave ligada à entrada correta na bibliografia. Checagem sintática não prova correção de todos os metadados nem adequação científica de cada afirmação.

A integração narrativa é a escolha editorial deste projeto; isso não significa que toda citação parentética seja proibida pela ABNT.

## Pendências vermelhas: não ocultar

A pendência de agradecimentos aparece em dois lugares da cópia de revisão:

1. Na página “Pendências da cópia de revisão”, logo após a folha de rosto.
2. Na página “Agradecimentos”, com o identificador PRE-AGR e o texto “FALTAM OS AGRADECIMENTOS.”.

O aviso usa a cor `DCPendente`, definida em `main.tex` como RGB 180,0,0. Os avisos foram mantidos e passam a usar tamanho normal. Sem compilar, sua posição final e aparência ainda não foram verificadas no PDF.

Manter cada aviso até atender a ação ou registrar uma decisão explícita de escopo. “Não há dados” deve continuar sendo uma limitação declarada; não pode virar um resultado inventado. A página de resumo de pendências é exclusiva da cópia de revisão e só deve ser removida no fechamento editorial autorizado.

## Próximas versões — atualização obrigatória do README

A cada nova entrega:

1. Atualizar versão e data no topo deste arquivo.
2. Atualizar a “Situação rápida” e a tabela por parte, mesmo que a mudança seja “sem alteração”.
3. Para cada parte alterada, registrar o que foi feito, o que falta e o arquivo correspondente. Não marcar “Pronto” apenas porque uma checagem passou.
4. Acrescentar uma entrada no histórico abaixo, mantendo as anteriores. Registrar também pendências encerradas e a evidência ou decisão que permitiu encerrá-las.
5. Se incluir ou retirar avisos, atualizar `REVISAO/avisos_revisao_restaurados.json` em conjunto com os fontes. Nunca apagar PRE-AGR sem incluir os agradecimentos aprovados ou registrar uma decisão explícita da equipe.
6. Executar as três verificações estáticas abaixo; registrar falhas e limites. Compilar somente quando autorizado.
7. Após compilação autorizada, inspecionar citações, bibliografia, avisos vermelhos, figuras, tabelas, sumário e paginação. Só então registrar “PDF conferido”.
8. Atualizar o manifesto SHA-256 e montar um novo ZIP completo. O README atualizado deve estar na raiz do pacote.

Esse procedimento é uma regra de manutenção para quem preparar cada versão; este arquivo não se atualiza sozinho.

### Verificações sem compilar

```sh
python3 verificar_fontes.py
python3 auditar_citacoes.py
python3 testar_revisao.py
```

Relatórios atuais: `REVISAO/checagem_estatica.json`, `REVISAO/auditoria_citacoes_abnt.json` e `REVISAO/verificacao_README01.json`. Registros e saídas de compilações antigas em `REVISAO/` não comprovam compilação desta versão.

## Histórico

### README-01 — 29/11/2026

* Criado este README com status por parte, pendências, mapa das pastas e procedimento de atualização.
* Reformulada a integração das citações na redação. O IBGE passou a aparecer com o nome na frase e somente o ano entre parênteses, sem duplicação.
* Substituídas chamadas parentéticas remanescentes por atribuições narrativas ou indicação explícita de fonte nas tabelas.
* Mantidos os 31 avisos existentes. Reforçado PRE-AGR e acrescentado um alerta inicial de agradecimentos pendentes, sem encerrar a pendência.
* Aumentado o tamanho dos avisos vermelhos para o tamanho normal do texto.
* Acrescentados testes de regressão contra autor institucional duplicado, chamada solta e desaparecimento dos alertas de agradecimentos.
* Mantidos dados, documentação técnica e imagens; não foram criados resultados experimentais ou páginas de citações.
* Limites: sem compilação LaTeX/BibTeX, sem PDF novo e sem inspeção visual de paginação. O fechamento bibliográfico e o aceite da orientação continuam pendentes.
