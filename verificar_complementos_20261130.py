#!/usr/bin/env python3
"""Regressões documentais de 30/11. Não executa TeX nem ensaios físicos."""
from pathlib import Path
import unittest,json,csv,hashlib,re,collections,sys
R=Path(__file__).resolve().parent
sys.path.insert(0,str(R))
from auditar_citacoes import active_texts

def text(name):return (R/name).read_text(encoding='utf-8')
def rows(name):
 with (R/name).open(encoding='utf-8-sig', newline='') as stream:
  return list(csv.DictReader(stream,delimiter=';'))

class Complementos(unittest.TestCase):
 def test_matriz_vinte_cinco_requisitos(self):
  actual=rows('Dados/complementos20261130/matriz_requisito_teste_evidencia.csv')
  req=set(re.findall(r'(?:RF|RNF)\d+(?:-[A-Z]+)?(?=\s*&)',text('Capitulos/05_requisitos.tex').replace(r'\allowbreak{}','')))
  self.assertEqual(len(actual),25);self.assertEqual({r['requisito'] for r in actual},req)
 def test_casos_unicos_no_registro_de_auditoria(self):
  rs=rows('Dados/complementos20261130/matriz_requisito_teste_evidencia.csv')
  cases=[r['caso'].split(':')[0] for r in rs]
  self.assertEqual(cases,[f'T{i:02}' for i in range(1,26)])
  for r in rs:self.assertTrue(r['evidencia'] and r['alcance_e_limite'])
  self.assertIn(r'\label{sec:verificacao-requisitos}',text('PosTextual/apendices.tex'))
  self.assertNotIn('tab:ap-matriz',text('PosTextual/apendices.tex'))
 def test_evidencias_existem(self):
  for r in rows('Dados/complementos20261130/matriz_requisito_teste_evidencia.csv'):
   for name in r['arquivos_evidencia'].split(' | '):
    with self.subTest(req=r['requisito'],path=name):self.assertTrue((R/name).exists())
 def test_catalogo_e_hashes(self):
  catalog=json.loads(text('Dados/complementos20261130/catalogo_evidencias.json'))
  self.assertEqual(set(catalog),{f'E{i:02}' for i in range(1,7)})
  for item in json.loads(text('Dados/complementos20261130/proveniencia_evidencias.json')):
   with self.subTest(path=item['arquivo']):
    p=R/item['arquivo'];self.assertTrue(p.exists())
    if item['tipo']=='arquivo':self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(),item['sha256'])
 def test_capturas_originais_intactas(self):
  for name,expected in [('acesso_negado_email.png','6b4ff689513d4af625d0c529397a2f5e830b5bc1f493c875728b69434ef2394e'),('acesso_negado_login.png','27802a335267613264a633a6dff88d3e3a1acb6af2e80c19d039f43b7ff6f215')]:
   self.assertEqual(hashlib.sha256((R/'Figuras/complementos20261130'/name).read_bytes()).hexdigest(),expected)
 def test_firmware_documento_original(self):
  p=R/'Dados/complementos20261130/DoseCerta_Software_e_Firmware.docx'
  self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(),'bf3e29e26bcf4b51457f58cfa40b280b1e7011c311e819e0fba9fc2acbf09407')
 def test_doses_denominadores_por_versao(self):
  data=rows('Dados/validacao20261130/eficacia_doses_28-29_11.csv');groups=collections.defaultdict(list)
  for r in data:
   if r['versao'] in ['0.9.6','0.9.7','0.9.8'] and int(r['esperado'])>0:groups[r['versao']].append(r)
  got={v:(sum(r['correto']=='sim' for r in rs),len(rs)) for v,rs in groups.items()}
  self.assertEqual(got,{'0.9.6':(5,7),'0.9.7':(4,6),'0.9.8':(9,9)})
  self.assertEqual(sum(sum(r['correto']=='sim' for r in rs) for rs in groups.values()),18)
  self.assertEqual(sum(int(r['comprimidos_saida']) for r in groups['0.9.8']),15)
 def test_silo_vazio_e_parada_nao_entram_como_doses(self):
  data=rows('Dados/validacao20261130/eficacia_doses_28-29_11.csv')
  self.assertEqual({r['dose'] for r in data if int(r['esperado'])==0},{'V1','V2','S2'})
 def test_tabela_nao_mistura_contagem_individual(self):
  s=text('Capitulos/15b_reteste_rede_20261129.tex')
  self.assertIn('nove contagens humanas independentes',s);self.assertIn('16/16 inícios locais',s)
  for value in ['0.9.6 & 5/7','0.9.7 & 4/6','0.9.8 & 9/9']:self.assertIn(value,s)
 def test_captura_nao_prova_http(self):
  s=text('Capitulos/11_aplicativo.tex');self.assertIn('não apresentam o código HTTP',s);self.assertIn('nem avaliam acesso cruzado',s)
 def test_filamento_compra_nao_e_lote(self):
  self.assertNotIn('impressão 3D em PLA',text('Capitulos/04_metodologia.tex'))
  self.assertIn('não certificada pela lista',text('Capitulos/07_projeto_mecanico.tex').replace('não é certificada','não certificada'))
  self.assertIn('não massa consumida',text('PosTextual/eletrica_detalhada.tex'))
 def test_separadores_de_quadro_validos(self):
  for name,s in active_texts():
   with self.subTest(file=name):
    self.assertNotRegex(s,r'\\{4,}hline|hlinehline')
 def test_referencia_gpio_corrigida(self):
  s=text('PosTextual/eletrica_detalhada.tex');self.assertIn(r'Tabela~\ref{tab:eletrica-gpio}',s);self.assertNotIn('qua:eletrica-gpio',s)
 def test_usb_traseira_sem_promessa_de_validacao(self):
  s=text('Capitulos/09_embarcados.tex');self.assertIn('ainda sem ensaio documentado',s);self.assertIn('host USB',s)
 def test_nao_cria_avisos_editoriais(self):
  for name,s in active_texts():
   with self.subTest(file=name):self.assertNotRegex(s,r'\\pendencia\s*\{')

if __name__=='__main__':unittest.main(verbosity=2)
