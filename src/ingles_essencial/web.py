PAGINA=r"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 154 · Inglês Essencial</title><style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;color:#e0f2fe;
background:radial-gradient(900px 500px at 85% -10%,#0c4a6e55,transparent),linear-gradient(160deg,#050b18,#071426 60%,#04101f);min-height:100vh}
header{max-width:1120px;margin:auto;padding:34px 22px 6px;display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap}
h1{margin:0;font-size:clamp(30px,5vw,52px);letter-spacing:-.02em}h1 span{color:#38bdf8;text-shadow:0 0 24px #38bdf888}
.sub{color:#93c5fd;margin:6px 0}.pill{display:inline-block;padding:7px 14px;border:1px solid #38bdf855;border-radius:999px;
background:#ffffff10;backdrop-filter:blur(10px);color:#bae6fd;margin:0 6px 8px 0;cursor:pointer}
.pill.on{background:#0284c7;color:#fff;box-shadow:0 0 18px #38bdf866}
main{max-width:1120px;margin:auto;padding:14px 22px 44px;display:grid;grid-template-columns:1.25fr .75fr;gap:18px}
@media(max-width:820px){main{grid-template-columns:1fr}}
.card{background:linear-gradient(150deg,#ffffff14,#ffffff06);border:1px solid #7dd3fc33;border-radius:24px;
padding:22px;backdrop-filter:blur(14px);box-shadow:0 18px 44px #0008}
.hero{min-height:300px;display:flex;flex-direction:column;justify-content:center;text-align:center;
background:linear-gradient(150deg,#082f49cc,#0c4a6e66),#ffffff08}
.hero .cat{color:#38bdf8;text-transform:uppercase;letter-spacing:.22em;font-size:12px}
.hero .en{font-size:clamp(30px,5.4vw,54px);font-weight:800;line-height:1.08;margin:14px 0}
.hero .pr{color:#7dd3fc;font-size:20px}.hero .pt{font-size:24px;color:#f0f9ff;min-height:32px}
button{background:#0284c7;color:#fff;border:0;border-radius:999px;padding:11px 20px;font:inherit;cursor:pointer;
box-shadow:0 0 16px #38bdf855}button.ghost{background:#ffffff14;border:1px solid #7dd3fc55;box-shadow:none}
.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}.stat{text-align:center;padding:16px 6px}
.stat b{font-size:38px;color:#38bdf8;display:block}.stat span{color:#93c5fd;font-size:13px}
.frase{border-bottom:1px solid #7dd3fc22;padding:11px 2px}.frase b{font-size:17px}.frase small{color:#93c5fd;display:block}
.op{display:block;width:100%;text-align:left;margin:8px 0;background:#ffffff10;border:1px solid #7dd3fc33;box-shadow:none}
.nota{color:#93c5fd;font-size:13px}
</style></head><body>
<header><div><h1>Inglês <span>Essencial</span></h1>
<p class="sub">ARA 154 · primeiras frases e vocabulário de sobrevivência · 127.0.0.1:1540</p>
<div id="cats"></div></div><div class="card stats" style="min-width:320px">
<div class="stat"><b id="n-frases">–</b><span>frases</span></div>
<div class="stat"><b>6</b><span>categorias</span></div>
<div class="stat"><b id="n-placar">–</b><span>no quiz</span></div></div></header>
<main><section>
<div class="card hero"><div class="cat" id="h-cat">flashcard</div><div class="en" id="h-en">…</div>
<div class="pr" id="h-pr"></div><div class="pt" id="h-pt"></div>
<p><button id="virar">Virar cartão</button> <button class="ghost" id="proxima">Próxima frase →</button></p></div>
<div class="card" style="margin-top:18px"><h2>Frases da categoria</h2><div id="lista"></div></div></section>
<aside><div class="card"><h2>Quiz de viagem</h2><p class="nota">O que significa a frase? O placar é corrigido localmente pela API.</p>
<div id="quiz"></div><p id="resultado"></p></div>
<div class="card" style="margin-top:18px"><h2>Plano de 7 dias</h2><div id="plano"></div>
<p class="nota">15 minutos por dia, uma categoria por vez, revisão três dias depois. Tudo offline, nada sai da máquina.</p></div></aside></main>
<script>
let dados=null,cat='todas',i=0,virado=false,respostas={};
const $=id=>document.getElementById(id),esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
function filtradas(){return dados.frases.filter(f=>cat==='todas'||f.categoria===cat)}
function heroi(){const l=filtradas(),f=l[i%l.length];$('h-cat').textContent=f.categoria+' · nível '+f.nivel;
$('h-en').textContent=f.ingles;$('h-pr').textContent='/ '+f.pronuncia+' /';
$('h-pt').textContent=virado?f.portugues+' — '+f.dica:'';
$('lista').innerHTML=l.map(x=>'<div class="frase"><b>'+esc(x.ingles)+'</b><small>'+esc(x.portugues)+' · /'+esc(x.pronuncia)+'/</small></div>').join('')}
function quiz(){const p=dados.quiz[Object.keys(respostas).length];
if(!p){fetch('/api/quiz',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({respostas})})
.then(r=>r.json()).then(r=>{$('n-placar').textContent=r.acertos+'/'+r.total;
$('resultado').innerHTML='<b>'+r.percentual+'%</b> · '+esc(r.nivel)+'<br><span class="nota">Revisar ids: '+(r.revisar.join(', ')||'nenhum')+'</span>';
$('quiz').innerHTML='<button onclick="respostas={};quiz()">Jogar de novo</button>'});return}
$('quiz').innerHTML='<p><b>'+esc(p.ingles)+'</b><br><span class="nota">/'+esc(p.pronuncia)+'/ · '+esc(p.categoria)+'</span></p>'+
p.opcoes.map(o=>'<button class="op" data-op="'+esc(o)+'">'+esc(o)+'</button>').join('');
document.querySelectorAll('.op').forEach(b=>b.onclick=()=>{respostas[p.id]=b.dataset.op;quiz()})}
fetch('/api/demo').then(r=>r.json()).then(d=>{dados=d;$('n-frases').textContent=d.total_frases;
$('cats').innerHTML=['todas',...Object.keys(d.categorias)].map(c=>'<span class="pill'+(c==='todas'?' on':'')+'" data-c="'+c+'">'+c+'</span>').join('');
document.querySelectorAll('.pill').forEach(p=>p.onclick=()=>{cat=p.dataset.c;i=0;virado=false;
document.querySelectorAll('.pill').forEach(x=>x.classList.toggle('on',x===p));heroi()});
$('plano').innerHTML=d.plano.agenda.map(a=>'<div class="frase"><b>Dia '+a.dia+'</b> · '+esc(a.categoria)+'<small>'+a.minutos+' min'+(a.revisao_dia?' · revisar no dia '+a.revisao_dia:'')+'</small></div>').join('');
heroi();quiz()});
$('virar').onclick=()=>{virado=!virado;heroi()};
$('proxima').onclick=()=>{i++;virado=false;heroi()};
</script></body></html>"""
