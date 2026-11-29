#!/usr/bin/env python3
"""Regressões editoriais da entrega README-01. Não compila LaTeX nem inspeciona PDF."""
from pathlib import Path
import unittest,importlib.util
R=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("auditoria_dosecerta",R/"auditar_citacoes.py")
audit=importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)
avaliar_padroes_editoriais=audit.avaliar_padroes_editoriais
active_texts=audit.active_texts

class RevisaoEditorial(unittest.TestCase):
    def test_autor_escrito_ano_apenas(self):
        texto=r'Segundo o Instituto Brasileiro de Geografia e Estatística \citeyearpar{IBGE2023}, o Censo registrou os dados.'
        self.assertEqual(avaliar_padroes_editoriais('Capitulos/exemplo.tex',texto),[])

    def test_rejeita_autor_duplicado(self):
        texto=r'Segundo o Instituto Brasileiro de Geografia e Estatística \cite{IBGE2023}, o Censo registrou os dados.'
        self.assertTrue(avaliar_padroes_editoriais('Capitulos/exemplo.tex',texto))

    def test_rejeita_chamada_solteira(self):
        texto=r'Texto encerrado. \cite{IBGE2023} Próxima frase.'
        self.assertTrue(avaliar_padroes_editoriais('Capitulos/exemplo.tex',texto))

    def test_rejeita_variante_online_duplicada(self):
        texto=r'Segundo o Instituto Brasileiro de Geografia e Estatística \citeonline{IBGE2023}, o Censo registrou os dados.'
        self.assertTrue(avaliar_padroes_editoriais('Capitulos/exemplo.tex',texto))

    def test_autores_individuais_na_frase(self):
        texto=r'A revisão de \citeonline{MIRA2015} apresenta os resultados.'
        self.assertEqual(avaliar_padroes_editoriais('Capitulos/exemplo.tex',texto),[])

    def test_fontes_atuais_respeitam_politica(self):
        for file,text in active_texts():
            with self.subTest(file=file):self.assertEqual(avaliar_padroes_editoriais(file,text),[])

    def test_ibge_sem_repeticao_nos_dois_capitulos(self):
        for file in ['Capitulos/01_introducao.tex','Capitulos/02a_problematica.tex']:
            self.assertIn(r'Segundo o Instituto Brasileiro de Geografia e Estatística \citeyearpar{IBGE2023},',(R/file).read_text())

    def test_agradecimentos_pendentes_na_pagina_correta(self):
        self.assertIn(r'\pendencia{PRE-AGR}{\textbf{FALTAM OS AGRADECIMENTOS.}',(R/'PreTextual/agradecimentos.tex').read_text())
        self.assertIn(r'\begin{agradecimentos}',(R/'PreTextual/agradecimentos.tex').read_text())

    def test_aviso_resumido_ativo_na_entrada(self):
        main=(R/'main.tex').read_text()
        self.assertLess(main.index(r'\input{PreTextual/pendencias_revisao}'),main.index(r'\input{PreTextual/agradecimentos}'))
        self.assertIn('FALTAM OS AGRADECIMENTOS.',(R/'PreTextual/pendencias_revisao.tex').read_text())
        self.assertIn(r'\color{DCPendente}',(R/'PreTextual/pendencias_revisao.tex').read_text())

    def test_avisos_mantem_cor_e_tamanho_legivel(self):
        self.assertIn(r'\definecolor{DCPendente}{RGB}{180,0,0}',(R/'main.tex').read_text())
        self.assertIn(r'\color{DCPendente}\normalsize',(R/'pendencias_dosecerta.tex').read_text())

    def test_readme_explica_status_pastas_e_atualizacoes(self):
        readme=(R/'README.md').read_text()
        for token in ['Fundamentação teórica','Agradecimentos','Pronto (texto)','Pendente','Próximas versões','Histórico','Capitulos/','PreTextual/','FEI-bib/','PRE-AGR','não foi compilado']:
            self.assertIn(token,readme)

if __name__=='__main__':unittest.main(verbosity=2)
