# Compila em copia isolada, sem apagar fontes ou o PDF anterior.
# Windows PowerShell 5.1 ou posterior; nao depende de Python.
[CmdletBinding()]
param()
$ErrorActionPreference = 'Stop'
$root = $PSScriptRoot
$build = $null
$report = [ordered]@{compilacao_executada=$false;bibtex_executado=$false;auxiliares_estaveis=$false;passagens_latex=0;pdf_publicado=$false;revisao_visual_executada=$false;erros=@();avisos_de_caixa=@()}
Push-Location $root
try {
    $tex = Get-Command pdflatex -ErrorAction SilentlyContinue
    $bib = Get-Command bibtex -ErrorAction SilentlyContinue
    if (-not $tex -or -not $bib) { throw 'Ative pdfLaTeX e BibTeX no PATH do MiKTeX. Nenhum fonte foi alterado.' }
    $stamp = (Get-Date -Format 'yyyyMMdd_HHmmss_fffffff') + '_' + ([guid]::NewGuid().ToString('N').Substring(0,6))
    $build = Join-Path $root ('_compilacao_' + $stamp)
    New-Item -ItemType Directory -Path $build | Out-Null
    $aux = @('aux','bbl','blg','toc','lof','lot','loq','out','log','idx','ilg','ind','fls','fdb_latexmk','synctex.gz')
    # Copia os recursos mantendo caminhos relativos; nunca reutiliza auxiliares.
    $items = @(Get-ChildItem -LiteralPath $root -Recurse -File -Force | Where-Object {
        $relative = $_.FullName.Substring($root.Length + 1)
        $relative -notmatch '(^|[\\/])(\.git|REVISAO|__pycache__|_compilacao_[^\\/]*)([\\/]|$)' -and
        $relative -ne 'main.pdf' -and $_.Name -notmatch '\.(aux|bbl|blg|toc|lof|lot|loq|out|log|idx|ilg|ind|fls|fdb_latexmk|synctex\.gz)$'
    })
    foreach ($item in $items) {
        $destination = Join-Path $build ($item.FullName.Substring($root.Length + 1))
        New-Item -ItemType Directory -Path (Split-Path -Parent $destination) -Force | Out-Null
        Copy-Item -LiteralPath $item.FullName -Destination $destination
    }
    Set-Content -LiteralPath (Join-Path $build 'main.bbl') -Value '% Bibliografia inicial vazia; sera regenerada pelo BibTeX.' -Encoding ASCII
    Set-Location -LiteralPath $build
    $texArgs = @('-interaction=nonstopmode','-halt-on-error','-file-line-error','-no-shell-escape','main.tex')
    Write-Host 'Preparando auxiliares novos na copia isolada.'
    $report.compilacao_executada = $true
    $report.passagens_latex++
    & $tex.Source @texArgs
    if ($LASTEXITCODE -ne 0) { throw 'Erro na primeira passagem. Consulte main.log na pasta isolada.' }
    Write-Host 'Regenerando a bibliografia com o estilo local corrigido.'
    $report.bibtex_executado = $true
    & $bib.Source main
    if ($LASTEXITCODE -notin @(0,1)) { throw 'Erro de BibTeX. Consulte main.blg na pasta isolada.' }
    $previous = $null
    for ($pass=1; $pass -le 6; $pass++) {
        $report.passagens_latex++
        & $tex.Source @texArgs
        if ($LASTEXITCODE -ne 0) { throw 'Compilacao interrompida. Consulte main.log na pasta isolada.' }
        $parts = @()
        foreach ($ext in @('aux','toc','lof','lot','loq','out')) {
            $f = Join-Path $build ('main.'+$ext)
            if (Test-Path -LiteralPath $f) { $parts += $ext+'='+(Get-FileHash -LiteralPath $f -Algorithm SHA256).Hash }
        }
        $current = $parts -join ';'
        if ($pass -ge 2 -and $current -eq $previous) { $report.auxiliares_estaveis=$true; break }
        $previous=$current
    }
    $log = Get-Content -LiteralPath (Join-Path $build 'main.log') -Raw
    $blg = Get-Content -LiteralPath (Join-Path $build 'main.blg') -Raw
    if (-not $report.auxiliares_estaveis) { $report.erros += 'Auxiliares nao estabilizaram.' }
    if ($log -match '(?m)^!|LaTeX Error:|Undefined control sequence|Fatal error|Emergency stop') { $report.erros += 'Erro de LaTeX.' }
    if ($log -match 'There were undefined|Citation[^\r\n]*undefined|Reference[^\r\n]*undefined|multiply[- ]defined') { $report.erros += 'Citacao/referencia indefinida ou duplicada.' }
    if ($log -match 'Label\(s\) may have changed|Rerun to get') { $report.erros += 'Referencias ainda pedem nova passagem.' }
    if ($log -match 'Missing character:|invalid in math mode') { $report.erros += 'Caractere ausente ou texto em modo matematico.' }
    if ($blg -match "I (?:couldn.t open|found no)|I was expecting|Repeated entry|Warning--I didn.t find a database entry|can't follow a literal|empty literal stack|[1-9][0-9]* error messages?") { $report.erros += 'Erro bibliografico no main.blg.' }
    if (-not (Test-Path -LiteralPath (Join-Path $build 'main.pdf'))) { $report.erros += 'PDF ausente.' }
    $bbl = Get-Content -LiteralPath (Join-Path $build 'main.bbl') -Raw
    if ($bbl -notmatch '\\bibitem') { $report.erros += 'Bibliografia sem entradas.' }
    foreach ($ext in @('toc','lof','lot','loq')) {
        $f=Join-Path $build ('main.'+$ext)
        if (-not (Test-Path -LiteralPath $f)) { $report.erros += "Lista/sumario ausente: $ext" }
        elseif ((Get-Content -LiteralPath $f -Raw) -notmatch '\\contentsline') { $report.erros += "Lista/sumario vazio: $ext" }
    }
    $report.avisos_de_caixa=@([regex]::Matches($log,'(?:Overfull|Underfull) \\[hv]box[^\r\n]*') | ForEach-Object {$_.Value})
    if ($report.erros.Count -gt 0) { throw ($report.erros -join '; ') }
    $history=Join-Path $root ('REVISAO/compilacoes_anteriores/'+$stamp)
    $outputs=@('main.pdf') + @($aux | ForEach-Object {'main.'+$_})
    foreach ($name in $outputs) {
        $old=Join-Path $root $name
        if (Test-Path -LiteralPath $old) {
            New-Item -ItemType Directory -Path $history -Force | Out-Null
            Copy-Item -LiteralPath $old -Destination (Join-Path $history $name)
        }
    }
    foreach ($name in $outputs) {
        $new=Join-Path $build $name
        if (Test-Path -LiteralPath $new) { Copy-Item -LiteralPath $new -Destination (Join-Path $root $name) -Force }
    }
    $report.pdf_publicado=$true
    Write-Host 'PDF gerado: main.pdf. Saidas anteriores preservadas em REVISAO/compilacoes_anteriores.'
    if ($report.avisos_de_caixa.Count -gt 0) { Write-Warning 'Ha avisos de composicao registrados no relatorio: confira tabelas e margens no PDF.' }
    Write-Host 'Compilacao sem erros nao equivale a revisao visual ou aceite academico.'
}
catch {
    $report.erros += $_.Exception.Message
    Write-Host $_.Exception.Message -ForegroundColor Red
    Write-Host 'Nao apague fontes ou historicos. Consulte a pasta isolada e seu main.log/main.blg.'
    exit 1
}
finally {
    if ($build) { $report | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath (Join-Path $build 'CHECAGEM_COMPILACAO.json') -Encoding UTF8 }
    Pop-Location
}
