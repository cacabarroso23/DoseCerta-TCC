# DoseCerta — correção incremental de 30/11/2026

Base: `cacabarroso23/DoseCerta-TCC`, commit `5de6dba4a4f5efa88a2a1c46364050f6fa107f8c`.
Entrada do projeto: `main.tex`. O repositório remoto não foi alterado.

## Aplicação do ZIP

Extraia o ZIP **sobre uma cópia do projeto desse commit**, substituindo os arquivos correspondentes e mantendo as pastas. Este pacote contém somente arquivos alterados ou novos: não é um projeto autônomo e não deve substituir a pasta inteira. Não apague imagens, evidências, documentos ou a pasta `.git`.

## Correções desta entrega

- Agradecimentos e dedicatória: preservados integralmente do commit-base; incluídos no ZIP e chamados por `main.tex`.
- Epígrafe: frase e atribuição preservadas; acrescentada referência à página institucional do St Christopher's Hospice, sem inventar data de publicação.
- Avisos editoriais: retirados dos capítulos/apêndices e desativada a página antiga que dizia incorretamente que faltavam agradecimentos. Os registros ativos estão vazios; o histórico anterior não foi apagado.
- Citações: corrigida a duplicação do IBGE com `Instituto Brasileiro de Geografia e Estatística (\citeyear{IBGE2023})`, sem usar `\citeyearpar`.
- BibTeX: corrigida concatenação defeituosa no estilo local; preservada a proteção do rótulo de `\bibitem` e estendida a `\hiddenbibitem`, para datas como `[s. d.]`.
- Fórmulas: rótulos acentuados usam `\text{...}`, sem acentos em `\mathrm`.
- Compilação: rotinas trabalham em cópia isolada, regeneram os auxiliares e a bibliografia e preservam saídas anteriores antes de publicar outro PDF.
- Limitações técnicas e resultados experimentais do texto foram conservados. Encerrar avisos editoriais não equivale a realizar ensaios, resolver falhas de produto ou declarar validação clínica.

## Compilar

Windows: execute `compilar_banca.bat` ou `COMPILAR_E_CONFERIR.ps1` com pdfLaTeX e BibTeX disponíveis no PATH. PowerShell não depende de Python.

Linux/macOS: execute `sh compilar.sh` com Python 3, pdfLaTeX e BibTeX instalados.

As rotinas criam uma pasta `_compilacao_...`, não aproveitam `main.bbl` antigo e registram ali `CHECAGEM_COMPILACAO.json`. Se houver falha de LaTeX/BibTeX, referências indefinidas ou auxiliares não estabilizados, o PDF anterior é mantido. Saídas substituídas são copiadas para `REVISAO/compilacoes_anteriores/`.

No Overleaf, mantenha `main.tex` como documento principal e use **Recompile from scratch** após aplicar os arquivos. O ZIP não contém PDF ou auxiliares gerados.

## Verificações e limites

Nesta entrega foram executadas checagens estáticas e testes Python. **LaTeX/BibTeX não foram executados neste ambiente**, que não dispõe desses compiladores. Não há PDF novo nem revisão visual de paginação. As verificações não certificam a exatidão científica de todas as fontes ou os ensaios do protótipo.

Na cópia completa do projeto:

```sh
python3 verificar_fontes.py
python3 auditar_citacoes.py
python3 testar_revisao.py
```

Na auditoria desta entrega, a existência dos caminhos das imagens e do PDF de desenhos foi conferida pelo inventário do commit Git; esses arquivos não foram incluídos novamente nem tiveram seus bytes auditados. O relatório identifica explicitamente esse modo de verificação.

## Histórico preservado e auditoria

`REVISAO/correcao_20261130/` contém:

- `HISTORICO_PRESERVADO.json`: conteúdo original exato dos arquivos substituídos, com SHA-256 e Git blob SHA-1; registros de pendências e avisos removidos, sem tratá-los como tarefas atuais.
- `AUDITORIA_ALTERACOES.json`: lista de alterações e adições, identificando o commit-base.
- `SHA256_ARQUIVOS_ENTREGUES.json`: hashes desta entrega (exceto o próprio manifesto).
- `checagem_estatica.json`, `auditoria_citacoes_abnt.json` e `testes_regressao.txt`: resultados e limites das checagens.

Os arquivos históricos de `REVISAO/` e o antigo `MANIFESTO_SHA256.json` da raiz descrevem entregas anteriores; não comprovam compilação nem representam o manifesto deste ZIP. O histórico Git existente fica intacto.

## Organização mantida

`PreTextual/`: aprovação, dedicatória, agradecimentos, epígrafe, resumos e listas.
`Capitulos/`: texto acadêmico, com ordem definida em `main.tex`.
`PosTextual/`: apêndices e anexos.
`FEI-bib/`: bases bibliográficas; `classe/`: classe e estilo institucional.
`Figuras/`, `Dados/` e `Documentacao/`: recursos e evidências, mantidos sem alteração nesta correção.

## Próximas versões

Manter os elementos autorais, as evidências e as entradas anteriores do histórico. Alterar resultados somente com evidência documentada. Não reintroduzir os avisos antigos como se descrevessem esta versão. Não registrar compilação ou revisão visual como concluídas sem executá-las.

## Registro desta correção — 30/11/2026

Correção incremental solicitada pela autora: preservação dos pré-textuais e do histórico, retirada de avisos editoriais e ajustes de citações/compilação. Não altera serviços externos, arquivos de evidência ou GitHub.

O registro a seguir é histórico, descreve a versão anterior e não é o status atual.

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
