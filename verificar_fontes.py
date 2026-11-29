#!/usr/bin/env python3
"""Checagem estática. Não compila TeX nem certifica aparência, verdade experimental ou conformidade."""
from pathlib import Path
from collections import Counter
import re,json,sys
ROOT=Path(__file__).resolve().parent
errors=[];seen=[];texts=[];graphics=[];pdfs=[]
def clean(s):return re.sub(r'(?<!\\)%[^\n]*','',s)
def visit(name,stack=()):
 p=ROOT/name
 if not p.suffix:p=p.with_suffix('.tex')
 if not p.is_file():errors.append('Arquivo ausente: '+str(p.relative_to(ROOT)));return
 rel=str(p.relative_to(ROOT))
 if rel in stack:errors.append('Inclusão circular: '+rel);return
 if rel in seen:errors.append('Arquivo incluído mais de uma vez: '+rel);return
 seen.append(rel);s=clean(p.read_text(encoding='utf-8'));texts.append((rel,s))
 for n in re.findall(r'\\input\s*\{([^}]+)\}',s):
  if '#' not in n:visit(n,(*stack,rel))
 for n in re.findall(r'\\(?:includegraphics)(?:\[[^]]*\])?\s*\{([^}]+)\}',s):
  q=ROOT/n
  if not q.exists() and not any(q.with_suffix(ext).exists() for ext in ['.png','.jpg','.jpeg','.pdf']):errors.append('Figura ausente: '+n)
  graphics.append(n)
 for n in re.findall(r'\\includepdf(?:\[[^]]*\])?\s*\{([^}]+)\}',s):
  if not (ROOT/n).is_file():errors.append('PDF anexo ausente: '+n)
  pdfs.append(n)
 # Delimitadores de grupo; considerar escapes por número ímpar de barras anteriores.
 level=0
 for i,c in enumerate(s):
  j=i-1
  while j>=0 and s[j]=='\\':j-=1
  if (i-1-j)%2:continue
  if c=='{':level+=1
  if c=='}':level-=1
  if level<0:errors.append('Chave fechada sem abertura: '+rel);break
 if level:errors.append('Grupos desequilibrados: '+rel+' ('+str(level)+')')
 # Avisos de revisão são intencionais e são inventariados separadamente.
 if '??' in s:errors.append('Interrogação dupla literal: '+rel)
 if re.search(r'\b(?:INSERIR|TODO|FIXME)\b',s):errors.append('Instrução editorial ativa: '+rel)
 if '\ufffd' in s:errors.append('Caractere de substituição UTF-8: '+rel)
 # Pares de ambientes no próprio arquivo (inclusões devem abrir/fechar seus ambientes).
 env=[]
 for op,n in re.findall(r'\\(begin|end)\s*\{([^}]+)\}',s):
  if op=='begin':env.append(n)
  elif not env or env.pop()!=n:errors.append('Ambiente fora de sequência: '+rel+' / '+n)
 if env:errors.append('Ambientes abertos: '+rel+' '+str(env))
visit('main.tex')
labels=[];refs=[];cites=[]
for rel,s in texts:
 labels+=re.findall(r'\\label\{([^}]+)\}',s)
 refs+=re.findall(r'\\(?:ref|pageref|autoref|eqref)\*?\{([^}]+)\}',s)
 for c in re.findall(r'\\cite\w*(?:\[[^]]*\])?\{([^}]+)\}',s):cites += [v.strip() for v in c.split(',') if '#' not in v]
for k,n in Counter(labels).items():
 if n>1:errors.append('Rótulo duplicado: '+k)
for r in sorted(set(refs)-set(labels)):errors.append('Referência sem rótulo: '+r)
bib=(ROOT/'FEI-bib/dosecerta-referencias.bib').read_text()
keys=re.findall(r'@\w+\s*\{\s*([^,]+),',bib)
for k,n in Counter(keys).items():
 if n>1:errors.append('Chave BibTeX duplicada: '+k)
for c in sorted(set(cites)-set(keys)):errors.append('Citação sem entrada bibliográfica: '+c)

# Regressões específicas da atualização de 28/11: somente afirmações verificáveis nos fontes.
metadata=(ROOT/'FEI-pre-textual.tex').read_text()
if re.search(r'(?m)^\s*\[\d+\]',metadata):errors.append('Marcador de linha extraída nos metadados')
a=re.search(r'\\autor\{([^}]*)\}',metadata)
if not a:errors.append('Autores não encontrados nos metadados')
else:
 import unicodedata
 names=[v.strip() for v in re.split(r'\\\\',a.group(1)) if v.strip()]
 norm=lambda x:unicodedata.normalize('NFKD',x).encode('ascii','ignore').decode().casefold()
 if len(names)!=5:errors.append('Quantidade ou separação de autores inesperada')
 if names!=sorted(names,key=norm):errors.append('Autores fora da ordem alfabética')
if r'\notafolharosto{}' not in metadata:errors.append('Nota de folha de rosto não está vazia')
up=ROOT/'Capitulos/18_atualizacoes_demo.tex'
if up.exists():
 u=up.read_text()
 if len(re.findall(r'\\caption\{',u))!=3:errors.append('Atualização deve conter três tabelas')
 if '812' not in u or 'não transferida' not in u:errors.append('Ausência do recorte histórico da cobertura MCP')
 if '301 aprovados, 3 falhas reportadas e 1 ignorado' not in u:errors.append('Resultado da API não preservado')
else:errors.append('Seção de atualização de 28/11 ausente')
for f in ['PreTextual/resumo.tex','PreTextual/abstract.tex']:
 t=(ROOT/f).read_text()
 if re.search(r'\b(?:812|777|210|301|270)\b',t):errors.append('Contagem de testes indevida no resumo: '+f)
 if len(t.split())<150 or len(t.split())>520:errors.append('Extensão do resumo fora da faixa esperada: '+f)
 if not ('Conclui-se que' in t or 'therefore' in t):errors.append('Conclusão ausente no resumo: '+f)
for name,t in texts:
 if re.search(r'um paciente por cadastro|cadastro único da integração|configuração mais recente verificada no Foundry',t):errors.append('Afirmação desatualizada de contexto/versão: '+name)


# Proteções de formatação: uma checagem de rótulos NÃO detecta perda do padrão FEI.
main=clean((ROOT/'main.tex').read_text())
packages={}
for match in re.finditer(r'\\usepackage(?:\[[\s\S]*?\])?\{([^}]+)\}',main):
 for name in match.group(1).split(','):packages[name.strip()]=match.start()
for name in ['times','indentfirst','caption','abntex2cite','classe/ABNT6023-10520']:
 if name not in packages:errors.append('Pacote obrigatório do modelo FEI ausente: '+name)
if 'lmodern' in packages:errors.append('Fonte lmodern substitui a família Times do modelo FEI')
if packages.get('abntex2cite',10**9)>packages.get('classe/ABNT6023-10520',-1):errors.append('abntex2cite deve preceder a compatibilização ABNT')
for cmd in ['imprimircapa','imprimirfolhaderosto','folhaderostocontent']:
 if re.search(r'\\renewcommand\s*\{\\'+cmd+r'\}',main):errors.append('Desenho institucional sobrescrito no main: '+cmd)
for required in [r'\renewcommand{\ABNTEXchapterfont}{\rmfamily}',r'\setlength{\parindent}{1.25cm}',
 r'\renewcommand{\ABNTEXchapterfontsize}{\fontsize{12}{12}\bfseries}',
 r'\renewcommand{\ABNTEXsectionfontsize}{\fontsize{12}{12}\normalfont}',
 r'\renewcommand{\ABNTEXsubsectionfontsize}{\fontsize{12}{12}\bfseries}',
 r'\renewcommand{\ABNTEXsubsubsectionfontsize}{\fontsize{12}{12}\bfseries\itshape}',
 r'\renewcommand{\ABNTEXsubsubsubsectionfontsize}{\fontsize{12}{12}\normalfont}']:
 if required not in main:errors.append('Configuração FEI ausente: '+required)
for kind in ['table','figure','quadro']:
 required=r'\captionsetup['+kind+r']{justification=raggedright,singlelinecheck=false,width=\textwidth}'
 if required not in main:errors.append('Legenda não segue o modelo FEI: '+kind)
styles=[]
for _,t in texts:styles+=re.findall(r'\\bibliographystyle\{([^}]+)\}',t)
if styles!=['classe/abntex2-alf-USPSC']:errors.append('Estilo bibliográfico FEI ausente ou duplicado')
cls=clean((ROOT/'classe/USPSC.cls').read_text())
for required in [r'\setlrmarginsandblock{3cm}{2cm}{*}',r'\setulmarginsandblock{3cm}{2cm}{*}',r'\OnehalfSpacing']:
 if required not in cls:errors.append('Geometria ou espaçamento do modelo alterado: '+required)

# Regressões editoriais e numéricas: assegurar a integridade após retirar o calendário.
folha=cls.split(r'\newcommand{\folhaderostocontent}',1)[1].split(r'\newcommand{\imprimirfolhaderostostar}',1)[0]
for token in [r'\hspace*{8cm}',r'\normalfont\normalsize',r'\imprimirpreambulo\par',r'\par\noindent\imprimirorientadorRotulo\space\imprimirorientador\par']:
 if token not in folha:errors.append('Folha de rosto ativa sem ajuste solicitado: '+token)
if r'\orientador[Orientador:]' not in metadata:errors.append('Dois-pontos após Orientador ausentes')
resultado=(ROOT/'Capitulos/15_resultados.tex').read_text()
for token in ['37/40','60/60','30/30','40/40','20/20','17/20','24/30','0/80','204/210','224/240','341/359']:
 if token not in resultado:errors.append('Proporção documentada ausente: '+token)
for name,t in texts:
 if name.startswith(('Capitulos/','PreTextual/','PosTextual/')):
  if re.search(r'(?i)\b(?:pesquisad[oa]|estudad[oa]|desenvolvid[oa]|realizad[oa]) por\b',t):errors.append('Atribuição nominal indesejada: '+name)
  if re.search(r'(?i)\b\d{1,2} de (?:janeiro|fevereiro|março|abril|maio|junho|julho|agosto|setembro|outubro|novembro|dezembro)\b',t):errors.append('Calendário de desenvolvimento remanescente: '+name)
  if re.search(r'&\s*&',t):errors.append('Célula vazia a revisar: '+name)

# A cópia de revisão admite avisos explícitos, nunca referências literais quebradas.
review_notes=[]
for rel,t in texts:
 if rel!='pendencias_dosecerta.tex':
  review_notes += [{'arquivo':rel,'id':key} for key in re.findall(r'\\pendencia\s*\{([^}]+)\}',t)]
for key,n in Counter(v['id'] for v in review_notes).items():
 if n>1:errors.append('Identificador de aviso de revisão duplicado: '+key)
notes_manifest=ROOT/'REVISAO/avisos_revisao_restaurados.json'
if notes_manifest.is_file():
 expected=json.loads(notes_manifest.read_text())['avisos']
 if {(v['arquivo'],v['id']) for v in expected}!={(v['arquivo'],v['id']) for v in review_notes}:errors.append('Inventário de avisos difere das chamadas ativas')
if review_notes:
 if r'\definecolor{DCPendente}{RGB}{180,0,0}' not in main:errors.append('Cor vermelha dos avisos de revisão ausente')
 if r'\PackageError' in clean((ROOT/'pendencias_dosecerta.tex').read_text()):errors.append('Avisos intencionais ainda interrompem a compilação')

report={'checagem':'estatica_apenas','arquivos_tex_ativos':len(seen),'rotulos':len(labels),'chamadas_de_referencia':len(refs),'figuras_incluidas':len(graphics),'pdfs_incluidos':len(pdfs),'chaves_citadas':len(set(cites)),'entradas_bibtex':len(keys),'erros':errors,'compilacao_executada':False,'revisao_visual_do_pdf':False,'copia_de_revisao':True,'quantidade_avisos_revisao':len(review_notes),'avisos_revisao':review_notes,'limitacoes':['A checagem não executa pdfLaTeX/BibTeX.','A existência de rótulos e chaves não substitui a compilação e suas passagens auxiliares.','Não valida medidas, resultados experimentais ou fiação física.'],'arquivos_ativos':seen}
(ROOT/'REVISAO').mkdir(exist_ok=True)
(ROOT/'REVISAO/checagem_estatica.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k!='arquivos_ativos'},ensure_ascii=False,indent=2))
sys.exit(bool(errors))
