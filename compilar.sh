#!/usr/bin/env sh
set -eu
cd "$(dirname "$0")"
# O compilador Python isola auxiliares e preserva o PDF anterior.
exec python3 compilar_banca.py
