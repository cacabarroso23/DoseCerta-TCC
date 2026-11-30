#!/usr/bin/env python3
"""Audita os fontes bibliográficos e a redação de chamadas; não executa TeX/BibTeX."""
from pathlib import Path
from collections import Counter
import re,json,sys
ROOT=Path(__file__).resolve().parent

def parse_bib(text):
    """Leitor de entradas BibTeX com campos delimitados por chaves ou aspas."""
    entries=[];pos=0
    def skip(i):
        while i<len(text) and (text[i].isspace() or text[i]==','):i+=1
        return i
    while True:
        m=re.search(r'(?m)^\s*@([A-Za-z]+)\s*\{\s*([^,\s]+)\s*,',text[pos:])
        if not m:break
        typ,key=m[1],m[2];i=pos+m.end();fields={}
        while True:
            i=skip(i)
            if i>=len(text):raise ValueError('Entrada sem fechamento: '+key)
            if text[i]=='}':i+=1;break
            fm=re.match(r'([A-Za-z][A-Za-z0-9_-]*)\s*=\s*',text[i:])
            if not fm:raise ValueError('Campo inválido em '+key+': '+text[i:i+40])
            field=fm[1].lower();i+=fm.end();start=i
            if text[i]=='{':
                level=1;i+=1;start=i
                while level and i<len(text):
                    if text[i]=='\\':i+=2;continue
                    if text[i]=='{':level+=1
                    if text[i]=='}':level-=1
                    i+=1
                if level:raise ValueError('Campo sem fechamento: '+key+'/'+field)
                value=text[start:i-1]
            elif text[i]=='"':
                i+=1;start=i
                while i<len(text) and text[i]!='"':
                    i+=2 if text[i]=='\\' else 1
                if i>=len(text):raise ValueError('Aspas sem fechamento: '+key+'/'+field)
                value=text[start:i];i+=1
            else:
                while i<len(text) and text[i] not in ',}':i+=1
                value=text[start:i].strip()
            if field in fields:raise ValueError('Campo duplicado: '+key+'/'+field)
            fields[field]=value
        entries.append({'type':typ.lower(),'key':key,'fields':fields});pos=i
    return entries

def active_texts():
    found=[];seen=set()
    def visit(name):
        p=ROOT/name
        if not p.suffix:p=p.with_suffix('.tex')
        if p in seen:return
        seen.add(p)
        text=re.sub(r'(?<!\\)%[^\n]*','',p.read_text())
        found.append((str(p.relative_to(ROOT)),text))
        for child in re.findall(r'\\input\s*\{([^}]+)\}',text):
            if '#' not in child:visit(child)
    visit('main.tex');return found

def bibliography_files():
    paths=[]
    for _,text in active_texts():
        for names in re.findall(r'\\bibliography\{([^}]+)\}',text):
            for name in names.split(','):
                p=ROOT/name.strip()
                if p.suffix!='.bib':p=p.with_suffix('.bib')
                if p not in paths:paths.append(p)
    return paths

def avaliar_padroes_editoriais(file,text):
    errors=[]
    if not file.startswith(('Capitulos/','PosTextual/','PreTextual/')):return errors
    if re.search(r'\.[ \t]*(?:\n[ \t]*)?\\cite(?:\[[^]]*\])?\{',text):errors.append('Citação solta após ponto: '+file)
    if re.search(r'(?m)^\s*\\cite(?:\[[^]]*\])?\{',text):errors.append('Chamada parentética isolada no início da linha: '+file)
    if re.search(r'Instituto Brasileiro de Geografia e Estatística\s*\\cite(?:online)?\{IBGE2023\}',text):errors.append('Autor institucional repetido: '+file)
    if '<cite>' in text or 'citation_' in text:errors.append('Marcador de pesquisa vazou para o LaTeX: '+file)
    if r'\citeyearpar{' in text:errors.append('Comando citeyearpar incompatível com o pacote utilizado: '+file)
    return errors

def audit():
    errors=[];entries=[]
    for p in bibliography_files():entries.extend(parse_bib(p.read_text(encoding='utf-8')))
    bykey={e['key']:e for e in entries}
    for key,n in Counter(e['key'] for e in entries).items():
        if n>1:errors.append('Chave duplicada: '+key)
    cites=[];narrative=0;parenthetical=0
    for file,text in active_texts():
        for m in re.finditer(r'\\(citeonline|cite|citeauthor|citeyear|citeyearpar)(?:\[[^]]*\])?\{([^}]+)\}',text):
            if '#' in m[2]:continue
            cites += [{'arquivo':file,'comando':m[1],'chave':key.strip()} for key in m[2].split(',')]
            narrative+=m[1]=='citeonline';parenthetical+=m[1]=='cite'
        errors.extend(avaliar_padroes_editoriais(file,text))
    for key in sorted({c['chave'] for c in cites}):
        if key not in bykey:errors.append('Chave sem referência: '+key);continue
        e=bykey[key];f=e['fields']
        for field in ['title','year']:
            if not f.get(field):errors.append('Referência sem '+field+': '+key)
        if not any(f.get(v) for v in ['author','organization','editor']):errors.append('Autoria não identificada: '+key)
        if f.get('url') and not re.fullmatch(r'\d{1,2} [a-zç]{3}\. \d{4}',f.get('urlaccessdate','')):errors.append('Data de acesso inválida/ausente: '+key)
        if e['type']=='article' and not f.get('journal'):errors.append('Periódico ausente: '+key)
        if 'doi' in f and (f['doi'].startswith('http') or not f['doi'].startswith('10.')):errors.append('DOI inválido: '+key)
    main=(ROOT/'main.tex').read_text()
    bst=(ROOT/'classe/abntex2-alf-USPSC.bst').read_text()
    if not re.search(r"#1\s+'abnt\.cite\.style\s*:=\s*%default norm version for NBR10520\s*:\s*2023",bst):errors.append('Estilo autor-data NBR 10520:2023 não explícito no BST institucional')
    report={'tipo':'auditoria_estatica_citacoes_abnt','entradas_bibtex':len(entries),'chaves_citadas':len({c['chave'] for c in cites}),'chamadas_narrativas':narrative,'chamadas_parenteticas':parenthetical,'erros':errors,'compilacao_executada':False,'limites':['Não executa LaTeX/BibTeX nem inspeciona PDF.','Não equivale a revisão independente de todas as fontes e dos dados experimentais.','Datas e informações ausentes não são inventadas; material sem data identificada é explicitado.'],'chamadas':cites}
    (ROOT/'REVISAO/correcao_20261130').mkdir(parents=True,exist_ok=True)
    (ROOT/'REVISAO/correcao_20261130/auditoria_citacoes_abnt.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k!='chamadas'},ensure_ascii=False,indent=2))
    return bool(errors)
if __name__=='__main__':sys.exit(audit())
