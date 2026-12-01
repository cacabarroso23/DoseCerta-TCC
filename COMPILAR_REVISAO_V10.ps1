# Execute na pasta que contém este arquivo e main.tex. Requer TeX Live ou MiKTeX.
$ErrorActionPreference = 'Stop'
Push-Location $PSScriptRoot
try {
    foreach ($tool in @('pdflatex', 'bibtex')) {
        if (-not (Get-Command $tool -ErrorAction SilentlyContinue)) {
            throw "Comando ausente: $tool. Instale TeX Live/MiKTeX e disponibilize-o no PATH."
        }
    }
    $backup = Join-Path 'REVISAO_V10' ('auxiliares_anteriores_' + (Get-Date -Format 'yyyyMMdd_HHmmss_fff'))
    New-Item -ItemType Directory -Force -Path $backup | Out-Null
    foreach ($ext in @('aux','bbl','blg','log','toc','lof','lot','loq','out','idx','ind','ilg','fls','fdb_latexmk','synctex.gz','pdf')) {
        $f = "main.$ext"
        if (Test-Path -LiteralPath $f) { Move-Item -LiteralPath $f -Destination $backup }
    }
    $log = Join-Path 'REVISAO_V10' 'compilacao_console.txt'
    'Compilacao local da revisao V10' | Set-Content -Encoding UTF8 $log
    function Rodar-LaTeX {
        & pdflatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex 2>&1 | Tee-Object -FilePath $log -Append
        if ($LASTEXITCODE -ne 0) { throw 'pdflatex falhou. Consulte main.log e REVISAO_V10/compilacao_console.txt.' }
    }
    Rodar-LaTeX
    & bibtex main 2>&1 | Tee-Object -FilePath $log -Append
    if ($LASTEXITCODE -ne 0) { throw 'BibTeX falhou. Consulte main.blg e o registro de compilacao.' }
    Rodar-LaTeX
    Rodar-LaTeX
    $conteudo = Get-Content -Raw -LiteralPath 'main.log'
    foreach ($marca in @('DOSECERTA-REVISAO-V10-ATIVA','DOSECERTA-V10-METODO-VOZ-INCLUIDO','DOSECERTA-V10-RESULTADOS-VOZ-INCLUIDOS','DOSECERTA-V10-CONCLUSAO-REVISADA')) {
        if (-not $conteudo.Contains($marca)) { throw "Marca nao encontrada no log: $marca. Confira a pasta e o main.tex selecionados." }
    }
    if ($conteudo -match 'There were undefined references|Citation .+ undefined|Reference .+ undefined') {
        throw 'Compilacao terminou com referencias/citacoes indefinidas. Consulte main.log.'
    }
    Write-Host 'PDF gerado nesta pasta: main.pdf. Marcas V10 confirmadas no log.'
    Write-Host 'Confira visualmente paginacao, quadros, legendas e apendices; a verificacao automatica nao substitui essa leitura.'
    Write-Host "Arquivos anteriores preservados em: $backup"
} finally { Pop-Location }
