"""Testes dos scripts das skills. Rode: python -m unittest discover testes"""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

PLUGINS = Path(__file__).resolve().parent.parent / "plugins"


def caminho(rel):
    """'ourives/scripts/x.py' vira plugins/ourives/skills/ourives/scripts/x.py."""
    nome = rel.split("/")[0]
    return PLUGINS / nome / "skills" / rel


class Base(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self._tmp.name)
        self.addCleanup(self._tmp.cleanup)

    def arq(self, nome, texto):
        p = self.dir / nome
        p.write_text(texto, encoding="utf-8")
        return str(p)

    def rodar(self, script, *args):
        r = subprocess.run([sys.executable, "-X", "utf8", str(caminho(script)), *args],
                           capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(r.stderr, "")
        return r.returncode, r.stdout


class Citacoes(Base):
    S = "scriptorium/scripts/conferir_citacoes.py"

    def test_texto_correto(self):
        t = self.arq("a.md", "Silva (2019) discorda. Outros concordam (SOUZA; LIMA, 2020, p. 4; COSTA, 2018).\n"
                             "Para Da Matta (1997), não. A Constituição (1988) é clara, e a Lei (2002) também.\n\n"
                             "## Referências\n\nSILVA, J. Título. São Paulo: X, 2019.\n\nSOUZA, A.; LIMA, B. Outro. 2020.\n\n"
                             "COSTA, C. Mais um. 2018.\n\nDA MATTA, R. Livro. 1997.\n")
        cod, out = self.rodar(self.S, t)
        self.assertEqual(cod, 0, out)
        self.assertIn("4 citações, 4 referências", out)

    def test_apud(self):
        t = self.arq("a.md", "Freire (1987 apud NUNES, 2010) e (ALVES, 1980 apud NUNES, 2010, p. 3).\n\n"
                             "## Referências\n\nNUNES, P. Livro. 2010.\n")
        cod, out = self.rodar(self.S, t)
        self.assertEqual(cod, 0, out)

    def test_aponta_problemas(self):
        t = self.arq("a.md", "Ver (ROCHA, 2015). Silva (2019) afirma: “uma citação direta com bastante texto aqui dentro”.\n"
                             "[FONTE PENDENTE: dado do censo]\n\n# Referências\n\nSILVA, J. Título. 2019.\n\nNUNES, P. Sobra. 2001.\n")
        cod, out = self.rodar(self.S, t)
        self.assertEqual(cod, 1)
        self.assertIn("rocha, 2015", out)
        self.assertIn("Referência sem citação: 1", out)
        self.assertIn("Citação direta sem página: 1", out)
        self.assertIn("Marcação pendente: 1", out)


class Tiques(Base):
    def test_encontra_e_absolve(self):
        ruim = self.arq("r.md", "É importante ressaltar que a poesia desempenha um papel fundamental — sempre —, refletindo a vida.\n"
                                "Não apenas canta, mas também ensina.\n")
        bom = self.arq("b.md", "Boa parte da Bíblia é poesia. Quem lê os Salmos como tratado perde metade deles.\n")
        _, out = self.rodar("ourives/scripts/auditar_tiques.py", ruim)
        for x in ("5 moldura", "1 importância", "2 gerúndio", "3 paralelismo", "travessões: 2"):
            self.assertIn(x, out)
        _, out = self.rodar("ourives/scripts/auditar_tiques.py", bom)
        self.assertIn("nada a apontar", out)


class Versoes(Base):
    def test_dado_sumido(self):
        o = self.arq("o.md", "O estudo ouviu 120 pessoas em Recife. O tom é seco.")
        r = self.arq("r.md", "O estudo ouviu várias pessoas. O tom é seco.")
        _, out = self.rodar("ourives/scripts/comparar_versoes.py", o, r)
        self.assertIn("1 de 2 (50%)", out)
        self.assertIn("sumiu: 120", out)
        self.assertIn("sumiu: Recife", out)


class Cobertura(Base):
    S = "palimpsesto/scripts/cobertura.py"

    def test_omissao(self):
        a = self.arq("a.md", "# Custeio\n\nA contribuição do empregador incide sobre a folha de salários.\n\n"
                             "- Exemplo: padaria com 7 empregados paga sobre o total da remuneração.\n")
        f = self.arq("f.md", "A folha de salários é a base da contribuição paga pelo empregador.\n")
        cod, out = self.rodar(self.S, f, a)
        self.assertEqual(cod, 1)
        self.assertIn("2 unidades, 1 a examinar", out)
        self.assertIn("padaria", out)

    def test_completo(self):
        a = self.arq("a.md", "O prazo é de 5 anos, contado do fato gerador.\n")
        f = self.arq("f.md", "Contado do fato gerador, o prazo é de 5 anos.\n")
        self.assertEqual(self.rodar(self.S, f, a)[0], 0)


class Fidelidade(Base):
    S = "pedra-de-roseta/scripts/conferir_fidelidade.py"

    def test_formato_numerico(self):
        o = self.arq("o.md", "# Title\n\nThe sample had 1,250 people and a rate of 3.5 in 1999.\n")
        v = self.arq("v.md", "# Título\n\nA amostra tinha 1.250 pessoas e uma taxa de 3,5 em 1999.\n")
        cod, out = self.rodar(self.S, o, v)
        self.assertEqual(cod, 0, out)

    def test_perda(self):
        o = self.arq("o.md", "# A\n\n" + "word " * 60 + "in 1999.[^1]\n\n[^1]: Note.\n")
        v = self.arq("v.md", "# A\n\n" + "palavra " * 20 + "\n")
        cod, out = self.rodar(self.S, o, v)
        self.assertEqual(cod, 1)
        self.assertIn("ausentes na versão: 1999", out)
        self.assertIn("!! notas: 1 para 0", out)
        self.assertIn("!! A:", out)


class Triagem(Base):
    S = "astrolabio/scripts/triagem.py"
    CAB = caminho("astrolabio/assets/registro.csv").read_text(encoding="utf-8")

    def test_fluxo(self):
        t = self.arq("r.csv", self.CAB +
                     "1,Acórdão,TJ1,2020,TJ1,busca,https://a.br/1,111-1,incluido,,lido,\n"
                     "2,Acórdão,TJ2,2021,TJ2,busca,https://b.br/2,222-2,incluido,,lido,\n"
                     "3,Outro,TJ1,2020,TJ3,busca,https://www.a.br/1/?utm_source=x,,pendente,,,\n"
                     "4,Quarto,TJ1,2020,TJ1,busca,https://a.br/4,444,excluido_leitura,fora do tema,lido,\n"
                     "5,Quinto,TJ1,2020,TJ1,busca,https://a.br/5,555,excluido_titulo,,,\n")
        cod, out = self.rodar(self.S, t, "--saida", str(self.dir / "s.csv"))
        self.assertEqual(cod, 0, out)
        for x in ("encontrados: 5", "duplicados removidos: 1", "triados: 4", "lidos: 3", "incluídos: 2"):
            self.assertIn(x, out)
        self.assertEqual(len((self.dir / "s.csv").read_text(encoding="utf-8").strip().splitlines()), 5)

    def test_exige_motivo(self):
        t = self.arq("r.csv", self.CAB + "1,X,A,2020,B,busca,https://a.br/1,1,excluido_leitura,,lido,\n")
        cod, out = self.rodar(self.S, t)
        self.assertEqual(cod, 1)
        self.assertIn("sem motivo", out)


class Instalador(Base):
    S = "modo-orquestrador/scripts/instalar.py"

    def test_configura_sem_sobrescrever(self):
        self.arq("CLAUDE.md", "# Regras da casa\n")
        for _ in range(2):  # a segunda vez não pode duplicar nada
            cod, out = self.rodar(self.S, str(self.dir), "--compactacao", "60")
            self.assertEqual(cod, 0, out)
        texto = (self.dir / "CLAUDE.md").read_text(encoding="utf-8")
        self.assertTrue(texto.startswith("# Regras da casa"))
        self.assertEqual(texto.count("modo-orquestrador:inicio"), 1)
        cfg = json.loads((self.dir / ".claude/settings.json").read_text(encoding="utf-8"))
        self.assertEqual(cfg, {"env": {"CLAUDE_AUTOCOMPACT_PCT_OVERRIDE": "60"}})
        self.assertTrue((self.dir / ".claude/agents/executor.md").exists())


if __name__ == "__main__":
    unittest.main()
