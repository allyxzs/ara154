import json
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from . import core
from .web import PAGINA
def fazer_handler():
    class H(BaseHTTPRequestHandler):
        def log_message(self,*a): pass
        def _env(self,codigo,corpo,tipo="application/json; charset=utf-8"):
            d=corpo.encode() if isinstance(corpo,str) else corpo
            self.send_response(codigo);self.send_header("Content-Type",tipo)
            self.send_header("Content-Length",str(len(d)));self.end_headers();self.wfile.write(d)
        def do_GET(self):
            if self.path=="/": self._env(200,PAGINA,"text/html; charset=utf-8")
            elif self.path=="/api/health": self._env(200,json.dumps({"ok":True,"agente":"ara154","porta":core.PORTA}))
            elif self.path=="/api/demo": self._env(200,json.dumps(core.demo(),ensure_ascii=False))
            elif self.path=="/api/frases": self._env(200,json.dumps({"frases":core.FRASES},ensure_ascii=False))
            else: self._env(404,json.dumps({"erro":"rota não encontrada"},ensure_ascii=False))
        def do_POST(self):
            if self.path!="/api/quiz":
                self._env(404,json.dumps({"erro":"rota não encontrada"},ensure_ascii=False));return
            try:
                n=int(self.headers.get("Content-Length",0))
                corpo=json.loads(self.rfile.read(n) or b"{}")
                r=core.corrigir(corpo.get("respostas",{}),int(corpo.get("quantidade",8)))
                self._env(200,json.dumps(r,ensure_ascii=False))
            except (ValueError,core.ErroIngles) as e:
                self._env(400,json.dumps({"erro":str(e)},ensure_ascii=False))
    return H
def servir(porta=core.PORTA):
    s=ThreadingHTTPServer(("127.0.0.1",porta),fazer_handler())
    print(f"ARA 154 Inglês Essencial em http://127.0.0.1:{porta} (Ctrl+C para parar)")
    try: s.serve_forever()
    except KeyboardInterrupt: pass
