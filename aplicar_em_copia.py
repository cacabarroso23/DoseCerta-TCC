#!/usr/bin/env python3
"""Aplica o pacote em NOVA cópia local. Nunca escreve na origem nem apaga arquivos."""
from pathlib import Path
import argparse, hashlib, json, re, shutil
PACKAGE = Path(__file__).resolve().parent
IDS = {'MET01-ACEITE', 'MET02-VERSOES', 'MET03-IA', 'REQ02', 'BE03-SEGURANCA', 'BE02-AGENDA', 'IMG-FONTES'}
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def entries(text):
    found = {}
    for m in re.finditer(r'(?m)^\s*@\w+\s*\{\s*([^,\s]+)\s*,', text):
        start = text.index('{', m.start()); depth = 1; i = start + 1
        while depth and i < len(text):
            if text[i] == '\\': i += 2; continue
            if text[i] == '{': depth += 1
            elif text[i] == '}': depth -= 1
            i += 1
        if depth: raise ValueError('Entrada BibTeX não balanceada: ' + m.group(1))
        if m.group(1) in found: raise ValueError('Chave duplicada: ' + m.group(1))
        found[m.group(1)] = (m.start(), i, text[m.start():i])
    return found

def clean_notices(text, ids=IDS):
    spans=[]
    for m in re.finditer(r'\\pendencia\{([^{}]+)\}\{', text):
        if m.group(1) not in ids: continue
        i=m.end(); depth=1
        while depth and i<len(text):
            if text[i]=='\\': i+=2; continue
            if text[i]=='{': depth+=1
            elif text[i]=='}': depth-=1
            i+=1
        if depth: raise ValueError('Pendência não balanceada')
        spans.append((m.start(),i))
    for start,end in reversed(spans): text=text[:start]+text[end:]
    return text

def prepare(source):
    manifest=json.loads((PACKAGE/'REVISAO/arquivos_corrigidos.json').read_text())
    for row in manifest:
        p=source/row['arquivo']
        if not p.is_file() or sha(p) not in {row['sha256_original'],row['sha256_corrigido']}:
            raise ValueError('Arquivo diferente da base conferida; não sobrescrever: '+str(p))
        if sha(PACKAGE/row['arquivo'])!=row['sha256_corrigido']:
            raise ValueError('Pacote alterado: '+row['arquivo'])
    refs=source/'referencias.tex'
    if not refs.is_file(): raise ValueError('referencias.tex ausente; identificar a bibliografia ativa antes de integrar')
    names=[]
    for group in re.findall(r'\\bibliography\s*\{([^}]+)\}',refs.read_text(encoding='utf-8-sig')):
        names.extend(n.strip() for n in group.split(','))
    bibs=[Path(n if n.endswith('.bib') else n+'.bib') for n in names]
    target=Path('FEI-bib/dosecerta-referencias.bib')
    if target not in bibs: raise ValueError('Base bibliográfica ativa diferente da esperada; integração manual necessária')
    new=entries((PACKAGE/'FEI-bib/fontes_imagens_conferidas.bib').read_text())
    updates={}
    for relative in bibs:
        p=(source/relative).resolve()
        if not p.is_relative_to(source): raise ValueError('Bibliografia fora do projeto')
        text=p.read_text(encoding='utf-8-sig'); old=entries(text)
        for start,end,_ in sorted((old[k] for k in new if k in old),reverse=True): text=text[:start]+text[end:]
        if relative==target: text+='\n\n'+'\n\n'.join(e[2] for e in new.values())+'\n'
        entries(text); updates[relative]=text
    result=source/'Capitulos/15_resultados.tex'
    if not result.is_file() or result.stat().st_size<10000:
        raise ValueError('Capítulo de resultados ausente ou incompleto; não integrar sobre esse arquivo')
    return manifest,updates

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--origem',required=True,type=Path)
    p.add_argument('--destino',required=True,type=Path)
    p.add_argument('--aplicar',action='store_true',help='Sem esta opção, somente verifica a origem')
    args=p.parse_args(); source=args.origem.resolve(); dest=args.destino.resolve()
    if not (source/'main.tex').is_file(): p.error('A origem precisa ser a raiz que contém main.tex')
    if dest.exists() or dest.is_relative_to(source) or source.is_relative_to(dest) or dest.is_relative_to(PACKAGE):
        p.error('Use um destino NOVO e fora da origem e do pacote')
    if any(x.is_symlink() for x in source.rglob('*')): p.error('Há links simbólicos; revisar antes de copiar')
    manifest,updates=prepare(source)
    print('Verificação concluída: 8 capítulos e bibliografia ativa compatíveis.')
    if not args.aplicar:
        print('Nada alterado. Acrescente --aplicar para criar e revisar a nova cópia.'); return
    shutil.copytree(source,dest,ignore=shutil.ignore_patterns('.git','__pycache__'))
    for row in manifest:
        shutil.copy2(PACKAGE/row['arquivo'],dest/row['arquivo'])
    for relative,text in updates.items(): (dest/relative).write_text(text,encoding='utf-8')
    for folder in ['Figuras/FotosRecortadas','Figuras/Validacao20261126','Dados/validacao20261129']:
        shutil.copytree(PACKAGE/folder,dest/folder,dirs_exist_ok=True)
    shutil.copy2(PACKAGE/'Capitulos/15b_reteste_rede_20261129.tex',dest/'Capitulos/15b_reteste_rede_20261129.tex')
    for folder in ['Capitulos','PreTextual','PosTextual']:
        for f in (dest/folder).rglob('*.tex'):
            old=f.read_text(encoding='utf-8-sig'); new=clean_notices(old)
            if new!=old: f.write_text(new,encoding='utf-8')
    f=dest/'Capitulos/15_resultados.tex'; text=f.read_text(encoding='utf-8-sig')
    if r'\input{Capitulos/15b_reteste_rede_20261129}' not in text:
        # Mantém o capítulo ATUAL da cópia local; nunca usa a recuperação incompleta.
        text+='\n\\section{Complemento dos retestes de 29 de novembro de 2026}\n\\input{Capitulos/15b_reteste_rede_20261129}\n'
        f.write_text(text,encoding='utf-8')
    print('Cópia criada:',dest)
    print('A origem foi preservada. Não houve commit, upload ou exclusão.')
    print('REVISAR as afirmações históricas dos capítulos 12, 15, 16 e 17 e compilar antes de entregar.')
if __name__=='__main__': main()
