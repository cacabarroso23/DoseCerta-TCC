# Compila com auxiliares novos, executa BibTeX e só publica o PDF se a checagem passar.
[CmdletBinding()]
param()
$ErrorActionPreference = 'Stop'
$root = $PSScriptRoot
Push-Location $root
$build = $null
try {
    $tex = Get-Command pdflatex -ErrorAction SilentlyContinue
    $bib = Get-Command bibtex -ErrorAction SilentlyContinue
    if (-not $tex -or -not $bib) {
        throw 'Instale/ative pdfLaTeX e BibTeX no MiKTeX antes de executar esta rotina.'
    }
    $buildName = '_compilacao_' + (Get-Date -Format 'yyyyMMdd_HHmmss') + '_' + ([guid]::NewGuid().ToString('N').Substring(0,6))
    $build = Join-Path $root $buildName
    New-Item -ItemType Directory -Path $build | Out-Null
    $texArgs = @('-interaction=nonstopmode','-halt-on-error','-file-line-error','-no-shell-escape',("-output-directory=" + $build),'main.tex')
    Write-Host 'Primeira passagem: preparando referencias e bibliografia.'
    & $tex.Source @texArgs
    if ($LASTEXITCODE -ne 0) { throw "Erro de compilacao. Consulte $buildName/main.log. Nenhum PDF foi publicado na raiz." }
    Write-Host 'Executando BibTeX (necessario para as citacoes autor-data).'
    & $bib.Source ($buildName + '/main')
    $bibExit = $LASTEXITCODE
    if ($bibExit -gt 1) { throw "Erro do BibTeX. Consulte $buildName/main.blg." }
    if ($bibExit -eq 1) { Write-Warning 'BibTeX emitiu avisos. As citacoes serao verificadas no log final.' }
    $previous = $null
    $stable = $false
    for ($pass = 1; $pass -le 6; $pass++) {
        Write-Host "Atualizando referencias e listas: passagem $pass de ate 6."
        & $tex.Source @texArgs
        if ($LASTEXITCODE -ne 0) { throw "Compilacao interrompida. Consulte $buildName/main.log." }
        $parts = @()
        foreach ($ext in @('aux','toc','lof','lot','loq','out')) {
            $f = Join-Path $build ('main.' + $ext)
            if (Test-Path -LiteralPath $f) { $parts += $ext + '=' + (Get-FileHash -LiteralPath $f -Algorithm SHA256).Hash }
        }
        $current = $parts -join ';'
        if ($pass -ge 3 -and $current -eq $previous) { $stable = $true; break }
        $previous = $current
    }
    $log = Get-Content -LiteralPath (Join-Path $build 'main.log') -Raw
    $issues = @()
    if (-not $stable) { $issues += 'Referencias e listas nao estabilizaram em seis passagens adicionais.' }
    if ($log -match '(?m)^!|Fatal error occurred|Emergency stop') { $issues += 'Erro fatal de LaTeX.' }
    if ($log -match 'There were undefined|Citation[^\r\n]*undefined|Reference[^\r\n]*undefined|multiply defined') { $issues += 'Citacao ou referencia indefinida/duplicada.' }
    if ($log -match 'Label\(s\) may have changed|Rerun to get') { $issues += 'O log ainda pede nova passagem.' }
    $overflows = @([regex]::Matches($log, 'Overfull \\[hv]box[^\r\n]*') | ForEach-Object { $_.Value })
    if ($overflows.Count -gt 0) { $issues += "$($overflows.Count) aviso(s) de conteudo ultrapassando a caixa: revisar log e PDF." }
    foreach ($ext in @('toc','lof','lot','loq')) {
        $f = Join-Path $build ('main.' + $ext)
        if (-not (Test-Path -LiteralPath $f)) { $issues += "Lista/sumario ausente: main.$ext" }
        elseif ((Get-Content -LiteralPath $f -Raw) -notmatch '\\contentsline') { $issues += "Lista/sumario vazio: main.$ext" }
    }
    if (-not (Test-Path -LiteralPath (Join-Path $build 'main.pdf'))) { $issues += 'PDF nao foi gerado.' }
    $report = [ordered]@{
        compilacao_executada = $true
        passagens_latex = 1 + $pass
        bibtex_executado = $true
        auxiliares_estaveis = $stable
        pendencias = @($issues)
        extravasamentos = @($overflows)
        limite = 'A checagem automatica nao substitui revisao visual da paginacao, tabelas, imagens e margens.'
    }
    $report | ConvertTo-Json -Depth 4 | Set-Content -LiteralPath (Join-Path $build 'CHECAGEM_COMPILACAO.json') -Encoding UTF8
    if ($issues.Count -gt 0) {
        foreach ($issue in $issues) { Write-Warning $issue }
        throw "Ha pendencias. O PDF intermediario e o relatorio estao em $buildName; nao foi publicado um novo main.pdf na raiz."
    }
    Copy-Item -LiteralPath (Join-Path $build 'main.pdf') -Destination (Join-Path $root 'main.pdf') -Force
    Write-Host 'Compilacao e checagens automaticas concluidas. Novo arquivo: main.pdf.'
    Write-Host 'Confira visualmente as tabelas e margens antes da entrega academica.'
}
catch {
    Write-Host $_.Exception.Message -ForegroundColor Red
    exit 1
}
finally { Pop-Location }
