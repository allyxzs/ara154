import json,sys,threading,unittest,urllib.request
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"src"))
from ingles_essencial import core
from ingles_essencial.server import fazer_handler
from http.server import ThreadingHTTPServer

class Nucleo(unittest.TestCase):
    def test_total_e_categorias(self):
        self.assertEqual(len(core.FRASES),24)
        self.assertEqual({f["categoria"] for f in core.FRASES},set(core.CATEGORIAS))
        for c in core.CATEGORIAS: self.assertEqual(len(core.buscar("",c)),4)
    def test_ids_unicos_e_campos(self):
        self.assertEqual(len({f["id"] for f in core.FRASES}),24)
        for f in core.FRASES:
            self.assertTrue(all(f[k] for k in ("ingles","portugues","pronuncia","dica")))
    def test_busca_sem_acento(self):
        self.assertTrue(any(f["id"]==24 for f in core.buscar("farmacia")))
        self.assertTrue(any(f["id"]==5 for f in core.buscar("gate")))
    def test_categoria_invalida(self):
        with self.assertRaises(core.ErroIngles): core.buscar("", "praia")
    def test_quiz_deterministico(self):
        self.assertEqual(core.montar_quiz(8),core.montar_quiz(8))
        self.assertEqual([p["id"] for p in core.montar_quiz(8)],[1,4,7,10,13,16,19,22])
    def test_quiz_opcoes_contem_correta(self):
        for p in core.montar_quiz(8):
            certa=next(f["portugues"] for f in core.FRASES if f["id"]==p["id"])
            self.assertIn(certa,p["opcoes"]);self.assertEqual(len(set(p["opcoes"])),4)
    def test_corrigir_texto_e_indice(self):
        quiz=core.montar_quiz(8)
        resp={str(p["id"]):next(f["portugues"] for f in core.FRASES if f["id"]==p["id"]) for p in quiz}
        r=core.corrigir(resp);self.assertEqual((r["acertos"],r["percentual"]),(8,100))
        r2=core.corrigir({"1":quiz[0]["opcoes"].index(resp["1"])})
        self.assertEqual(r2["acertos"],1)
    def test_corrigir_erros(self):
        with self.assertRaises(core.ErroIngles): core.corrigir({})
        with self.assertRaises(core.ErroIngles): core.corrigir({"999":"x"})
        with self.assertRaises(core.ErroIngles): core.corrigir({"1":9})
    def test_plano(self):
        p=core.plano(7,15);self.assertEqual(p["total_minutos"],105)
        self.assertEqual(p["agenda"][0]["categoria"],"cumprimentos")
        self.assertEqual(p["agenda"][0]["revisao_dia"],4)
        with self.assertRaises(core.ErroIngles): core.plano(0)
    def test_demo_deterministica(self):
        d1,d2=core.demo(),core.demo();self.assertEqual(d1,d2)
        self.assertEqual(d1["resultado_exemplo"]["acertos"],7)
    def test_grafico_deterministico(self):
        g=core.grafico_svg();self.assertEqual(g,core.grafico_svg())
        self.assertIn("Inglês Essencial",g);self.assertIn("#38bdf8",g)
    def test_exemplo_do_repo(self):
        dados=json.loads((Path(__file__).parents[1]/"exemplo/quiz-exemplo.json").read_text(encoding="utf-8"))
        r=core.corrigir(dados["respostas"],dados["quantidade"])
        self.assertEqual((r["acertos"],r["total"],r["revisar"]),(7,8,[19]))

class Servidor(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.srv=ThreadingHTTPServer(("127.0.0.1",0),fazer_handler())
        cls.porta=cls.srv.server_address[1]
        threading.Thread(target=cls.srv.serve_forever,daemon=True).start()
    @classmethod
    def tearDownClass(cls): cls.srv.shutdown()
    def _get(self,rota):
        with urllib.request.urlopen(f"http://127.0.0.1:{self.porta}{rota}") as r:
            return r.status,r.read().decode()
    def test_health(self):
        s,b=self._get("/api/health");self.assertEqual(s,200)
        self.assertEqual(json.loads(b),{"ok":True,"agente":"ara154","porta":1540})
    def test_demo_e_pagina(self):
        self.assertEqual(json.loads(self._get("/api/demo")[1])["total_frases"],24)
        pagina=self._get("/")[1];self.assertIn("Inglês",pagina);self.assertIn("flashcard",pagina)
    def test_post_quiz(self):
        corpo=json.dumps({"respostas":{"1":"Olá, bom dia!"}}).encode()
        req=urllib.request.Request(f"http://127.0.0.1:{self.porta}/api/quiz",data=corpo,
            headers={"content-type":"application/json"})
        with urllib.request.urlopen(req) as r:
            self.assertEqual(json.loads(r.read())["acertos"],1)
if __name__=="__main__": unittest.main()
