#!/usr/bin/env sh
set -eu
cd "$(dirname "$0")"
python3 verificar_fontes.py
python3 auditar_citacoes.py
if command -v latexmk >/dev/null 2>&1; then
  latexmk -pdf -interaction=nonstopmode -halt-on-error -file-line-error main.tex
else
  command -v pdflatex >/dev/null 2>&1 || { echo 'pdfLaTeX indisponível. Use Overleaf ou instale uma distribuição TeX com abntex2.' >&2; exit 2; }
  command -v bibtex >/dev/null 2>&1 || { echo 'BibTeX indisponível.' >&2; exit 2; }
  pdflatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex
  bibtex main
  pdflatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex
  pdflatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex
fi
python3 verificar_compilacao.py
