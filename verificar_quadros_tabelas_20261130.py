#!/usr/bin/env python3
"""Auditoria de classificação revisada por conteúdo; não substitui compilação TeX."""
from pathlib import Path
import collections,hashlib,json,re,sys,unittest
R=Path(__file__).resolve().parent
sys.path.insert(0,str(R))
from auditar_citacoes import active_texts
INVENTARIO=R/'REVISAO/quadros_tabelas_20261130/inventario.json'

def blocks():
 result=[]
 for name,s in active_texts():
  if name=='main.tex':continue
  for m in re.finditer(r'\\begin\{(quadrolongo|quadro|longtable|minipage|table)\}.*?\\end\{\1\}',s,re.S):
   b=m[0]
   if not re.search(r'\\begin\{(?:tabular\*?|tabularx|longtable|quadrolongo)\}',b):continue
   caps=re.findall(r'\\caption\{([^\n]+?)\}\\label\{((?:qua|tab):[^}]+)\}',b)
   if len(caps)!=1:raise ValueError('Legenda/rótulo ausente ou ambíguo: '+name)
   cap,label=caps[0]
   kind='quadro' if m[1] in ('quadrolongo','quadro') or r'\captionsetup{type=quadro' in b else 'tabela'
   result.append({'arquivo':name,'rotulo':label,'titulo':cap,'tipo':kind,'ambiente':m[1],'bloco':b})
 return result

CONVERTIDOS=['tab:05-1', 'tab:05-2', 'tab:05-3', 'tab:horizontes-armazenamento', 'tab:inventario-firmware', 'tab:contexto-2811', 'tab:arquivamento-2811', 'tab:ensaios-dispensacao', 'tab:ensaios-simulado', 'tab:eletrica-gpio', 'tab:materiais-instalados', 'tab:especificacoes-externas']

def linhas_conteudo(b):
 if r'\endhead' in b:b=b.split(r'\endhead',1)[1]
 if r'\endlastfoot' in b:b=b.split(r'\endlastfoot',1)[1]
 lines=[]
 for line in b.splitlines():
  if '&' not in line or r'\multicolumn' in line:continue
  line=re.sub(r'\\(?:hline|toprule|midrule|bottomrule)\b','',line)
  for label in CONVERTIDOS:line=line.replace('qua:'+label[4:],label)
  lines.append(re.sub(r'\s+',' ',line).strip())
 return '\n'.join(lines)

class QuadrosTabelas(unittest.TestCase):
 def test_inventario_cobre_todos_os_elementos_ativos(self):
  rows=json.loads(INVENTARIO.read_text())['elementos'];bylabel={r['rotulo']:r for r in rows}
  got=blocks();self.assertEqual(len(got),len(bylabel))
  self.assertEqual({r['rotulo'] for r in got},set(bylabel))
  for r in got:
   with self.subTest(rotulo=r['rotulo']):
    exp=bylabel[r['rotulo']]
    for key in ['arquivo','titulo','tipo','ambiente']:self.assertEqual(r[key],exp[key])
    self.assertTrue(exp['justificativa'])
 def test_cada_estrutura_tabular_tem_classificacao(self):
  for n,s in active_texts():
   if n=='main.tex':continue
   count=len(re.findall(r'\\begin\{(?:tabular\*?|tabularx|longtable|quadrolongo)\}',s))
   self.assertEqual(count,sum(r['arquivo']==n for r in blocks()),n)
 def test_legendas_e_rotulos_compativeis(self):
  for r in blocks():
   with self.subTest(rotulo=r['rotulo']):
    self.assertTrue(r['rotulo'].startswith('qua:' if r['tipo']=='quadro' else 'tab:'))
    self.assertNotRegex(r['titulo'],r'^(?:Tabela|Quadro)\s+\d')
 def test_chamadas_nunca_trocam_tipo(self):
  expected={r['rotulo']:r['tipo'] for r in blocks()}
  for n,s in active_texts():
   for m in re.finditer(r'\b(Quadros?|Tabelas?)~\\ref\{([^}]+)\}',s,re.I):
    self.assertIn(m[2],expected,(n,m[0]))
    self.assertEqual(m[1].lower().rstrip('s'),expected[m[2]],(n,m[0]))
 def test_concordancia_nas_chamadas(self):
  for n,s in active_texts():
   self.assertNotRegex(s,r'\b(?:[Aa]|[Uu]ma|[Nn]a|[Dd]a|[Pp]ela|[Ee]sta|[Ee]ssa) Quadro(?=~|\s)',n)
   self.assertNotRegex(s,r'\b(?:[Oo]|[Uu]m|[Nn]o|[Dd]o|[Pp]elo|[Ee]ste|[Ee]sse) Tabela(?=~|\s)',n)
 def test_comparativo_funcional_e_quadro(self):
  r=next(r for r in blocks() if r['rotulo']=='qua:solucoes-existentes')
  self.assertEqual(r['tipo'],'quadro');self.assertEqual(r['ambiente'],'quadrolongo')
  self.assertIn('Pontos favoráveis',r['bloco']);self.assertIn('Limitações e aplicação',r['bloco'])
  for nome in ['Pivotell Advance','Hero','MedaCube','AiCure','DoseCerta']:self.assertIn(nome,r['bloco'])
 def test_quadros_fechados_com_cabecalho_repetido(self):
  for r in blocks():
   if r['tipo']!='quadro':continue
   b=r['bloco'];cols=b.split(r'\begin{'+r['ambiente']+'}',1)[1]
   if r['ambiente']=='quadro':cols=cols.split(r'\begin{tabular}',1)[1]
   if r['ambiente']=='minipage':cols=cols.split(r'\begin{tabular}',1)[1]
   with self.subTest(rotulo=r['rotulo']):
    self.assertTrue(cols.lstrip().startswith('{|'),cols[:80])
    self.assertIn(r'\hline',b)
    if r['ambiente']=='quadrolongo':
     header=b.split(r'\endfirsthead',1)[1].split(r'\endhead',1)[0]
     self.assertIn(r'Quadro~\thequadro{} -- '+r['titulo']+' (continuação)',header)
 def test_tabelas_numericas_sem_bordas_verticais(self):
  for r in blocks():
   if r['tipo']!='tabela':continue
   b=r['bloco'];begin=r'\begin{'+('longtable' if r['ambiente']=='longtable' else 'tabular')+'}'
   cols=b.split(begin,1)[1]
   self.assertFalse(cols.lstrip().startswith('{|'),r['rotulo'])
 def test_quadrolongo_separa_contador_e_lista(self):
  s=(R/'main.tex').read_text();c=(R/'classe/USPSC.cls').read_text()
  self.assertRegex(s,r'(?s)\\newenvironment\{quadrolongo\}.*?\\renewcommand\{\\LTcaptype\}\{quadro\}')
  self.assertIn(r'\newfloat[chapter]{quadro}{loq}{\quadroname}',c)
  for cmd in [r'\listoftables*',r'\listofquadro*']:self.assertIn(cmd,s)
 def test_grandezas_numericas_nominais_sao_tabelas(self):
  rs={r['rotulo']:r for r in blocks()}
  for label in ['tab:v75-dimensoes','tab:vis-parametros']:
   self.assertEqual(rs[label]['tipo'],'tabela')
   self.assertIn(r'\toprule',rs[label]['bloco'])
 def test_registros_de_ensaios_sao_tabelas(self):
  rs={r['rotulo']:r for r in blocks()}
  for label in ['tab:ensaios-dispensacao','tab:ensaios-simulado']:
   self.assertEqual(rs[label]['tipo'],'tabela')
  a=rs['tab:ensaios-dispensacao']['bloco'];b=rs['tab:ensaios-simulado']['bloco']
  self.assertEqual(len(re.findall(r'(?m)^\d+ &',a)),8)
  self.assertEqual(len(re.findall(r'(?m)^\d+ &',b)),7)
 def test_contagens_separadas_de_comportamentos(self):
  rs={r['rotulo']:r for r in blocks()}
  a=rs['tab:resultados-2811']['bloco'];b=rs['tab:contexto-2811']['bloco']
  for row in ['MCP com perfis & 812 & -- & --','API com contexto & 301 & 3 & 1']:self.assertIn(row,a)
  self.assertNotIn('Chave MCP desconhecida',a);self.assertIn('Chave MCP desconhecida',b)
  self.assertIn('12 requisições simultâneas',b)
 def test_numeros_ids_casos_e_ensaios_exigem_tabela(self):
  expected=CONVERTIDOS
  rs={r['rotulo']:r for r in blocks()}
  for label in expected:
   self.assertEqual(rs[label]['tipo'],'tabela')
   for name,text in active_texts():self.assertNotIn('{qua:'+label[4:]+'}',text,name)
 def test_marcos_descritivos_sao_quadro(self):
  row=next(r for r in blocks() if r['rotulo']=='qua:13-versoes')
  self.assertEqual(row['tipo'],'quadro')
  self.assertIn('Configuração principal',row['bloco'])
  self.assertNotIn('tab:13-versoes',row['bloco'])
 def test_comparacao_de_produtos_apenas_textual(self):
  row=next(r for r in blocks() if r['rotulo']=='qua:solucoes-existentes')
  text=re.sub(r'\\cite\w*(?:\[[^]]*\])?\{[^}]+\}','',linhas_conteudo(row['bloco']))
  self.assertNotRegex(text,r'\d')
 def test_dados_tabulares_preservados(self):
  inv={r['rotulo']:r for r in json.loads(INVENTARIO.read_text())['elementos']}
  for r in blocks():
   actual=hashlib.sha256(linhas_conteudo(r['bloco']).encode()).hexdigest()
   self.assertEqual(actual,inv[r['rotulo']]['sha256_linhas_conteudo_atual'],r['rotulo'])
 def test_fontes_inventariados_com_hash_atual(self):
  inv=json.loads(INVENTARIO.read_text())
  for n,sha in inv['sha256_fontes'].items():self.assertEqual(hashlib.sha256((R/n).read_bytes()).hexdigest(),sha,n)
 def test_ausencia_de_compilacao_e_explicita(self):
  inv=json.loads(INVENTARIO.read_text());self.assertFalse(inv['compilacao_executada']);self.assertFalse(inv['revisao_visual_pdf'])
if __name__=='__main__':unittest.main(verbosity=2)
