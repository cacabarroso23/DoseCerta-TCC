#!/usr/bin/env python3
"""Integridade estática dos fontes. Não executa TeX e não certifica o PDF."""
from pathlib import Path
from collections import Counter
import argparse,json,re,sys
from auditar_citacoes import active_texts,bibliography_files,parse_bib
ROOT=Path(__file__).resolve().parent

def clean(s):return re.sub(r'(?<!\\)%[^\n]*','',s)
def unescaped(s,i):
    n=0;i-=1
    while i>=0 and s[i]=='\\':n+=1;i-=1
    return n%2==0

def check(inventory=None):
    errors=[];notes=[];graphics=[];pdfs=[];labels=[];refs=[];cites=[]
    known=set()
    if inventory:
        x=json.loads(Path(inventory).read_text(encoding='utf-8'))
        known={e['path'] for e in x['tree'] if e['type']=='blob'}
    def exists(name):return (ROOT/name).is_file() or name in known
    try:texts=active_texts()
    except (OSError,ValueError,RecursionError) as ex:return {'erros':[str(ex)],'compilacao_executada':False}
    for rel,s in texts:
        if '??' in s or '\ufffd' in s:errors.append('Marcador não resolvido ou caractere de substituição: '+rel)
        if re.search(r'\b(?:INSERIR|TODO|FIXME)\b',s):errors.append('Instrução editorial ativa: '+rel)
        if re.search(r'\\pendencia\s*\{',s):errors.append('Aviso editorial ativo: '+rel)
        if r'\citeyearpar{' in s:errors.append('Comando incompatível citeyearpar: '+rel)
        depth=0
        for i,c in enumerate(s):
            if c in '{}' and unescaped(s,i):
                depth+=1 if c=='{' else -1
                if depth<0:errors.append('Chave fechada sem abertura: '+rel);break
        if depth:errors.append('Grupos desequilibrados: '+rel)
        env=[]
        for op,name in re.findall(r'\\(begin|end)\s*\{([^}]+)\}',s):
            if op=='begin':env.append(name)
            elif not env or env.pop()!=name:errors.append('Ambiente fora de sequência: '+rel+'/'+name)
        if env:errors.append('Ambientes abertos: '+rel)
        for name in re.findall(r'\\includegraphics(?:\[[^]]*\])?\s*\{([^}]+)\}',s):
            graphics.append(name)
            if not any(exists(name+ext) for ext in ['','.png','.jpg','.jpeg','.pdf']):errors.append('Figura ausente: '+name)
        for name in re.findall(r'\\includepdf(?:\[[^]]*\])?\s*\{([^}]+)\}',s):
            pdfs.append(name)
            if not exists(name):errors.append('PDF anexo ausente: '+name)
        labels.extend(re.findall(r'\\label\{([^}]+)\}',s))
        refs.extend(re.findall(r'\\(?:ref|pageref|autoref|eqref)\*?\{([^}]+)\}',s))
        for names in re.findall(r'\\cite\w*(?:\[[^]]*\])?\{([^}]+)\}',s):cites.extend(n.strip() for n in names.split(',') if '#' not in n)
    for k,n in Counter(labels).items():
        if n>1:errors.append('Rótulo duplicado: '+k)
    errors.extend('Referência sem rótulo: '+r for r in sorted(set(refs)-set(labels)))
    entries=[]
    for p in bibliography_files():entries.extend(parse_bib(p.read_text(encoding='utf-8')))
    keys=[e['key'] for e in entries]
    for k,n in Counter(keys).items():
        if n>1:errors.append('Chave bibliográfica duplicada: '+k)
    errors.extend('Citação sem entrada bibliográfica: '+c for c in sorted(set(cites)-set(keys)))
    main=clean((ROOT/'main.tex').read_text(encoding='utf-8'))
    for file,token in [('agradecimentos',r'\begin{agradecimentos}'),('dedicatoria',r'\begin{dedicatoria}'),('epigrafe',r'\begin{epigrafe}')]:
        rel='PreTextual/'+file+'.tex'
        if r'\input{PreTextual/'+file+'}' not in main:errors.append('Elemento pré-textual não incluído: '+file)
        text=clean((ROOT/rel).read_text(encoding='utf-8'))
        if token not in text or len(text)<200:errors.append('Elemento pré-textual vazio/incompleto: '+file)
    if r'\input{PreTextual/pendencias_revisao}' in main:errors.append('Página de revisão reativada.')
    if r'\input{pendencias_dosecerta}' in main:errors.append('Avisos editoriais reativados.')
    if main.count(r'\bibliographystyle{classe/abntex2-alf-USPSC}')!=1:errors.append('Estilo bibliográfico ausente/duplicado.')
    bst=(ROOT/'classe/abntex2-alf-USPSC.bst').read_text(encoding='utf-8')
    for token in ['"\\bibitem[{" write$','"\\hiddenbibitem[{" write$']:
        if token not in bst:errors.append('Rótulo bibliográfico desprotegido: '+token)
    if '"{"t' in bst:errors.append('Literal inválido no estilo BibTeX.')
    if '\\mathrm{Acurácia}' in '\n'.join(t for _,t in texts) or '\\mathrm{Precisão}' in '\n'.join(t for _,t in texts):errors.append('Texto acentuado em modo matemático.')
    for file in ['PENDENCIAS_ABERTAS.json','pendencias.json']:
        if json.loads((ROOT/file).read_text(encoding='utf-8')):errors.append('Registro editorial desatualizado: '+file)
    return {'tipo':'integridade_estatica','arquivos_tex_ativos':len(texts),'rotulos':len(labels),'chamadas_de_referencia':len(refs),'figuras_incluidas':len(graphics),'pdfs_incluidos':len(pdfs),'chaves_citadas':len(set(cites)),'entradas_bibtex':len(keys),'avisos_editoriais_ativos':0,'erros':errors,'compilacao_executada':False,'revisao_visual_do_pdf':False,'recursos_verificados_por':'caminhos no commit Git de referência (sem leitura dos bytes)' if inventory else 'existência no disco local','arquivos_ativos':[f for f,_ in texts],'limites':['Não executa LaTeX/BibTeX nem inspeciona paginação ou o conteúdo visual de imagens.','Não valida ensaios, medições ou segurança clínica.']}

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--inventario-git',help='Inventário externo da árvore Git para checagem de caminhos sem baixar imagens; identificado explicitamente no relatório.')
    args=ap.parse_args();report=check(args.inventario_git)
    out=ROOT/'REVISAO/correcao_20261130/checagem_estatica.json';out.parent.mkdir(parents=True,exist_ok=True);out.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in report.items() if k!='arquivos_ativos'},ensure_ascii=False,indent=2));return bool(report['erros'])
if __name__=='__main__':sys.exit(main())
