"""Independent static audit. Does not execute repository or device code."""
from pathlib import Path
import re,json,csv,collections,hashlib
from PIL import Image
R=Path(__file__).resolve().parents[1]
errors=[];warnings=[];seen={};missing_inputs=[]
def clean(s):return re.sub(r'(?<!\\)%[^\n]*','',s)
def resolve(name,exts):
 p=R/name
 if p.exists():return p
 for ext in exts:
  q=Path(str(p)+ext)
  if q.exists():return q
 return None
def visit(p):
 if p in seen:return
 s=clean(p.read_text());seen[p]=s
 for name in re.findall(r'\\input\{([^}]+)\}',s):
  if '#' in name:continue # Macro parameter, not a literal input path.
  q=resolve(name,['.tex'])
  if q:visit(q)
  else:missing_inputs.append((str(p.relative_to(R)),name))
visit(R/'main.tex')
if missing_inputs:errors.append({'missing_inputs':missing_inputs})
joined='\n'.join(seen.values());figs=[];missing_resources=[]
for p,s in seen.items():
 for name in re.findall(r'\\(?:includegraphics|includepdf)(?:\[[^\]]*\])?\{([^}]+)\}',s):
  q=resolve(name,['.png','.jpg','.jpeg','.pdf','.eps'])
  if q:figs.append(str(q.relative_to(R)))
  else:missing_resources.append((str(p.relative_to(R)),name))
if missing_resources:errors.append({'missing_resources':missing_resources})
labels=re.findall(r'\\label\{([^}]+)\}',joined)
refs=re.findall(r'\\(?:ref|pageref|autoref|eqref)\{([^}]+)\}',joined)
dup=[k for k,v in collections.Counter(labels).items() if v>1]
if dup:errors.append({'duplicate_labels':dup})
unknown=sorted(set(refs)-set(labels))
if unknown:errors.append({'unknown_refs':unknown})
bib=(R/'FEI-bib/dosecerta-referencias.bib').read_text()
bibkeys=re.findall(r'@\w+\s*\{\s*([^,\s]+)',bib)
cites=[]
for group in re.findall(r'\\cite\w*\*?(?:\[[^\]]*\])*\{([^}]+)\}',joined):cites+=group.split(',')
missing_keys=sorted({x.strip() for x in cites if '#' not in x}-set(bibkeys))
if missing_keys:errors.append({'missing_bibkeys':missing_keys})
if len(bibkeys)!=len(set(bibkeys)):errors.append('Duplicate bibliography keys')
notes=re.findall(r'\\pendencia\{([^}]+)\}',joined)
inv=json.loads((R/'REVISAO/avisos_revisao_restaurados.json').read_text())
if set(notes)!={x['id'] for x in inv['avisos']} or len(notes)!=len(inv['avisos']):errors.append('Inventory does not match active notes')
expected={'ELE02','ELE01','EMB01','BE05-IMPLANTACAO','APP01','VIS02','VIS05','AG03','TST01','BOM01','PRE-AGR','PRE-EPI'}
if set(notes)!=expected:errors.append({'unexpected_note_set':notes})
open_inv=json.loads((R/'PENDENCIAS_ABERTAS.json').read_text())
if open_inv['total']!=len(notes) or {x['codigo'] for x in open_inv['pendencias']}!=set(notes):errors.append('Root inventory mismatch')
for row in inv['avisos']:
 source=(R/row['arquivo']).read_text()
 if r'\pendencia{'+row['id']+'}{'+row['acao']+'}' not in source:errors.append('Inventory text mismatch: '+row['id'])
reqs=re.findall(r'^(RF[\w-]*\d[\w-]*|RNF[\w-]*\d[\w-]*)\s*&',clean((R/'Capitulos/05_requisitos.tex').read_text()),re.M)
with (R/'Dados/complementos20261130/matriz_requisito_teste_evidencia.csv').open() as f:matrix=list(csv.DictReader(f,delimiter=';'))
if {x['requisito'] for x in matrix}!=set(reqs) or len(matrix)!=25 or len(set(reqs))!=25:errors.append({'requirement_matrix_mismatch':{'original':reqs,'matrix':[x['requisito'] for x in matrix]}})
mattex=(R/'PosTextual/apendices.tex').read_text()
for row in matrix:
 if not re.search(r'^'+re.escape(row['requisito'])+r'\s*&',mattex,re.M):errors.append('Missing TeX matrix row: '+row['requisito'])
for name in ['18_validacao_email_invalido.png','19_login_recusado.png']:
 with Image.open(R/'Figuras/App'/name) as im:im.verify()
# Braces and environments, per file. Escaped literal braces are excluded.
for p,s in seen.items():
 depth=0
 for i,c in enumerate(s):
  if c not in '{}':continue
  k=i-1;n=0
  while k>=0 and s[k]=='\\':n+=1;k-=1
  if n%2:continue
  depth+=1 if c=='{' else -1
  if depth<0:break
 if depth!=0:errors.append({'brace_balance':str(p.relative_to(R)),'depth':depth})
 begin=collections.Counter(re.findall(r'\\begin\{([^}]+)\}',s));end=collections.Counter(re.findall(r'\\end\{([^}]+)\}',s))
 if begin!=end:errors.append({'environment_counts':str(p.relative_to(R)),'begin':dict(begin),'end':dict(end)})
# CSV-based numerical checks; do not infer missing data.
with (R/'Dados/validacao20261129/eficacia_doses_28-29_11.csv').open() as f:doses=list(csv.DictReader(f,delimiter=';'))
final=[x for x in doses if re.fullmatch(r'P[1-5]',x['dose'])]
empty=[x for x in doses if x['dose'] in ['V1','V2']]
offline=[x for x in doses if x['inicio_sem_rede']=='sim']
if len(final)!=5 or any(x['versao']!='0.9.6' or x['comprimidos_saida']!='1' or x['correto']!='sim' for x in final):errors.append('Final P1-P5 sample mismatch')
if len([x for x in final if x['inicio_sem_rede']=='sim'])!=3:errors.append('Final offline denominator mismatch')
if len(offline)!=10:errors.append('Offline attempts mismatch')
if len(empty)!=2:errors.append('Empty cases mismatch')
if sum(s.count('\\input{Capitulos/15b_reteste_rede_20261129}') for s in seen.values())!=1:errors.append('Retest input must occur exactly once')
# Evidence catalog must point to real packaged files.
cat=json.loads((R/'Dados/complementos20261130/catalogo_evidencias.json').read_text())
for k,paths in cat.items():
 for name in paths:
  if not (R/name).exists():errors.append('Missing evidence '+name)
# Regression against known outdated blanket conclusions.
for name in ['Capitulos/16_discussao.tex','Capitulos/17_conclusao.tex']:
 s=(R/name).read_text()
 if 'a operação autônoma sem rede não foi demonstrada' in s:errors.append('Outdated blanket conclusion in '+name)
approval=(R/'PreTextual/folhadeaprovacao.tex').read_text()
for name in ['Caroline Alves Barroso','Nicolas Kuhnast','Rafael Simões Israel','Thiago Luppi Blumer','Vinicius Renan De Lima e Silva Grec','Mohammad Hossein Shaterzadeh Yazdi','André Luiz Perin','Danilo Hernani Perico','02 de dezembro de 2026']:
 if name not in approval:errors.append('Missing approval data: '+name)
if '\\offinterlineskip' in approval:errors.append('Interline suppression remains in approval')
if r'\MakeUppercase{\imprimirtitulo}' not in approval:errors.append('Approval title not uppercase')
# Citation regressions introduced in this revision.
if re.search(r'Instituto Brasileiro de Geografia e Estatística\s*\\cite\{IBGE2023\}',joined):errors.append('Duplicated institutional author citation')
warnings=['Compilação LaTeX/BibTeX não executada; sem revisão visual ou PDF novo.','Códigos-fonte das implementações não foram fornecidos para inclusão integral nos apêndices.','Pacote não é espelho bit a bit do GitHub: exclui PDF antigo e imagem histórica não utilizada, conforme proveniência.']
report={'ok':not errors,'tipo':'verificacao_estatica_independente','arquivos_tex_ativos':len(seen),'recursos_referenciados':len(figs),'recursos_unicos':len(set(figs)),'rotulos':len(labels),'chaves_citadas_distintas':len({x.strip() for x in cites if '#' not in x}),'avisos_ativos':len(notes),'avisos':notes,'requisitos_originais':len(set(reqs)),'linhas_matriz':len(matrix),'reteste':{'tentativas_sem_rede':len(offline),'doses_finais':len(final),'doses_finais_sem_rede':3,'casos_silo_vazio_separados':len(empty)},'erros':errors,'limites':warnings,'compilacao_executada':False,'scripts_originais_executados':False}
(R/'REVISAO/checagem_entrega_20261130.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
print(json.dumps(report,ensure_ascii=False,indent=2))
raise SystemExit(0 if not errors else 1)
