#!/usr/bin/env python3
"""Inspeção posterior à compilação. Não substitui a leitura visual do PDF."""
from pathlib import Path
import re,sys
r=Path(__file__).resolve().parent
if not (r/'main.log').is_file() or not (r/'main.pdf').is_file():
 print('Compilação ainda não disponível: main.log e main.pdf são necessários.');sys.exit(2)
s=(r/'main.log').read_text(errors='replace');flat=' '.join(s.split())
patterns=[r'LaTeX Error:',r'Undefined control sequence',r'Citation .*? undefined',r'Reference .*? undefined',r'There were undefined (?:references|citations)',r'Label\(s\) may have changed',r'multiply[- ]defined',r'Emergency stop',r'Fatal error']
issues=[]
for pat in patterns:
 if re.search(pat,flat,flags=re.I):issues.append(pat)
for n in ['main.blg']:
 p=r/n
 if p.exists():
  t=p.read_text(errors='replace')
  if re.search(r"I (?:couldn.t open|found no)|I was expecting|Repeated entry|Warning--I didn.t find a database entry",t):issues.append('Falha bibliográfica em '+n)
if issues:
 print('Compilação NÃO aprovada: '+', '.join(issues));sys.exit(1)
print('Log sem erros ou referências/citações indefinidas detectados.')
print('Avisos de caixas e paginação ainda exigem inspeção visual.')
boxes=re.findall(r'(?:Overfull|Underfull) \\[hv]box[^\n]*',s)
if boxes:print('Avisos de caixa: '+str(len(boxes)))
try:
 import fitz
 d=fitz.open(r/'main.pdf');bad=[]
 for i,p in enumerate(d):
  text=p.get_text()
  if '??' in text or '\ufffd' in text:bad.append(i+1)
 if bad:
  print('PDF com possíveis marcadores não resolvidos, páginas: '+str(bad));sys.exit(1)
 print('Texto de '+str(len(d))+' páginas sem ?? ou caractere de substituição detectado.')
except ImportError:
 print('Checagem textual do PDF não executada: PyMuPDF opcional não instalado.')
