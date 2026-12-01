"""Verificação estática dos fontes V11; não substitui compilação LaTeX ou inspeção visual."""
from pathlib import Path
import collections, hashlib, json, re, sys
ROOT = Path(__file__).resolve().parent
problems=[]; checks=[]; files=[]; calls=collections.Counter(); stack=[]
def check(name, value, detail=''):
 checks.append({'verificacao':name,'aprovado':bool(value),'detalhe':detail})
 if not value: problems.append(name+(': '+detail if detail else ''))
def clean(s):
 return '\n'.join(re.split(r'(?<!\\)%',l)[0] for l in s.splitlines())
def walk(rel):
 p=ROOT/rel; calls[rel]+=1
 if rel in stack:problems.append('Ciclo de inclusão: '+str(stack+[rel]));return
 if not p.exists():problems.append('Fonte ausente: '+rel);return
 if rel in files:return
 files.append(rel);stack.append(rel);s=clean(p.read_text(encoding='utf-8-sig'))
 for m in re.finditer(r'\\(?:input|include)\s*\{([^{}]+)\}',s):
  n=m[1]
  if '#' in n:continue
  if not Path(n).suffix:n+='.tex'
  walk(n)
 stack.pop()
walk('main.tex')
texts={n:clean((ROOT/n).read_text(encoding='utf-8-sig')) for n in files}; alltext='\n'.join(texts.values())
check('Ponto de entrada marcado como V11','DOSECERTA-REVISAO-V11-ATIVA' in texts['main.tex'])
for n in ['Capitulos/14c_metodo_agente_20261130.tex','Capitulos/15e_agente_voz_20261130.tex','Capitulos/16_discussao.tex','Capitulos/17_conclusao.tex','PreTextual/resumo.tex','PreTextual/abstract.tex']:
 check('Fonte ativa: '+n,n in files)
check('Método de voz incluído uma única vez',calls['Capitulos/14c_metodo_agente_20261130.tex']==1)
check('Resultados de voz incluídos uma única vez',calls['Capitulos/15e_agente_voz_20261130.tex']==1)
labels=collections.defaultdict(list);refs=[];cites=set();assets=[]
for n,s in texts.items():
 for x in re.findall(r'\\label\{([^{}]+)\}',s):
  if '#' not in x:labels[x].append(n)
 refs.extend((n,x) for x in re.findall(r'\\(?:ref|pageref|autoref|eqref)\{([^{}]+)\}',s) if '#' not in x)
 for x in re.findall(r'\\cite\w*\*?(?:\[[^\]]*\])*\{([^{}]+)\}',s):cites.update(y.strip() for y in x.split(',') if not re.fullmatch(r'#\d+', y.strip()))
 for x in re.findall(r'\\(?:includegraphics|includepdf)(?:\[[\s\S]*?\])?\s*\{([^{}]+)\}',s):
  if '#' not in x:assets.append((n,x))
 # Lexical brace and environment checks (not a TeX interpreter).
 depth=0;bad=False
 for m in re.finditer(r'\\.|[{}]',s):
  if m[0]=='{':depth+=1
  elif m[0]=='}':depth-=1
  if depth<0:bad=True
 check('Chaves balanceadas: '+n,depth==0 and not bad)
 env=[];err=[]
 for m in re.finditer(r'\\(begin|end)\s*\{([^{}]+)\}',s):
  if m[1]=='begin':env.append(m[2])
  elif env and env[-1]==m[2]:env.pop()
  else:err.append(m[0])
 check('Ambientes balanceados: '+n,not env and not err,str(env+err) if env or err else '')
dups={x:ns for x,ns in labels.items() if len(ns)>1}
check('Rótulos únicos',not dups,str(dups) if dups else '')
missing=[n+': '+x for n,x in refs if x not in labels]
check('Referências internas resolvidas',not missing,'; '.join(missing))
missingassets=[]
for n,x in assets:
 paths=[ROOT/x] if Path(x).suffix else [ROOT/(x+e) for e in ['', '.png','.jpg','.jpeg','.pdf']]
 if not any(p.is_file() for p in paths):missingassets.append(n+': '+x)
check('Imagens e PDFs incluídos presentes',not missingassets,'; '.join(missingassets))
bibpaths=[]
for spec in re.findall(r'\\bibliography\{([^{}]+)\}',alltext):
 for x in spec.split(','):
  q=ROOT/(x.strip()+'.bib');check('Bibliografia presente: '+str(q.relative_to(ROOT)),q.is_file());bibpaths.append(q)
keys=collections.Counter()
for p in bibpaths:
 if p.exists():keys.update(re.findall(r'@\w+\s*\{\s*([^,\s]+)\s*,',p.read_text(encoding='utf-8-sig')))
missingcites=sorted(cites-set(keys));check('Citações com entradas bibliográficas',not missingcites,', '.join(missingcites))
check('Chaves bibliográficas sem duplicação',all(v==1 for v in keys.values()))
check('Sem autocitações bibliográficas do DoseCerta',not any(k.upper().startswith('DOSECERTA_') for k in cites))
check('Sem entradas bibliográficas do próprio DoseCerta',not any(k.upper().startswith('DOSECERTA_') for k in keys))
check('Care identificado como desenvolvimento dos autores','O Care foi desenvolvido pelos autores' in texts['Capitulos/11_aplicativo.tex'])
check('Sem menções a acervo na apresentação do Care',not any('acervo' in texts[n].lower() for n in ['Capitulos/11_aplicativo.tex','Capitulos/11a_concepcao_visual.tex','Capitulos/11b_rotina_usuario.tex','PosTextual/roteiro_visual_usuario.tex']))
oldphrases=re.findall(r'(?i)informad[oa]s? pela equipe|segundo o documento da equipe|fonte: documento da equipe|fornecid[oa]s? pela equipe|pacote de testes recebido',alltext)
check('Sem atribuição externa indevida aos autores',not oldphrases,str(oldphrases))
check('Sem prazos por extenso selecionados',not re.search(r'(?i)\b(sete|oito|quatro|cinco|seis|vinte e oito) (dias|semanas|meses)\b',alltext))
check('Sem listas em romanos minúsculos',not re.search(r'\((?:i|ii|iii|iv|v)\)',alltext))
check('Sem figuras flutuando sobre outros parágrafos',not re.search(r'\\begin\{figure\}\[(?!H\])',alltext))
check('Inventário de software convertido em quadro',r'\begin{quadrolongo}' in texts['Capitulos/09_embarcados.tex'] and r'O Quadro~\ref{tab:inventario-firmware}' in texts['Capitulos/09_embarcados.tex'])
voice=texts['Capitulos/15e_agente_voz_20261130.tex'];method=texts['Capitulos/14c_metodo_agente_20261130.tex']
check('Roteiro de voz: 12 casos / 16 turnos','12 casos' in method and '16 turnos' in method)
check('Roteiro de voz: todos os 12 casos presentes',all(re.search(r'^'+x+r'\s*&',voice,re.M) for x in ['C1','C2','C3','C4','C5','C6','R1','R2','A1','A2','A3','A4']))
check('Limites de microfone e escrita por áudio preservados','microfone' in voice and 'Não foram executadas alteração e cancelamento por áudio' in voice)
check('Sem campanhas ou versões de voz não documentadas',not re.search(r'v33|v34|480 conversas|472|236|240 conversas|45 de 46',voice+method))
check('Matriz original preservada',(ROOT/'Figuras/VisaoV120261130/matriz_confusao_original.png').is_file())
for p in (ROOT/'Documentacao/Ensaios20261130').glob('*.md'):check('Relatório de ensaio preservado: '+p.name,p.stat().st_size>1000)
# Image decode checks, when Pillow is available. The project still compiles without Python/Pillow.
try:
 from PIL import Image
 errors=[];nimg=0
 for p in (ROOT/'Figuras').rglob('*'):
  if p.suffix.lower() in ('.png','.jpg','.jpeg'):
   try:
    with Image.open(p) as im:im.verify()
    nimg+=1
   except Exception as e:errors.append(str(p.relative_to(ROOT))+': '+str(e))
 check('Imagens decodificáveis',not errors,'; '.join(errors))
except ImportError:nimg=None
out={'revisao':'V11','tipo':'estática, sem compilação LaTeX','fontes_ativos':files,'total_fontes_ativos':len(files),'total_rotulos':len(labels),'total_referencias':len(refs),'total_assets_incluidos':len(assets),'total_imagens_decodificadas':nimg,'total_citacoes':len(cites),'total_verificacoes':len(checks),'falhas':problems,'verificacoes':checks}
path=ROOT/'REVISAO_V11/verificacao_fontes.json';path.parent.mkdir(exist_ok=True);path.write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
for c in checks:print(('OK   ' if c['aprovado'] else 'FALHA')+' '+c['verificacao']+(' — '+c['detalhe'] if c['detalhe'] else ''))
print(f'\n{len(checks)-len([c for c in checks if not c["aprovado"]])}/{len(checks)} verificações estáticas. Compilação e paginação não verificadas.')
print('Relatório:',path)
sys.exit(1 if problems else 0)
