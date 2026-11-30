#!/usr/bin/env python3
"""Compila em cópia isolada; não apaga fontes, evidências ou PDFs anteriores."""
from pathlib import Path
import hashlib,json,re,shutil,subprocess,sys,tempfile
from datetime import datetime
ROOT=Path(__file__).resolve().parent
AUX={'aux','bbl','blg','toc','lof','lot','loq','out','log','idx','ilg','ind','fls','fdb_latexmk','synctex.gz'}

def ignored(folder,names):
    return [n for n in names if n in {'.git','__pycache__','REVISAO'} or n.startswith('_compilacao_')
            or any(n.endswith('.'+ext) for ext in AUX) or (Path(folder)==ROOT and n=='main.pdf')]

def problems(log,blg=''):
    checks=[('Erro LaTeX',r'(?m)^!|LaTeX Error:|Undefined control sequence|Fatal error|Emergency stop'),
            ('Citação/referência indefinida ou duplicada',r'There were undefined|Citation[^\r\n]*undefined|Reference[^\r\n]*undefined|multiply[- ]defined'),
            ('Referências ainda pedem nova passagem',r'Label\(s\) may have changed|Rerun to get|Rerun to get outlines'),
            ('Caractere ausente ou texto em modo matemático',r'Missing character:|invalid in math mode')]
    result=[name for name,pat in checks if re.search(pat,log,re.I)]
    if re.search(r"I (?:couldn.t open|found no)|I was expecting|Repeated entry|Warning--I didn.t find a database entry|can't follow a literal|empty literal stack|[1-9][0-9]* error messages?",blg,re.I):result.append('Erro bibliográfico no main.blg')
    return result

def state(build):
    return tuple((ext,hashlib.sha256((build/('main.'+ext)).read_bytes()).hexdigest())
                 for ext in ['aux','toc','lof','lot','loq','out'] if (build/('main.'+ext)).is_file())

def main():
    tex=shutil.which('pdflatex');bib=shutil.which('bibtex')
    if not tex or not bib:
        print('pdfLaTeX e BibTeX precisam estar instalados e disponíveis no PATH. Nenhum arquivo foi alterado.');return 2
    build=Path(tempfile.mkdtemp(prefix='_compilacao_',dir=ROOT))
    shutil.copytree(ROOT,build,dirs_exist_ok=True,ignore=ignored)
    # Even a custom TEXINPUTS cannot reintroduce a stale main.bbl on the first pass.
    (build/'main.bbl').write_text('% Bibliografia inicial vazia; sera regenerada pelo BibTeX.\n',encoding='ascii')
    args=[tex,'-interaction=nonstopmode','-halt-on-error','-file-line-error','-no-shell-escape','main.tex']
    report={'compilacao_executada':False,'bibtex_executado':False,'auxiliares_estaveis':False,'passagens_latex':0,'erros':[],'revisao_visual_executada':False}
    try:
        def latex():
            report['compilacao_executada']=True;report['passagens_latex']+=1
            subprocess.run(args,cwd=build,check=True)
        latex();report['bibtex_executado']=True
        result=subprocess.run([bib,'main'],cwd=build)
        if result.returncode not in (0,1):raise RuntimeError('BibTeX falhou. Consulte main.blg na pasta isolada.')
        previous=None
        for _ in range(6):
            latex();current=state(build)
            if current==previous:report['auxiliares_estaveis']=True;break
            previous=current
        log=(build/'main.log').read_text(encoding='utf-8',errors='replace')
        blg=(build/'main.blg').read_text(encoding='utf-8',errors='replace')
        report['erros']+=problems(log,blg)
        if not report['auxiliares_estaveis']:report['erros'].append('Auxiliares não estabilizaram.')
        if not (build/'main.pdf').is_file():report['erros'].append('PDF ausente.')
        if not (build/'main.bbl').is_file() or r'\bibitem' not in (build/'main.bbl').read_text(errors='replace'):report['erros'].append('Bibliografia sem entradas.')
        for ext in ['toc','lof','lot','loq']:
            p=build/('main.'+ext)
            if not p.is_file() or r'\contentsline' not in p.read_text(errors='replace'):report['erros'].append('Lista/sumário ausente ou vazio: '+ext)
        report['avisos_de_caixa']=re.findall(r'(?:Overfull|Underfull) \\[hv]box[^\r\n]*',log)
        report['limite']='Compilação sem erros não equivale à revisão visual. Avisos de caixa são registrados, não ocultados.'
        if report['erros']:raise RuntimeError('; '.join(report['erros']))
        stamp=datetime.now().strftime('%Y%m%d_%H%M%S_%f')
        history=ROOT/'REVISAO'/'compilacoes_anteriores'/stamp
        outputs=['main.pdf']+['main.'+e for e in AUX]
        old=[name for name in outputs if (ROOT/name).is_file()]
        if old:
            history.mkdir(parents=True,exist_ok=False)
            for name in old:shutil.copy2(ROOT/name,history/name)
        for name in outputs:
            if (build/name).is_file():shutil.copy2(build/name,ROOT/name)
        report['pdf_publicado']=True
        print('PDF gerado: main.pdf. Arquivos anteriores preservados em REVISAO/compilacoes_anteriores.')
        print('Confira visualmente tabelas, figuras, margens, agradecimentos e epígrafe. Não há aceite visual automático.')
        return 0
    except (subprocess.CalledProcessError,RuntimeError,OSError) as exc:
        report['erros'].append(str(exc));report['pdf_publicado']=False
        print('Falha: '+str(exc));print('O main.pdf anterior foi preservado. Consulte '+str(build));return 1
    finally:
        (build/'CHECAGEM_COMPILACAO.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

if __name__=='__main__':sys.exit(main())
