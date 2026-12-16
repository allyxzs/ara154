"""Gera print.png e demo.gif (PIL) refletindo a UI escura azul do ARA 154."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
RAIZ=Path(__file__).resolve().parents[1]; A=RAIZ/"assets"; A.mkdir(exist_ok=True)
def fonte(n,bold=False):
    p="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    try: return ImageFont.truetype(p,n)
    except OSError: return ImageFont.load_default()
BG=(5,11,24);NEON=(56,189,248);TEXTO=(224,242,254);SUAVE=(147,197,253);VIDRO=(16,34,58)
def cartao(d,xy,r=24): d.rounded_rectangle(xy,r,fill=VIDRO,outline=(56,120,170),width=2)
def desenhar(virado=False,placar="7/8"):
    im=Image.new("RGB",(1200,750),BG);d=ImageDraw.Draw(im)
    for i in range(28): d.ellipse([840+i*8,-190+i*5,1380,-190+i*5+430],outline=(12,74,110))
    d.text((48,38),"Inglês Essencial",font=fonte(52,True),fill=TEXTO)
    d.text((50,102),"ARA 154 · frases de sobrevivência · 127.0.0.1:1540",font=fonte(20),fill=SUAVE)
    for i,c in enumerate(["todas","cumprimentos","aeroporto","hotel","restaurante"]):
        x=48+i*150;d.rounded_rectangle([x,140,x+138,178],19,fill=(2,132,199) if i==0 else VIDRO,outline=NEON)
        d.text((x+16,149),c,font=fonte(16),fill=TEXTO)
    cartao(d,[48,205,760,545]);d.text((90,238),"AEROPORTO · NÍVEL 2",font=fonte(16,True),fill=NEON)
    d.text((90,285),"Where is gate twelve?",font=fonte(46,True),fill=TEXTO)
    d.text((90,355),"/ uér is guêit tuélv /",font=fonte(26),fill=NEON)
    d.text((90,420),"Onde fica o portão 12?" if virado else "toque para virar o cartão…",
           font=fonte(30 if virado else 22),fill=TEXTO if virado else SUAVE)
    d.rounded_rectangle([90,478,300,522],22,fill=(2,132,199));d.text((128,490),"Virar cartão",font=fonte(18,True),fill=(255,255,255))
    for i,(n,r) in enumerate([("24","frases"),("6","categorias"),(placar,"no quiz")]):
        x=800+i*122;cartao(d,[x,205,x+112,330],20)
        d.text((x+18,228),n,font=fonte(34,True),fill=NEON);d.text((x+14,282),r,font=fonte(14),fill=SUAVE)
    cartao(d,[800,355,1152,545]);d.text((830,378),"Quiz de viagem",font=fonte(24,True),fill=TEXTO)
    d.text((830,425),"The bill, please.",font=fonte(22,True),fill=TEXTO)
    for i,o in enumerate(["A conta, por favor.","O cardápio","Uma mesa"]):
        y=462+i*34;d.rounded_rectangle([830,y,1122,y+28],14,fill=(6,95,70) if i==0 and virado else (22,48,78),outline=NEON)
        d.text((844,y+5),o,font=fonte(15),fill=TEXTO)
    cartao(d,[48,575,1152,705]);d.text((80,598),"Plano de 7 dias · 15 min/dia",font=fonte(24,True),fill=TEXTO)
    for i in range(7):
        x=80+i*148;d.rounded_rectangle([x,645,x+128,682],16,fill=(2,132,199) if i<3 else VIDRO,outline=NEON)
        d.text((x+16,654),f"dia {i+1}",font=fonte(16),fill=TEXTO)
    return im
desenhar(True).save(A/"print.png")
frames=[desenhar(False,"–"),desenhar(True,"–"),desenhar(True,"7/8"),desenhar(True,"8/8")]
frames[0].save(A/"demo.gif",save_all=True,append_images=frames[1:],duration=900,loop=0)
print("assets em",A)
