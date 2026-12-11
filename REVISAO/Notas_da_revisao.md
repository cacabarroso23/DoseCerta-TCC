# Revisão da monografia DoseCerta

## Entrega

O arquivo `DoseCerta_fontes_revisados.zip` contém os fontes LaTeX e recursos da cópia revisada. Extraia o pacote e abra `main.tex`, mantendo a estrutura de pastas. Nenhuma alteração foi publicada no GitHub ou no SharePoint.

## Principais ajustes

* Redação mais enxuta, centrada no funcionamento do sistema e na avaliação final, com menos remissões e relatos de versões anteriores.
* Consolidação de metodologia, resultados, discussão, conclusão, resumo e abstract.
* Visão computacional descrita como algoritmo determinístico de regras geométricas e temporais. Os modelos pré-treinados do MediaPipe fornecem landmarks; não foi treinado classificador próprio de ingestão.
* Resultados finais da visão e do agente incorporados, com distinção entre avaliação textual e cadeia de voz.
* Gráfico de evolução dos pedidos de dispensação mantido como síntese descritiva. As campanhas têm tamanhos distintos e contagens físicas agregadas; o gráfico não representa comparação controlada.
* Figura mecânica recuperada e referências cruzadas corrigidas.

## Verificações e limites

A auditoria estática dos 47 arquivos ativos não encontrou inclusões ou figuras ausentes, referências cruzadas indefinidas, labels duplicados, chaves bibliográficas indefinidas ou desequilíbrios de chaves e ambientes nos testes executados. O relatório está em `REVISAO/auditoria_estatica.json`, dentro do ZIP; a lista de arquivos novos ou alterados está em `REVISAO/arquivos_alterados.json`.

Não há compilador LaTeX disponível neste ambiente. Portanto, esta entrega não contém um PDF recompilado, e a auditoria estática não substitui a compilação nem a inspeção visual. Após importar os fontes no ambiente habitual, compile com pdfLaTeX e BibTeX e confira paginação, tabelas, figuras, sumário e eventuais avisos de extravasamento. O projeto utiliza a classe e o estilo bibliográfico locais.

Os resultados permanecem limitados às amostras e às condições ensaiadas. Não foram convertidos em alegações de validação clínica, confirmação de deglutição, segurança universal do agente ou estabilidade farmacêutica no reservatório.
