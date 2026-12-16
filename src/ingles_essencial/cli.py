import argparse,json,sys
from pathlib import Path
from . import core
from .server import servir
AJUDA="""ARA 154 Inglês Essencial — primeiras frases e vocabulário de sobrevivência.

Uso: ara154 <comando> [opções]
  demo                       demonstração offline determinística
  frases [--categoria C] [--busca TERMO]
  quiz ARQUIVO.json          corrige respostas {"respostas": {"1": "..."}}
  plano [--dias 7] [--minutos 15]
  grafico [ARQUIVO]          gera o gráfico SVG (padrão assets/grafico.svg)
  serve [--porta 1540]       interface web em 127.0.0.1:1540
  --version / --help
Tudo local e offline; nenhum dado sai da máquina.
"""
def main(argv=None):
    argv=list(sys.argv[1:] if argv is None else argv)
    if not argv or argv[0] in ("help","-h","--help"): print(AJUDA);return 0
    if argv[0] in ("--version","version"): print(f"ara154 {core.VERSAO}");return 0
    cmd,resto=argv[0],argv[1:];p=argparse.ArgumentParser(prog=f"ara154 {cmd}")
    try:
        if cmd=="demo": print(json.dumps(core.demo(),ensure_ascii=False,indent=2))
        elif cmd=="frases":
            p.add_argument("--categoria");p.add_argument("--busca",default="");a=p.parse_args(resto)
            print(json.dumps({"frases":core.buscar(a.busca,a.categoria)},ensure_ascii=False,indent=2))
        elif cmd=="quiz":
            p.add_argument("arquivo");a=p.parse_args(resto)
            dados=json.loads(Path(a.arquivo).read_text(encoding="utf-8"))
            print(json.dumps(core.corrigir(dados.get("respostas",dados),
                  int(dados.get("quantidade",8))),ensure_ascii=False,indent=2))
        elif cmd=="plano":
            p.add_argument("--dias",type=int,default=7);p.add_argument("--minutos",type=int,default=15)
            a=p.parse_args(resto);print(json.dumps(core.plano(a.dias,a.minutos),ensure_ascii=False,indent=2))
        elif cmd=="grafico":
            p.add_argument("arquivo",nargs="?",default="assets/grafico.svg");a=p.parse_args(resto)
            d=Path(a.arquivo);d.parent.mkdir(parents=True,exist_ok=True)
            d.write_text(core.grafico_svg(),encoding="utf-8");print(f"gráfico em {d}")
        elif cmd=="serve":
            p.add_argument("--porta",type=int,default=core.PORTA);a=p.parse_args(resto);servir(a.porta)
        else: print(f"comando desconhecido: {cmd}\n\n{AJUDA}",file=sys.stderr);return 2
    except (core.ErroIngles,OSError,ValueError) as e:
        print(f"erro: {e}",file=sys.stderr);return 1
    return 0
