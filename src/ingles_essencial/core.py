"""Núcleo do ARA 154 — Inglês Essencial.

Primeiras frases e vocabulário de sobrevivência para viagem, 100% offline.
Dados fixos e curados; quiz, plano de estudo e gráfico determinísticos.
"""
from __future__ import annotations
import unicodedata
from collections import Counter

VERSAO="1.0.0"; PORTA=1540; DATA_REFERENCIA="2026-12-16"
class ErroIngles(ValueError): pass

_DADOS=[
(1,"Hello, good morning!","Olá, bom dia!","relôu, gud mórnin","cumprimentos",1,"'Good morning' vale até o meio-dia."),
(2,"Thank you very much.","Muito obrigado(a).","thénk iú véri mâtch","cumprimentos",1,"O 'th' sai com a língua entre os dentes."),
(3,"Excuse me, please.","Com licença, por favor.","ekskiúz mi, plíz","cumprimentos",1,"Serve para chamar atenção e para passar."),
(4,"See you later!","Até mais!","sí iú lêiter","cumprimentos",1,"Despedida informal e simpática."),
(5,"Where is gate twelve?","Onde fica o portão 12?","uér is guêit tuélv","aeroporto",2,"Troque 'twelve' pelo número do seu portão."),
(6,"I have one bag to check.","Tenho uma mala para despachar.","ai rév uân bég tu tchék","aeroporto",2,"'Bag' é a mala; 'check' aqui é despachar."),
(7,"My flight is delayed.","Meu voo está atrasado.","mai fláit is dilêid","aeroporto",2,"'Delayed' aparece nos painéis do aeroporto."),
(8,"Can I have a window seat?","Posso ficar com um assento na janela?","kén ai rév a uíndou sít","aeroporto",2,"'Aisle seat' é o assento no corredor."),
(9,"I have a reservation.","Tenho uma reserva.","ai rév a reservêichan","hotel",1,"Mostre o nome ou o código logo em seguida."),
(10,"What time is breakfast?","A que horas é o café da manhã?","uót táim is brékfast","hotel",1,"Pergunta clássica da recepção."),
(11,"The room key doesn't work.","A chave do quarto não funciona.","da rum kí dâzent uôrk","hotel",2,"'Room' é quarto; 'key' é a chave/cartão."),
(12,"Can I check out late?","Posso fazer o check-out mais tarde?","kén ai tchék áut lêit","hotel",2,"'Late' = tarde; o oposto é 'early'."),
(13,"A table for two, please.","Uma mesa para dois, por favor.","a têibol fór tú, plíz","restaurante",1,"Troque 'two' pelo tamanho do grupo."),
(14,"Can I see the menu?","Posso ver o cardápio?","kén ai sí da méniu","restaurante",1,"'Menu' é cardápio, não 'menú' do dia."),
(15,"Without nuts, please.","Sem castanhas/nozes, por favor.","uidáut nâts, plíz","restaurante",2,"Essencial para quem tem alergia."),
(16,"The bill, please.","A conta, por favor.","da bil, plíz","restaurante",1,"Nos EUA também se ouve 'the check'."),
(17,"How much is the ticket?","Quanto custa a passagem?","ráu mâtch is da tíket","transporte",1,"'How much' pergunta preço de qualquer coisa."),
(18,"Does this bus go downtown?","Este ônibus vai para o centro?","dâz dis bâs gou dáuntaun","transporte",2,"'Downtown' é o centro da cidade."),
(19,"Stop here, please.","Pare aqui, por favor.","stóp rir, plíz","transporte",1,"Para táxi e ônibus sob demanda."),
(20,"I need a taxi.","Preciso de um táxi.","ai níd a téksi","transporte",1,"'I need' = eu preciso de…"),
(21,"I need help, please.","Preciso de ajuda, por favor.","ai níd rélp, plíz","emergência",1,"A frase mais importante da lista."),
(22,"Call an ambulance!","Chame uma ambulância!","kól an êmbiulans","emergência",1,"Direta e urgente, sem rodeios."),
(23,"I lost my passport.","Perdi meu passaporte.","ai lóst mai péssport","emergência",2,"'Lost' é o passado de 'lose' (perder)."),
(24,"Where is the nearest pharmacy?","Onde fica a farmácia mais próxima?","uér is da nírest fârmaci","emergência",2,"'Nearest' = mais próximo(a)."),
]
FRASES=[{"id":i,"ingles":en,"portugues":pt,"pronuncia":pr,"categoria":c,"nivel":n,"dica":d}
        for i,en,pt,pr,c,n,d in _DADOS]
CATEGORIAS=["cumprimentos","aeroporto","hotel","restaurante","transporte","emergência"]

def _norm(s):
    s=unicodedata.normalize("NFKD",str(s).lower())
    return "".join(c for c in s if not unicodedata.combining(c)).strip()

def buscar(termo="",categoria=None):
    if categoria and categoria not in CATEGORIAS:
        raise ErroIngles(f"categoria desconhecida: {categoria} (use {', '.join(CATEGORIAS)})")
    t=_norm(termo)
    return [f for f in FRASES if (not categoria or f["categoria"]==categoria)
            and (not t or t in _norm(f["ingles"]+" "+f["portugues"]+" "+f["categoria"]))]

def montar_quiz(quantidade=8,categoria=None):
    """Quiz determinístico: seleção espaçada e opções giradas pelo id."""
    if not isinstance(quantidade,int) or isinstance(quantidade,bool) or not 1<=quantidade<=len(FRASES):
        raise ErroIngles("quantidade deve ser um inteiro entre 1 e 24")
    base=buscar("",categoria)
    if quantidade>len(base): raise ErroIngles(f"só há {len(base)} frases nessa categoria")
    passo=max(1,len(base)//quantidade)
    escolhidas=[]; idx=0
    while len(escolhidas)<quantidade:
        f=base[idx%len(base)]
        if f not in escolhidas: escolhidas.append(f)
        idx+=passo
    perguntas=[]
    for f in escolhidas:
        outras=[x["portugues"] for x in FRASES if x["id"]!=f["id"]]
        distratoras=[outras[(f["id"]*3+k*7)%len(outras)] for k in range(3)]
        opcoes=distratoras[:]; opcoes.insert(f["id"]%4,f["portugues"])
        perguntas.append({"id":f["id"],"ingles":f["ingles"],"pronuncia":f["pronuncia"],
                          "categoria":f["categoria"],"opcoes":opcoes})
    return perguntas

def corrigir(respostas,quantidade=8):
    """respostas: {id: texto da opção ou índice 0-3}. Devolve placar e revisão."""
    if not isinstance(respostas,dict) or not respostas:
        raise ErroIngles("envie respostas como objeto {id: opção}")
    quiz={p["id"]:p for p in montar_quiz(quantidade)}
    detalhes=[]; acertos=0
    for chave,valor in respostas.items():
        try: pid=int(chave)
        except (TypeError,ValueError): raise ErroIngles(f"id inválido: {chave!r}")
        if pid not in quiz: raise ErroIngles(f"id {pid} não está neste quiz")
        p=quiz[pid]; frase=next(f for f in FRASES if f["id"]==pid)
        if isinstance(valor,int) and not isinstance(valor,bool):
            if not 0<=valor<len(p["opcoes"]): raise ErroIngles(f"índice fora das opções no id {pid}")
            dada=p["opcoes"][valor]
        else: dada=str(valor)
        certa=_norm(dada)==_norm(frase["portugues"]); acertos+=certa
        detalhes.append({"id":pid,"ingles":frase["ingles"],"sua_resposta":dada,
                         "correta":frase["portugues"],"acertou":certa,"dica":frase["dica"]})
    total=len(detalhes); pct=round(100*acertos/total)
    nivel=("pronto para viajar" if pct>=85 else "quase lá" if pct>=60
           else "continue praticando" if pct>=35 else "comece pelos cumprimentos")
    return {"acertos":acertos,"total":total,"percentual":pct,"nivel":nivel,
            "revisar":[d["id"] for d in detalhes if not d["acertou"]],"detalhes":detalhes}

def plano(dias=7,minutos=15):
    if not isinstance(dias,int) or isinstance(dias,bool) or not 1<=dias<=30: raise ErroIngles("dias deve ser 1..30")
    if not isinstance(minutos,int) or isinstance(minutos,bool) or not 5<=minutos<=120: raise ErroIngles("minutos deve ser 5..120")
    agenda=[]
    for d in range(1,dias+1):
        cat=CATEGORIAS[(d-1)%len(CATEGORIAS)]
        agenda.append({"dia":d,"categoria":cat,"minutos":minutos,
                       "frases":[f["id"] for f in buscar("",cat)],
                       "revisao_dia":d+3 if d+3<=dias else None})
    return {"dias":dias,"minutos_por_dia":minutos,"total_minutos":dias*minutos,"agenda":agenda}

def demo():
    quiz=montar_quiz(8)
    respostas={str(p["id"]):next(f["portugues"] for f in FRASES if f["id"]==p["id"]) for p in quiz}
    ultima=str(quiz[-1]["id"])
    respostas[ultima]=next(o for o in quiz[-1]["opcoes"] if o!=respostas[ultima])
    return {"agente":"ara154","nome":"Inglês Essencial","data_referencia":DATA_REFERENCIA,
            "total_frases":len(FRASES),"categorias":dict(Counter(f["categoria"] for f in FRASES)),
            "frases":FRASES,"quiz":quiz,"resultado_exemplo":corrigir(respostas),
            "plano":plano(7,15),
            "nota":"Demonstração offline com dados fixos; pronúncias são aproximações para brasileiros."}

def _esc(s): return str(s).replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")
def grafico_svg():
    cont=Counter(f["categoria"] for f in FRASES); maior=max(cont.values()); linhas=[]
    for i,cat in enumerate(CATEGORIAS):
        y=86+i*52; w=int(420*cont[cat]/maior)
        linhas.append(f'<text x="36" y="{y+20}" class="rot">{_esc(cat)}</text>'
          f'<rect x="190" y="{y}" width="{w}" height="30" rx="15" fill="url(#g)"/>'
          f'<text x="{206+w}" y="{y+20}" class="num">{cont[cat]}</text>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="760" height="430" viewBox="0 0 760 430">'
      '<defs><linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="#0369a1"/>'
      '<stop offset="1" stop-color="#38bdf8"/></linearGradient></defs>'
      '<rect width="760" height="430" rx="24" fill="#050b18"/>'
      '<style>.tit{font:700 26px system-ui;fill:#e0f2fe}.rot{font:16px system-ui;fill:#bae6fd}'
      '.num{font:700 18px system-ui;fill:#38bdf8}.sub{font:14px system-ui;fill:#7dd3fc}</style>'
      '<text x="36" y="44" class="tit">ARA 154 · Inglês Essencial</text>'
      '<text x="36" y="68" class="sub">Frases de sobrevivência por categoria (24 no total)</text>'
      + "".join(linhas) + "</svg>\n")
