"""Entrada de compatibilidade: usa a rotina Windows que tambem executa BibTeX."""
from pathlib import Path
import shutil
import subprocess
import sys

def main():
    engine = shutil.which('powershell.exe') or shutil.which('pwsh')
    if engine is None:
        print('Esta rotina requer PowerShell. No Windows, execute compilar_banca.bat.')
        return 2
    script = Path(__file__).resolve().with_name('COMPILAR_E_CONFERIR.ps1')
    return subprocess.call([engine, '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', str(script)])

if __name__ == '__main__':
    sys.exit(main())
