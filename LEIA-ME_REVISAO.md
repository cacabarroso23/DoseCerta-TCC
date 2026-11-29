# DoseCerta — correções verificadas e limpeza proposta

**Data:** 29/11/2026. **Situação:** pacote parcial, não é o projeto completo nem o PDF final. Nada foi alterado no SharePoint ou no GitHub; nada foi apagado.

## O que foi preparado

- Oito capítulos revisados, com origem conferida por hash contra os arquivos da pasta consultada: introdução, fundamentação, estado da arte, metodologia, requisitos, projeto mecânico, backend e testes.
- Nove fórmulas destacadas em ambientes `equation`, com rótulos e definição das variáveis: cinco da fundamentação e quatro métricas de avaliação. A seção 1.6 do guia FEI 2025 recomenda destaque e, quando necessário, numeração arábica entre parênteses à direita. Ainda falta conferir o resultado renderizado pela classe efetivamente usada.
- Remoção, nos capítulos revisados, dos avisos editoriais MET01-ACEITE, MET02-VERSOES, MET03-IA, REQ02 e BE03-SEGURANCA. A retirada do aviso não certifica procedimentos não comprovados. A discussão técnica de limitações e segurança foi preservada.
- REQ02 foi tratado distinguindo metas de engenharia, parâmetros implementados e desempenho medido. Não foi inventada aprovação da orientação, amostragem ou aceite final.
- O aviso genérico BE02-AGENDA foi substituído por texto apoiado nos ensaios de rede disponíveis.
- Quatro entradas bibliográficas para as páginas de Pivotell, Hero, MedaCube e NCATS/AiCure fornecidas pela autora. Elas devem substituir chaves existentes, não ser carregadas em duplicidade. Páginas sem data editorial identificada não receberam artificialmente o ano do acesso.
- Ajuste da menção ao estudo de Ramos para identificar a publicação na narrativa.
- Trinta e cinco fotos do protótipo padronizadas em quadros de 1200 × 900 pixels, sem distorcer proporções, com redução de fundo quando viável e centralização. Oito originais foram identificados por hash como fotos já usadas em `Figuras/Validacao20261126/`; suas substituições conservam os nomes. Detalhes internos foram preservados quando necessários para documentar componentes.

**Não foi possível afirmar que todas as imagens do projeto foram tratadas.** Fotos não recuperadas e as quatro imagens comerciais originais não foram recortadas. Diagramas, gráficos, capturas de tela e desenhos técnicos não devem ser cortados indiscriminadamente: podem perder rótulos, cotas ou evidências.

## Reteste: denominadores resolvidos

O relatório completo e o CSV permitem separar três resultados diferentes:

| Grupo | Resultado | Interpretação |
|---|---|---|
| Rodada final P1–P5, runtime 0.9.6 | 5/5 corretas; 3 sem rede | Dispensação com comprimido e conferência humana |
| V1–V2, runtime 0.9.6 | 2/2 corretos | Reconhecimento de silo vazio, sem dispensar |
| Tentativas agendadas sem rede, ao longo das versões | 10/10 iniciadas e 10/10 sincronizadas | Continuidade da agenda e entrega dos registros; não significa 10 doses fisicamente corretas |

O aparente 7/7 na versão 0.9.6 resulta de somar os cinco casos com comprimido aos dois casos de silo vazio. Não é uma taxa de sete doses entregues.

O texto complementar está em `Capitulos/15b_reteste_rede_20261129.tex`. Os documentos e CSVs estão em `Dados/validacao20261129/`. O complemento ainda não foi integrado ao capítulo ATUAL no SharePoint.

### O que realmente ainda falta

Segundo o relatório de 29/11: ampliar a amostra, repetir lotes de duas e três unidades após as correções, testar parada durante a dose, falta física de energia, troca de rede/rede desconhecida/recadastramento e ensaio prolongado. A visão não comprova ingestão; permanece necessário distinguir saída de comprimido e tomada pelo paciente. O relógio depende de NTP: presença física de um módulo RTC não comprova funcionamento com bateria nem recuperação após falta de energia sem internet.

Não há comprovação suficiente neste pacote para declarar rotação das credenciais concluída. A revisão não executou rotação, alteração de permissões ou restauração. O aviso editorial BE03 foi retirado, mas não foi substituído por uma alegação de segurança validada.

## Limites de versão e integração

A leitura de alguns arquivos veio incompleta ou divergente do hash da pasta. Em especial, **não usar os arquivos locais recuperados de `12_visao_computacional.tex`, `15_resultados.tex`, `16_discussao.tex` e `17_conclusao.tex` como substitutos da versão atual**. Eles não estão incluídos como capítulos corrigidos neste pacote.

Não foi possível concluir a comparação de commits, branches e alterações locais com o GitHub. Portanto, “mais recente” aqui significa os oito arquivos conferidos contra a pasta consultada e as evidências de 29/11, não uma certificação de que todo o repositório está atualizado.

## Como aplicar sem perder arquivos novos

1. Baixar a pasta ATUAL completa que contém `main.tex` para o computador e extrair este pacote separadamente.
2. Na pasta deste pacote, executar primeiro apenas a verificação, ajustando os caminhos:

```bash
python aplicar_em_copia.py --origem "/caminho/projeto-atual" --destino "/caminho/projeto-revisado"
```

3. Somente se a base for reconhecida, criar a nova cópia:

```bash
python aplicar_em_copia.py --origem "/caminho/projeto-atual" --destino "/caminho/projeto-revisado" --aplicar
```

O programa bloqueia capítulos diferentes da base conferida, preserva a origem e exige um destino novo. Atualiza as quatro referências na bibliografia ativa esperada, copia as fotos e evidências e acrescenta o complemento ao capítulo de resultados fornecido pela cópia atual. Não usa o capítulo incompleto recuperado. Não copia `.git` para a cópia de entrega, mas não o remove da origem. Exige revisão manual se a bibliografia ativa for outra.

**Importante:** acrescentar o complemento não atualiza automaticamente todas as afirmações antigas de resultados, discussão e conclusão. É necessário harmonizar esses capítulos antes da entrega e remover somente avisos que a evidência realmente tenha resolvido. O programa não declara resolvidos avisos restantes, como RES03.

## Arquivos candidatos à remoção

A lista com nomes, tamanhos, condições e localização está em `REVISAO/candidatos_limpeza.csv`.

### Auxiliares regeneráveis — limpar depois de testar a recompilação

`main.aux`, `main.blg`, `main.fdb_latexmk`, `main.fls`, `main.idx`, `main.ilg`, `main.ind`, `main.lof`, `main.log`, `main.loq`, `main.lot` e `main.toc`, quando presentes. Não confundir `.blg` com `.bbl`: o segundo pode ser necessário numa entrega sem execução do BibTeX.

### Backups — comparar antes

Os arquivos `main.bbl.backup-20261129-*` e `main.pdf.backup-20261129-*` são candidatos a sair da pasta de trabalho depois de comparar o conteúdo e guardar a versão de entrega. A data ou o sufixo “backup” não demonstram que um arquivo não contém uma correção exclusiva. O histórico do GitHub só protege o que foi efetivamente commitado e enviado.

### Pastas `.git` — não apagar do repositório de trabalho

Foram observadas pastas `.git` na estrutura sincronizada, inclusive aninhamento. Elas podem ser excluídas de uma **cópia de entrega** após verificar que todas as alterações, branches e tags necessários estão recuperáveis no remoto. Não remover do repositório de trabalho por ser “antigo”; isso perde o histórico local e a conexão de trabalho. Esta comparação ainda não foi concluída.

### Manter por enquanto

Fontes `.tex` e `.bib`, classes e estilos, imagens referenciadas, desenhos/CAD ativos, dados e relatórios dos ensaios, evidências de 26 e 29/11 e o PDF da entrega. A versão de 29/11 complementa a de 26/11: não a torna descartável. Sem grafo completo de dependências e comparação de histórico, não há base segura para uma lista definitiva de arquivos antigos a apagar.

## Verificações realizadas

- Hashes de origem e saída dos oito capítulos; teste de bloqueio de versão divergente.
- Quatro chaves bibliográficas sem duplicação no arquivo proposto; preservação de entrada não alterada em teste de integração.
- Remoção balanceada dos avisos especificados e preservação de outros avisos em teste.
- Rótulos únicos e ambientes de equação balanceados nos arquivos preparados.
- Trinta e cinco imagens com dimensões uniformes; oito correspondências de originais por hash e inspeção visual da folha de contato.
- Teste do instalador em uma estrutura sintética, com origem intacta e simulação sem escrita. Isso não equivale à integração no projeto real.

**Não executados:** compilação LaTeX/BibTeX, revisão visual do PDF final e validação completa dos caminhos e dependências do projeto. O compilador LaTeX não está disponível nesta execução.

## Fontes consultadas

- Guia FEI: *Estrutura_2025 (1).pdf*, seção 1.6.
- *RETESTE_E_EFICACIA_2026-11-29.pdf*, especialmente tabelas 2 e 3 e limitações.
- CSVs e relatórios incluídos em `Dados/validacao20261129/`.
- Pasta atual do projeto no SharePoint, inventário e hashes dos arquivos.
- Páginas de origem das imagens fornecidas pela autora, registradas no arquivo bibliográfico do pacote.
