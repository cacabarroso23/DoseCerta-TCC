#!/usr/bin/env python3
"""Checagens dos fontes; não compilam o PDF nem verificam sobreposição renderizada."""
from pathlib import Path
import unittest,re,sys,json
R=Path(__file__).resolve().parent
sys.path.insert(0,str(R))
from auditar_citacoes import active_texts

def text(n):return (R/n).read_text(encoding='utf-8')
def visible(s):
 return re.sub(r'\\(?:input|include|includegraphics|includepdf)(?:\[[^]]*\])?\{[^}]*\}','',s)
class Editorial(unittest.TestCase):
 def test_sem_pastas_ou_arquivos_internos_no_texto(self):
  for n,s in active_texts():
   with self.subTest(arquivo=n):
    s=visible(s)
    self.assertNotRegex(s,r'\b(?:Dados|Figuras|Capitulos|PosTextual|Documentacao)/')
    self.assertNotRegex(s,r'(?i)\b(?:pasta|pastas|diretório|diretórios)\b')
    self.assertNotRegex(s,r'(?i)\b[\w-]+\.(?:zip|xlsx|docx|csv|json|tex|py)\b')
 def test_apendice_a1_narrativo_sem_matriz_redundante(self):
  s=text('PosTextual/apendices.tex').replace(r'\allowbreak{}','')
  self.assertNotIn('tab:ap-matriz',s)
  self.assertIn(r'\section{O que foi verificado no protótipo}',s)
  self.assertIn('não corresponde a 16 doses entregues',s)
  self.assertNotIn(r'\begin{longtable}',s)
  for removed in ['50 tentativas','20 por cenário','Plano de execução','Ficha de verificação','qua:ap-campanha','qua:ap-instrumentos','catálogo de evidências']:
   self.assertNotIn(removed,s)
 def test_tabelas_exploratorias_apenas_no_apendice(self):
  s=text('PosTextual/apendices.tex')
  for stem in ['tabela_ensaios','tabela_ensaios_simulado']:
   self.assertEqual(s.count(r'\input{Capitulos/'+stem+'}'),1)
   self.assertNotIn(r'\input{Capitulos/'+stem+'}',text('Capitulos/15_resultados.tex'))
 def test_tabela_ampla_sem_reducao_de_fonte(self):
  s=text('Capitulos/tabela_ensaios.tex')
  self.assertIn(r'\begin{landscape}',s);self.assertIn(r'\usepackage{pdflscape}',text('main.tex'))
  for bad in [r'\resizebox',r'\scalebox',r'\tiny',r'\scriptsize']:self.assertNotIn(bad,s)
  weights=[float(n) for n in re.findall(r'p\{\\dimexpr([0-9.]+)\\linewidth',s)]
  self.assertEqual(len(weights),7);self.assertAlmostEqual(sum(weights),1,places=5)
  self.assertGreaterEqual(min(weights),.06)
 def test_lighthouse_dividido_sem_perder_medidas(self):
  s=text('Capitulos/15c_resultados_app.tex')
  self.assertIn('tab:app-carregamento',s)
  for row in ['Demonstração, celular & 4,5 & 9,1 & 1,4','Demonstração, computador & 1,0 & 1,7 & 1,4','Entrada oficial, celular & 4,9 & 39,7 & 7,6','Entrada oficial, computador & 1,2 & 6,4 & 7,6','Care (aplicativo publicado) & 27 & 359 & 341 & 14 & 4']:
   self.assertIn(row,s)
 def test_sem_tabela_e_grafico_redundantes_de_ciclos(self):
  self.assertNotIn('tab:result-ciclos',text('Capitulos/15_resultados.tex'))
  self.assertIn('fig:result-ciclos',text('Capitulos/15_resultados.tex'))
 def test_sem_capturas_de_funcoes_repetidas_na_jornada(self):
  s=text('Capitulos/11b_rotina_usuario.tex')
  for removed in ['fig:rotina-acesso-painel','fig:rotina-agenda-relatos','fig:rotina-assistente-ajuda']:
   self.assertNotIn(removed,s)
 def test_bibliografia_sem_nomes_de_pacotes_internos(self):
  for n in ['FEI-bib/dosecerta-referencias.bib','FEI-bib/dosecerta_complemento_20261130.bib']:
   self.assertNotRegex(text(n),r'(?i)\b[\w\\ -]+\.(?:zip|docx|md)\b')
 def test_limitacoes_de_validacao_preservadas(self):
  report=json.loads(text('REVISAO/editorial_20261130/resumo.json'))
  self.assertFalse(report['compilacao_executada']);self.assertFalse(report['revisao_visual_pdf'])
if __name__=='__main__':unittest.main(verbosity=2)
