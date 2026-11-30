#!/usr/bin/env python3
"""Confere o pacote e aplica a revisão em NOVA cópia local, sem alterar a origem."""
from pathlib import Path, PurePosixPath
import argparse,hashlib,json,shutil,sys
P=Path(__file__).resolve().parent

def gitsha(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def within(a,b):
 try:a.relative_to(b);return True
 except ValueError:return False

def run():
 a=argparse.ArgumentParser(description=__doc__)
 a.add_argument('--origem',type=Path,required=True,help='Pasta do projeto original que contém main.tex')
 a.add_argument('--destino',type=Path,required=True,help='NOVA pasta fora da origem e deste pacote')
 a.add_argument('--aplicar',action='store_true',help='Sem esta opção, apenas verifica; não modifica nada')
 args=a.parse_args();source=args.origem.resolve();dest=args.destino.resolve()
 if not (source/'main.tex').is_file():a.error('A origem precisa conter main.tex')
 if dest.exists() or within(dest,source) or within(source,dest) or within(dest,P) or within(P,dest):
  a.error('O destino deve ser uma pasta nova, separada da origem e do pacote')
 if within(P,source) or within(source,P):a.error('Extraia o pacote fora do projeto original')
 if any(p.is_symlink() for p in source.rglob('*')):a.error('A origem contém links simbólicos; revise antes de copiar')
 manifest=json.loads((P/'MANIFESTO.json').read_text(encoding='utf-8'));errors=[]
 for row in manifest['arquivos']:
  name=row['arquivo'];rel=PurePosixPath(name)
  if rel.is_absolute() or '..' in rel.parts:raise ValueError('Caminho inválido no manifesto')
  payload=P/'Arquivos'/name;old=source/name
  if not payload.is_file() or hashlib.sha256(payload.read_bytes()).hexdigest()!=row['sha256_entregue']:
   errors.append('Falha de integridade do pacote: '+name);continue
  if old.exists():
   if not old.is_file():errors.append('Colisão com pasta: '+name);continue
   b=old.read_bytes()
   if hashlib.sha256(b).hexdigest()!=row['sha256_entregue'] and gitsha(b)!=row['git_blob_sha1_original']:
    errors.append('Arquivo diverge da base conferida; integração manual necessária: '+name)
  elif row['git_blob_sha1_original'] is not None:
   errors.append('Arquivo original ausente: '+name)
 if errors:raise ValueError('\n'.join(errors))
 print('Integridade do pacote e compatibilidade dos arquivos a atualizar: OK.')
 print('Isto não comprova completude de todos os recursos originais nem compilação do PDF.')
 if not args.aplicar:
  print('Nada alterado. Para criar a nova cópia, repita acrescentando --aplicar.');return
 shutil.copytree(source,dest,ignore=shutil.ignore_patterns('.git','__pycache__'))
 for row in manifest['arquivos']:
  target=dest/row['arquivo'];target.parent.mkdir(parents=True,exist_ok=True)
  shutil.copy2(P/'Arquivos'/row['arquivo'],target)
 report=dest/'REVISAO'/'entrega_incremental_20261130';report.mkdir(parents=True,exist_ok=True)
 for name in ['MANIFESTO.json','LEIA-ME.txt','INVENTARIO_GIT_BASE.json']:
  shutil.copy2(P/name,report/name)
 shutil.copytree(P/'Validacao',report/'Validacao',dirs_exist_ok=True)
 print('Nova cópia corrigida criada em:',dest)
 print('Origem preservada. Nenhum upload, commit ou exclusão foi executado.')
 print('Compile main.tex em pdfLaTeX e revise visualmente o PDF antes de entregar.')
if __name__=='__main__':
 try:run()
 except (ValueError,OSError) as exc:print(str(exc),file=sys.stderr);sys.exit(2)
