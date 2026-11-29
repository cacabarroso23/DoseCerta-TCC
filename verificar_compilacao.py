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
 # Validação específica da regressão da capa; diagramas podem ter outras fontes.
 fei_errors=[]
 for i in range(min(2,len(d))):
  page=d[i];text=page.get_text()
  if re.search(r'abnt-url-package|abnt-emphasize|Folha de rosto',text,re.I):fei_errors.append('Texto de configuração ou nome do ambiente impresso na página '+str(i+1))
  spans=[v for b in page.get_text('dict')['blocks'] if 'lines' in b for line in b['lines'] for v in line['spans'] if v['text'].strip()]
  for v in spans:
   if not re.search(r'Times|NimbusRom|Termes',v['font'],re.I):fei_errors.append('Fonte fora da família Times nas páginas iniciais: '+v['font'])
  if not spans:fei_errors.append('Página inicial sem texto extraível: '+str(i+1))
  if i==0 and any(abs(v['size']-12)>0.8 for v in spans):fei_errors.append('Tamanho de texto da capa diferente de 12 pt')
 if len(d)<2:fei_errors.append('PDF sem capa e folha de rosto separadas')
 if fei_errors:
  print('PDF NÃO aprovado nas verificações FEI: '+ '; '.join(sorted(set(fei_errors))));sys.exit(1)
 print('Capa e folha de rosto: família Times e ausência de texto de configuração verificadas no PDF.')
 for i,p in enumerate(d):
  text=p.get_text()
  if '??' in text or '\ufffd' in text:bad.append(i+1)
 if bad:
  print('PDF com possíveis marcadores não resolvidos, páginas: '+str(bad));sys.exit(1)
 print('Texto de '+str(len(d))+' páginas sem ?? ou caractere de substituição detectado.')
except ImportError:
 print('Checagem textual do PDF não executada: PyMuPDF opcional não instalado.')
