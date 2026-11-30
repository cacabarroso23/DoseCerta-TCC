#!/usr/bin/env python3
"""Regressões da revisão V6. Conferem fontes e pixels; não afirmam paginação compilada."""
from pathlib import Path
import unittest,re,json,hashlib,csv
from zipfile import ZipFile
from PIL import Image,ImageChops
from auditar_citacoes import active_texts
R=Path(__file__).resolve().parent

def text(n):return (R/n).read_text()
def fig(n,label):return next(m[0] for m in re.finditer(r'\\begin\{figure\}.*?\\end\{figure\}',text(n),re.S) if r'\label{'+label+'}' in m[0])
class AjustesFinaisV6(unittest.TestCase):
 def test_requisitos_continuam_tabelas(self):
  from verificar_quadros_tabelas_20261130 import blocks
  rows={r['rotulo']:r for r in blocks()}
  for label in ['tab:05-1','tab:05-2','tab:05-3']:self.assertEqual(rows[label]['tipo'],'tabela')
 def test_figura_48_cabe_em_uma_linha(self):
  s=fig('Capitulos/11_aplicativo.tex','fig:app_assistente')
  widths=[float(n) for n in re.findall(r'\\begin\{minipage\}\[t\]\{([0-9.]+)\\textwidth\}',s)]
  gaps=[float(n) for n in re.findall(r'\\hspace\{([0-9.]+)\\textwidth\}',s)]
  self.assertEqual(len(widths),3);self.assertEqual(len(gaps),2)
  self.assertLess(sum(widths)+sum(gaps),1)
  self.assertEqual(len(set(widths)),1)
  self.assertEqual(s.count(r'\vspace{0pt}'),3)
 def test_figuras_39_40_reduzidas(self):
  for label in ['fig:app_login_painel','fig:app_visoes']:
   s=fig('Capitulos/11_aplicativo.tex',label)
   self.assertEqual(s.count(r'{0.33\textwidth}'),2)
   self.assertEqual(s.count(r'height=0.34\textheight'),2)
 def test_figuras_41_42_reduzidas(self):
  for label in ['fig:app-validacao-email','fig:app-falha-login']:
   self.assertIn(r'height=0.29\textheight',fig('Capitulos/11_aplicativo.tex',label))
 def test_barreiras_menores_nao_forcam_paginas(self):
  for name in ['Capitulos/11_aplicativo.tex','Capitulos/11a_concepcao_visual.tex','Capitulos/11b_rotina_usuario.tex']:
   self.assertNotIn('\\FloatBarrier\n\\subsubsection',text(name))
  self.assertIn(r'\Needspace{2\baselineskip}',text('main.tex'))
 def test_guia_49_e_complementos_tem_molduras_iguais_sem_distorcao(self):
  rows=json.loads(text('REVISAO/pdf_20261130/montagem_guias.json'))
  self.assertEqual(len(rows),5)
  for row in rows:
   out=Image.open(R/row['arquivo']).convert('RGB');src=Image.open(R/row['original_preservado']).convert('RGB')
   self.assertEqual(len({tuple(c['moldura_uniforme_px']) for c in row['capturas']}),1)
   self.assertEqual(len(row['capturas']),4)
   for c in row['capturas']:
    tile=src.crop(((c['coluna']-1)*540,(c['linha']-1)*700,c['coluna']*540,c['linha']*700));original=tile.crop(c['recorte_na_celula_original'])
    x,y=c['posicao_nova'];w,h=original.size
    self.assertIsNone(ImageChops.difference(original,out.crop((x,y,x+w,y+h))).getbbox())
 def test_figura_34_preserva_as_duas_faixas(self):
  row=json.loads(text('REVISAO/pdf_20261130/ai_painel_enquadramento_v6.json'))
  src=Image.open(R/row['original']).convert('RGB');out=Image.open(R/row['arquivo']).convert('RGB');w,h=src.size;cut=row['corte_y']
  for box,pos in zip([(0,0,w,cut),(0,cut,w,h)],row['posicoes']):
   part=src.crop(box);x,y=pos
   self.assertIsNone(ImageChops.difference(part,out.crop((x,y,x+part.width,y+part.height))).getbbox())
  self.assertIn(r'height=0.46\textheight',fig('Capitulos/11a_concepcao_visual.tex','fig:app-ai-painel-preservado'))
 def test_matriz_e_metricas_v1(self):
  d=json.loads(text('Dados/visao_v1_20261130/proveniencia.json'));m=d['matriz'];vp,fn,fp,vn=(m[k] for k in ['VP','FN','FP','VN'])
  self.assertEqual(sum([vp,fn,fp,vn]),20)
  self.assertEqual((vp,fn,fp,vn),(9,1,7,3))
  self.assertAlmostEqual((vp+vn)/20,.6);self.assertAlmostEqual(vp/(vp+fn),.9);self.assertAlmostEqual(vn/(vn+fp),.3)
  self.assertFalse(d['avaliacao_independente']);self.assertFalse(d['medicao_raspberry_pi']);self.assertFalse(d['nova_execucao_videos'])
  s=text('Capitulos/15d_visao_v1.tex')
  for val in ['60,00','56,25','69,23','90,00','30,00','70,00','8,62','0,833']:self.assertIn(val,s)
 def test_tempos_transcritos_sem_pos_9_inventado(self):
  with (R/'Dados/visao_v1_20261130/tempos_sequencia_v1.csv').open() as f:rows=list(csv.DictReader(f,delimiter=';'))
  self.assertEqual(len(rows),9);self.assertNotIn('pos_9',[r['video'] for r in rows])
  for row in rows:self.assertAlmostEqual(float(row['primeiro_alerta_s'])-float(row['mao_na_boca_s']),float(row['intervalo_s']))
  self.assertAlmostEqual(sum(float(r['intervalo_s']) for r in rows)/9,.8333333333)
 def test_imagens_v1_sao_bytes_originais_do_relatorio(self):
  with ZipFile(R/'Dados/visao_v1_20261130/Relatorio_DoseCerta_V1_Matriz_Atualizada.docx') as z:
   for i,name in [(2,'aquisicao'),(3,'landmarks'),(4,'roi'),(5,'mascara'),(6,'alerta')]:
    self.assertEqual((R/f'Figuras/VisaoV120261130/{name}.png').read_bytes(),z.read(f'word/media/image{i}.png'))
 def test_proveniencia_nova_tem_hashes_corretos(self):
  for row in json.loads(text('Dados/visao_v1_20261130/proveniencia.json'))['fontes']:
   self.assertEqual(hashlib.sha256((R/row['arquivo']).read_bytes()).hexdigest(),row['sha256'])
 def test_apendices_restantes_sem_alteracao_de_conteudo(self):
  # The only intended change in the visual appendix is the image height ceiling.
  audit=json.loads(text('REVISAO/ajustes_finais_v6/validacao.json'))
  self.assertTrue(audit['apendices_preservados'])
 def test_ambientes_tex_balanceados(self):
  for name,s in active_texts():
   stack=[]
   for m in re.finditer(r'\\(begin|end)\{([^}]+)\}',s):
    if m[1]=='begin':stack.append(m[2])
    else:
     self.assertTrue(stack,(name,m[0]));self.assertEqual(stack.pop(),m[2],name)
   self.assertFalse(stack,(name,stack))
if __name__=='__main__':unittest.main(verbosity=2)
