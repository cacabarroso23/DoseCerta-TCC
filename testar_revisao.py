#!/usr/bin/env python3
"""Regressões editoriais e do compilador. Não executa TeX nem inspeciona PDF."""
from pathlib import Path
import unittest,importlib.util,re,json,hashlib
from unittest.mock import patch
R=Path(__file__).resolve().parent

def load(name):
    spec=importlib.util.spec_from_file_location(name,R/(name+'.py'))
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);return mod

audit=load('auditar_citacoes');compiler=load('compilar_banca')

class RevisaoEditorial(unittest.TestCase):
    def test_autor_escrito_ano_apenas(self):
        text=r'Segundo o Instituto Brasileiro de Geografia e Estatística (\citeyear{IBGE2023}), o Censo registrou os dados.'
        self.assertEqual(audit.avaliar_padroes_editoriais('Capitulos/exemplo.tex',text),[])

    def test_rejeita_autor_duplicado(self):
        for command in ['cite','citeonline']:
            text='Instituto Brasileiro de Geografia e Estatística \\'+command+'{IBGE2023}'
            self.assertTrue(audit.avaliar_padroes_editoriais('Capitulos/exemplo.tex',text))

    def test_rejeita_comando_incompativel(self):
        self.assertTrue(audit.avaliar_padroes_editoriais('Capitulos/exemplo.tex',r'IBGE \citeyearpar{IBGE2023}'))

    def test_rejeita_chamada_solteira(self):
        self.assertTrue(audit.avaliar_padroes_editoriais('Capitulos/exemplo.tex',r'Texto encerrado. \cite{IBGE2023} Próxima frase.'))

    def test_autores_individuais_na_frase(self):
        self.assertEqual(audit.avaliar_padroes_editoriais('Capitulos/exemplo.tex',r'A revisão de \citeonline{MIRA2015} apresenta os resultados.'),[])

    def test_fontes_atuais_respeitam_politica(self):
        for file,text in audit.active_texts():
            with self.subTest(file=file):self.assertEqual(audit.avaliar_padroes_editoriais(file,text),[])

    def test_ibge_nos_dois_capitulos(self):
        for file in ['Capitulos/01_introducao.tex','Capitulos/02a_problematica.tex']:
            self.assertIn(r'Instituto Brasileiro de Geografia e Estatística (\citeyear{IBGE2023}),',(R/file).read_text(encoding='utf-8'))

    def test_pretextuais_presentes_e_incluidos(self):
        main=(R/'main.tex').read_text(encoding='utf-8')
        order=[]
        for name in ['dedicatoria','agradecimentos','epigrafe']:
            order.append(main.index(r'\input{PreTextual/'+name+'}'))
            text=(R/('PreTextual/'+name+'.tex')).read_text(encoding='utf-8')
            self.assertIn(r'\begin{'+name+'}',text);self.assertGreater(len(text),200)
        self.assertEqual(order,sorted(order))

    def test_textos_autorais_preservados(self):
        snap=json.loads((R/'REVISAO/correcao_20261130/HISTORICO_PRESERVADO.json').read_text(encoding='utf-8'))
        originals={e['arquivo']:e for e in snap['arquivos_originais']}
        for name in ['dedicatoria','agradecimentos']:
            file='PreTextual/'+name+'.tex'
            old=originals[file]['conteudo_utf8'];new=(R/file).read_text(encoding='utf-8')
            self.assertEqual(new.split('\n',1)[1],old)
        self.assertIn('“Você importa porque é você, e importa até o último momento da sua vida.”',(R/'PreTextual/epigrafe.tex').read_text(encoding='utf-8'))

    def test_snapshot_original_integro(self):
        snap=json.loads((R/'REVISAO/correcao_20261130/HISTORICO_PRESERVADO.json').read_text(encoding='utf-8'))
        for e in snap['arquivos_originais']:
            data=e['conteudo_utf8'].encode('utf-8')
            with self.subTest(file=e['arquivo']):
                self.assertEqual(hashlib.sha256(data).hexdigest(),e['sha256'])
                self.assertEqual(hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest(),e['git_blob_sha1'])

    def test_sem_avisos_editoriais_ativos(self):
        for file,text in audit.active_texts():
            with self.subTest(file=file):self.assertNotRegex(text,r'\\pendencia\s*\{')
        main=(R/'main.tex').read_text(encoding='utf-8')
        self.assertNotIn(r'\input{PreTextual/pendencias_revisao}',main)
        self.assertNotIn(r'\input{pendencias_dosecerta}',main)
        for name in ['PENDENCIAS_ABERTAS.json','pendencias.json']:
            self.assertEqual(json.loads((R/name).read_text(encoding='utf-8')),[])

    def test_bibliografias_todas_lidas(self):
        names={p.name for p in audit.bibliography_files()}
        self.assertIn('dosecerta-referencias.bib',names)
        self.assertIn('dosecerta_complemento_20261130.bib',names)
        entries=[e for p in audit.bibliography_files() for e in audit.parse_bib(p.read_text(encoding='utf-8'))]
        keys={e['key'] for e in entries}
        self.assertIn('AICURE_IMAGEM',keys);self.assertIn('STCHRISTOPHERS_ABOUT',keys)

    def test_rotulos_bibtex_protegidos(self):
        bst=(R/'classe/abntex2-alf-USPSC.bst').read_text(encoding='utf-8')
        for function,command in [('output.bibitem','bibitem'),('output.hiddenbibitem','hiddenbibitem')]:
            body=bst.split('FUNCTION {'+function+'}',1)[1].split('FUNCTION {',1)[0]
            self.assertIn('"\\'+command+'[{" write$',body)
            self.assertIn('write$ "}]{"',body)
        self.assertNotIn('"{"t',bst)

    def test_readme_atual_e_historico(self):
        text=(R/'README.md').read_text(encoding='utf-8')
        active=text.split('## Histórico',1)[0]
        self.assertIn('somente arquivos alterados ou novos',active)
        self.assertIn('Agradecimentos e dedicatória: preservados',active)
        self.assertIn('LaTeX/BibTeX não foram executados',active)
        self.assertIn('### README-01 — 29/11/2026',text)

class Compilador(unittest.TestCase):
    def test_rejeita_erros_de_tex(self):
        for text in ['! LaTeX Error: broken','Undefined control sequence','Missing character: x','invalid in math mode','Citation `x\' undefined','There were undefined references','Rerun to get cross-references right','multiply-defined labels']:
            with self.subTest(text=text):self.assertTrue(compiler.problems(text))

    def test_rejeita_erros_bibtex(self):
        for text in ["I couldn't open database file main.bib",'Repeated entry',"Warning--I didn't find a database entry for x",'empty literal stack','2 error messages']:
            with self.subTest(text=text):self.assertTrue(compiler.problems('',text))

    def test_sem_erros_limpos(self):self.assertEqual(compiler.problems('Output written on main.pdf.',''),[])

    def test_auxiliares_nao_sao_copiados(self):
        names=['main.aux','main.bbl','main.pdf','main.tex','REVISAO','.git','_compilacao_123','Dados']
        ignored=set(compiler.ignored(str(R),names))
        self.assertTrue({'main.aux','main.bbl','main.pdf','REVISAO','.git','_compilacao_123'}.issubset(ignored))
        self.assertNotIn('main.tex',ignored);self.assertNotIn('Dados',ignored)

    def test_sem_compilador_nao_altera_arquivos(self):
        with patch.object(compiler.shutil,'which',return_value=None),patch.object(compiler.tempfile,'mkdtemp') as temp:
            self.assertEqual(compiler.main(),2);temp.assert_not_called()

if __name__=='__main__':unittest.main(verbosity=2)
