#!/usr/bin/env python3
"""Gera lâminas 1080x1350 (PNG) de um carrossel a partir de um JSON.
Uso: python3 gerar_carrossel.py carrossel.json pasta_saida
Cada lâmina: {"tipo": "capa"|"texto"|"lista"|"final", "tag", "titulo", "sub", "paragrafos": [], "itens": [], "fonte"}
"""
import json, sys, html, base64, pathlib, subprocess, tempfile

RAIZ = pathlib.Path(__file__).resolve().parents[2]
IMG = RAIZ / "site" / "img"
def jpg(p): return "data:image/jpeg;base64," + base64.b64encode(open(p, "rb").read()).decode()
def uri(p): return "data:image/png;base64," + base64.b64encode(open(p, "rb").read()).decode()


ILU = {
 "remedio": '<svg viewBox="0 0 200 200"><rect x="40" y="30" width="120" height="140" rx="14"/><circle cx="75" cy="65" r="13"/><circle cx="125" cy="65" r="13"/><circle cx="75" cy="100" r="13"/><circle cx="125" cy="100" r="13"/><circle cx="75" cy="135" r="13"/><circle cx="125" cy="135" r="13"/></svg>',
 "coracao": '<svg viewBox="0 0 200 200"><path d="M100 168C50 132 24 104 24 74c0-22 17-40 39-40 15 0 28 8 37 21 9-13 22-21 37-21 22 0 39 18 39 40 0 30-26 58-76 94z"/><path d="M58 96h24l10-20 16 40 10-20h26"/></svg>',
 "nota": '<svg viewBox="0 0 200 200"><path d="M50 20h72l32 32v128H50z"/><path d="M122 20v32h32"/><path d="M72 80h60M72 104h60M72 128h36"/><circle cx="140" cy="150" r="24"/><path d="M157 167l20 20"/></svg>',
 "tribunal": '<svg viewBox="0 0 200 200"><path d="M24 70 100 28l76 42z"/><path d="M34 70h132M34 160h132M26 176h148"/><path d="M52 82v66M82 82v66M118 82v66M148 82v66"/></svg>',
 "lista": '<svg viewBox="0 0 200 200"><rect x="40" y="24" width="120" height="156" rx="10"/><path d="M74 24v-8h52v8"/><path d="M62 66l8 8 14-16M96 68h44M62 104l8 8 14-16M96 106h44M62 142l8 8 14-16M96 144h44"/></svg>',
 "remedio_grande": '<svg viewBox="0 0 400 400"><g transform="rotate(-14 200 200)"><rect x="70" y="60" width="200" height="270" rx="26"/><rect x="84" y="74" width="172" height="242" rx="18" stroke-width="2" opacity=".5"/><circle cx="130" cy="120" r="26"/><circle cx="210" cy="120" r="26"/><circle cx="130" cy="195" r="26"/><circle cx="210" cy="195" r="26"/><circle cx="130" cy="270" r="26"/><circle cx="210" cy="270" r="26" stroke-dasharray="6 8" opacity=".55"/></g><g transform="rotate(32 300 300)"><rect x="236" y="268" width="150" height="62" rx="31"/><path d="M311 268v62"/></g></svg>',
 "casa": '<svg viewBox="0 0 200 200"><path d="M24 96 100 32l76 64"/><path d="M44 82v90h112V82"/><path d="M84 172v-50h32v50"/><circle cx="148" cy="44" r="0"/></svg>',
 "cartao": '<svg viewBox="0 0 200 200"><rect x="20" y="50" width="160" height="104" rx="12"/><path d="M20 80h160M44 126h50M118 126h22"/></svg>',
 "chave": '<svg viewBox="0 0 200 200"><circle cx="62" cy="100" r="34"/><circle cx="62" cy="100" r="10"/><path d="M96 100h84M150 100v24M170 100v18"/></svg>',
 "lupa": '<svg viewBox="0 0 200 200"><circle cx="86" cy="86" r="52"/><path d="M124 124l52 52"/><path d="M62 86h48M86 62v48"/></svg>',
 "pessoa": '<svg viewBox="0 0 200 200"><circle cx="100" cy="64" r="30"/><path d="M40 176c4-40 30-62 60-62s56 22 60 62"/></svg>',
 "conversa": '<svg viewBox="0 0 200 200"><path d="M24 40h120v80H80l-32 28v-28H24z"/><path d="M144 72h32v76h-20v22l-26-22H96v-28"/></svg>',
 "pasta": '<svg viewBox="0 0 200 200"><path d="M20 54h56l14 16h90v100H20z"/><path d="M20 84h160"/><path d="M60 40h60v14"/><rect x="70" y="108" width="60" height="40" rx="4"/><path d="M84 122h32M84 134h20"/></svg>',
}

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&family=Montserrat:wght@400;500;600&display=swap');
* { box-sizing: border-box; margin: 0; padding: 0; }
body { width: 1080px; height: 1350px; overflow: hidden; }
.l { position: relative; width: 1080px; height: 1350px; background: #F4F3F2; color: #22100E; font-family: Montserrat, Arial, sans-serif; padding: 150px 110px 0; }
.l.escura { background: #22100E; color: #F4F3F2; }
.tag { font-size: 28px; font-weight: 600; letter-spacing: .2em; text-transform: uppercase; color: #8A4A2B; margin-bottom: 36px; }
.escura .tag { color: #E09A66; }
.num { font-size: 30px; font-weight: 600; margin-bottom: 40px; }
.num::before { content: ""; display: block; width: 56px; height: 4px; background: linear-gradient(100deg,#A45D3B,#E09A66); margin-bottom: 22px; }
h1 { font-family: 'Cormorant Garamond', Georgia, serif; font-weight: 600; font-size: 104px; line-height: 1.0; letter-spacing: -.01em; }
h2 { font-family: 'Cormorant Garamond', Georgia, serif; font-weight: 600; font-size: 88px; line-height: 1.05; margin-bottom: 44px; }
h1 em, h2 em { font-style: italic; font-weight: 500; color: #A45D3B; }
.escura h1 em { color: #E09A66; }
.filete { width: 140px; height: 4px; background: linear-gradient(100deg,#A45D3B,#E09A66); margin: 48px 0 40px; }
.sub { font-size: 40px; line-height: 1.35; opacity: .92; }
p { font-size: 48px; line-height: 1.38; }
p + p { margin-top: 30px; }
.fonte { font-size: 30px; margin-top: 44px; opacity: .75; }
ul { list-style: none; display: grid; gap: 30px; }
li { font-size: 44px; line-height: 1.32; padding-left: 58px; position: relative; }
li::before { content: ""; position: absolute; left: 0; top: .62em; width: 34px; height: 4px; background: linear-gradient(100deg,#A45D3B,#E09A66); }
.nota { font-size: 40px; margin-top: 44px; font-weight: 500; }
.rod { position: absolute; left: 0; right: 0; bottom: 56px; text-align: center; font-size: 28px; font-weight: 500; letter-spacing: .02em; }
.marca { position: absolute; right: -140px; bottom: -120px; width: 620px; opacity: .07; }
.seta { position: absolute; right: 110px; bottom: 130px; font-size: 30px; font-weight: 600; color: #8A4A2B; letter-spacing: .08em; }
.mono { position: absolute; top: 120px; right: 110px; width: 110px; }
.ilu { position: absolute; left: 110px; bottom: 150px; width: 150px; height: 150px; }
.l h2 { max-width: 680px; }
.ilu.grande { top: auto; bottom: 190px; right: auto; left: 110px; width: 340px; height: 340px; }
.ilu.grande svg { stroke-width: 3; }
.ilu svg { width: 100%; height: 100%; fill: none; stroke: #A45D3B; stroke-width: 4.5; stroke-linecap: round; stroke-linejoin: round; }
.capa-foto { position: absolute; right: 0; top: 0; width: 640px; height: 1350px; object-fit: cover; object-position: 40% 30%; }
.capa-fade { position: absolute; right: 0; top: 0; width: 640px; height: 1350px; background: linear-gradient(90deg, #22100E 0%, rgba(34,16,14,.85) 22%, rgba(34,16,14,0) 60%), linear-gradient(0deg, #22100E 0%, rgba(34,16,14,0) 35%); }
.capa-txt { position: relative; z-index: 2; width: 640px; padding-top: 300px; }
.capa-txt h1 { font-size: 92px; }
.fim-foto { position: absolute; left: 0; top: 0; width: 1080px; height: 860px; object-fit: cover; object-position: 50% 25%;  }
.fim-fade { position: absolute; left: 0; top: 0; width: 1080px; height: 860px; background: linear-gradient(0deg, #22100E 0%, rgba(34,16,14,0) 45%); }
.fim-txt { position: absolute; left: 110px; right: 110px; top: 760px; color: #F4F3F2; }
.fim-txt h2 { color: #F4F3F2; font-size: 72px; margin-bottom: 18px; }
.fim-txt p { font-size: 34px; opacity: .9; }
.fim-txt .cta { font-size: 46px; line-height: 1.3; opacity: 1; margin-bottom: 30px; font-weight: 500; }
.busca { display: flex; align-items: center; gap: 22px; background: #fff; border: 2px solid rgba(34,16,14,.22); border-radius: 999px; height: 112px; padding: 0 40px; font-size: 38px; color: #4a3a37; margin-bottom: 56px; white-space: nowrap; overflow: hidden; max-width: 860px; }
.lupinha { width: 34px; height: 34px; border: 5px solid #A45D3B; border-radius: 50%; position: relative; flex: none; }
.lupinha::after { content: ""; position: absolute; width: 16px; height: 5px; background: #A45D3B; right: -14px; bottom: -8px; transform: rotate(45deg); }
.capa-ilu.grande-capa { right: 90px; top: 110px !important; bottom: auto !important; width: 470px !important; height: 470px !important; }
.capa-ilu.grande-capa svg { stroke-width: 6; }
.capa-ilu { left: auto !important; bottom: 170px !important; right: 110px; width: 260px !important; height: 260px !important; }
.escura .ilu svg { stroke: #E09A66; }
.full-foto { position: absolute; inset: 0; width: 1080px; height: 1350px; object-fit: cover; object-position: 50% 40%; }
.full-fade { position: absolute; inset: 0; background: linear-gradient(0deg, #22100E 0%, rgba(34,16,14,.96) 38%, rgba(34,16,14,.35) 62%, rgba(34,16,14,.05) 85%); }
.full-txt { position: absolute; left: 110px; right: 110px; bottom: 230px; z-index: 2; }
.final { display: flex; flex-direction: column; justify-content: center; height: 1100px; padding-top: 0; }
.final .logo { width: 420px; margin-top: 90px; }
.final p { font-size: 40px; }

/* lâmina de texto com foto de fundo (P3 v4) */
.cf { background: #22100E; color: #F4F3F2; }
.cf .bg { position: absolute; inset: 0; width: 1080px; height: 1350px; object-fit: cover; }
.cf .veu { position: absolute; inset: 0; background: linear-gradient(180deg, rgba(34,16,14,.90) 0%, rgba(34,16,14,.74) 45%, rgba(34,16,14,.62) 75%, rgba(34,16,14,.85) 100%); }
.cf > *:not(.bg):not(.veu):not(.rod):not(.seta) { position: relative; z-index: 2; }
.cf .rod, .cf .seta { z-index: 2; }
.cf.forte .veu { background: linear-gradient(180deg, rgba(34,16,14,.93) 0%, rgba(34,16,14,.86) 50%, rgba(34,16,14,.78) 78%, rgba(34,16,14,.90) 100%); }
.cf h2 em { color: #E09A66; }
.cf .seta { color: #E09A66; }
.cf p { color: #F1EBE7; }
.dens p { font-size: 42px; line-height: 1.34; }
.dens p + p { margin-top: 24px; }
.dens h2 { font-size: 80px; margin-bottom: 36px; }

/* layout "perfil" (P1): destaque grande, fundo alternado, anel de cobre, sem ícone */
.dq { padding: 120px 110px 0; overflow: hidden; }
.dq .topo { display: flex; justify-content: space-between; font-size: 26px; font-weight: 600; letter-spacing: .22em; text-transform: uppercase; color: #8A4A2B; position: relative; z-index: 2; }
.dq.escura .topo { color: #E09A66; }
.dq .anel { position: absolute; width: 760px; height: 760px; border-radius: 50%; border: 3px solid #A45D3B; opacity: .28; right: -330px; top: -250px; }
.dq .anel2 { position: absolute; width: 760px; height: 760px; border-radius: 50%; border: 3px solid #A45D3B; opacity: .14; right: -380px; top: -200px; }
.dq .miolo { position: absolute; left: 110px; right: 110px; top: 400px; z-index: 2; }
.dq .kick { font-size: 32px; font-weight: 600; letter-spacing: .18em; text-transform: uppercase; margin-bottom: 10px; opacity: .8; }
.dq .big { font-variant-numeric: lining-nums; font-feature-settings: 'lnum' 1; font-family: 'Cormorant Garamond', Georgia, serif; font-weight: 600; font-size: 132px; line-height: .98; letter-spacing: -.015em; }
.dq .big em { font-style: italic; font-weight: 500; color: #A45D3B; }
.dq.escura .big em { color: #E09A66; }
.dq .big .n { font-size: 300px; line-height: .8; display: inline-block; margin-right: 18px; }
.dq .linha { width: 100%; height: 2px; background: linear-gradient(90deg,#A45D3B,rgba(164,93,59,0)); margin: 56px 0 48px; }
.dq p { font-size: 46px; line-height: 1.42; max-width: 820px; }
.dq.escura p { color: #E9E1DC; }
.dq .seta { bottom: 130px; }
.dq.escura .seta { color: #E09A66; }
.dq.escura .rod { color: #F4F3F2; opacity: .85; }
.fp-foto { position: absolute; right: 0; top: 0; width: 540px; height: 1350px; object-fit: cover; object-position: 50% 20%; }
.fp-fade { position: absolute; right: 0; top: 0; width: 540px; height: 1350px; background: linear-gradient(90deg, #22100E 0%, rgba(34,16,14,0) 30%); }
.fp-txt { position: absolute; left: 90px; width: 470px; top: 0; height: 1350px; display: flex; flex-direction: column; justify-content: center; color: #F4F3F2; }
.fp-txt h2 { font-size: 84px; line-height: 1.0; margin-bottom: 26px; color: #F4F3F2; }
.fp-txt h2 em { color: #E09A66; }
.fp-txt .cargo { font-size: 28px; font-weight: 600; letter-spacing: .16em; text-transform: uppercase; color: #E09A66; margin-bottom: 60px; }
.fp-txt p { font-size: 32px; line-height: 1.45; color: #E9E1DC; }
.fp-txt p + p { margin-top: 22px; }
.fp .rod { right: auto; left: 90px; width: 470px; text-align: left; font-size: 24px; }
.fp-txt .filete { margin: 0 0 40px; width: 110px; }
"""

def lamina(d, i, total):
    t = d["tipo"]; e = html.escape
    rod = '<div class="rod">Jhuliana Domingos · Advogada · OAB/SC 31.877</div>'
    if t == "capa" and d.get("foto_full"):
        return f'''<div class="l escura"><img class="full-foto" src="{jpg(d['foto_full'])}"><div class="full-fade"></div>
<div class="full-txt"><div class="tag">{e(d.get("tag",""))}</div><h1>{d["titulo"]}</h1><div class="filete"></div><div class="sub">{e(d.get("sub",""))}</div></div><div class="seta" style="color:#E09A66;z-index:2">ARRASTE →</div>{rod}</div>'''
    if t == "capa" and d.get("foto"):
        return f'''<div class="l escura"><img class="capa-foto" src="{jpg(d['foto'])}" style="object-position:{d.get('foto_pos','40% 30%')}"><div class="capa-fade"></div>
<div class="capa-txt"><div class="tag">{e(d.get("tag",""))}</div><h1>{d["titulo"]}</h1><div class="filete"></div><div class="sub">{e(d.get("sub",""))}</div></div><div class="seta" style="color:#E09A66;z-index:2">ARRASTE →</div>{rod}</div>'''
    if t == "destaque":
        cls = "l dq escura" if d.get("escura") else "l dq"
        ps = "".join(f"<p>{e(x)}</p>" for x in d.get("paragrafos", []))
        kick = f'<div class="kick">{e(d["kicker"])}</div>' if d.get("kicker") else ''
        seta = '<div class="seta">ARRASTE →</div>' if i < total else ''
        return f'''<div class="{cls}"><div class="anel"></div><div class="anel2"></div><div class="topo"><span>{e(d.get("tag",""))}</span><span>{i:02d} / {total:02d}</span></div>
<div class="miolo">{kick}<div class="big">{d["destaque"]}</div><div class="linha"></div>{ps}</div>{seta}{rod}</div>'''
    if t == "final_painel":
        ps = "".join(f"<p>{e(x)}</p>" for x in d.get("paragrafos", []))
        return f'''<div class="l escura fp"><img class="fp-foto" src="{jpg(d['foto'])}" style="object-position:{d.get('foto_pos','50% 20%')}"><div class="fp-fade"></div>
<div class="fp-txt"><div class="filete"></div><h2>{d.get("titulo","")}</h2><div class="cargo">{d.get("cargo","")}</div>{ps}</div><div class="rod">Jhuliana Domingos · OAB/SC 31.877</div></div>'''
    if t == "final" and d.get("foto"):
        ps = "".join(f"<p>{e(x)}</p>" for x in d.get("paragrafos", []))
        return f'''<div class="l escura"><img class="fim-foto" src="{jpg(d['foto'])}"><div class="fim-fade"></div><div class="fim-txt">{('<p class="cta">'+e(d["cta"])+'</p>') if d.get("cta") else ''}<h2>{d.get("titulo","")}</h2>{ps}</div>{rod}</div>'''
    if t == "capa":
        clara = d.get("clara")
        cls = "l" if clara else "l escura"
        mono = IMG/('monograma-cobre.png')
        busca = f'<div class="busca"><span class="lupinha"></span>{e(d["busca"])}</div>' if d.get("busca") else ''
        ilu = f'<div class="ilu capa-ilu{" grande-capa" if d.get("ilustra_grande") else ""}">{ILU[d["ilustra"]]}</div>' if d.get('ilustra') else ''
        monotag = "" if d.get("ilustra_grande") else f'<img class="mono" src="{uri(mono)}">'
        return f'''<div class="{cls}">{monotag}{ilu}
<div style="padding-top:{'600' if d.get('ilustra_grande') else ('230' if busca else '300')}px">{busca}<div class="tag">{e(d.get("tag",""))}</div><h1 style="max-width:860px;{'font-size:86px' if d.get('ilustra_grande') else ''}">{d["titulo"]}</h1><div class="filete"></div><div class="sub">{e(d.get("sub",""))}</div></div><div class="seta" style="{'' if clara else 'color:#E09A66'}">ARRASTE →</div>{rod}</div>'''
    if t == "capa_velha":
        return f'''<div class="l escura"><img class="mono" src="{uri(IMG/'monograma-cobre.png')}">
<div class="seta" style="color:#E09A66">ARRASTE →</div><div style="padding-top:260px"><div class="tag">{e(d.get("tag",""))}</div><h1>{d["titulo"]}</h1><div class="filete"></div><div class="sub">{e(d.get("sub",""))}</div></div>{rod}</div>'''
    if t == "final":
        ps = "".join(f"<p>{e(x)}</p>" for x in d.get("paragrafos", []))
        return f'''<div class="l"><div class="final">{ps}<img class="logo" src="{uri(IMG/'logo-preta.png')}"></div>{rod}</div>'''
    head = f'<div class="num">{i}</div>' + (f'<h2>{d["titulo"]}</h2>' if d.get("titulo") else "")
    body = "".join(f"<p>{e(x)}</p>" for x in d.get("paragrafos", []))
    if d.get("itens"): body += "<ul>" + "".join(f"<li>{e(x)}</li>" for x in d["itens"]) + "</ul>"
    if d.get("nota"): body += f'<div class="nota">{e(d["nota"])}</div>'
    if d.get("fonte"): body += f'<div class="fonte">{e(d["fonte"])}</div>'
    seta = '<div class="seta">ARRASTE →</div>' if i < total else ''
    ilu = f'<div class="ilu{" grande" if d.get("grande") else ""}">{ILU[d["ilustra"]]}</div>' if d.get('ilustra') else ''
    marca = "" if ilu else f'<img class="marca" src="{uri(IMG/"monograma-preta.png")}">'
    dens = ' dens' if len(d.get('paragrafos', [])) >= 4 else ''
    if d.get('fundo'):
        bg = f'<img class="bg" src="{jpg(d["fundo"])}" style="object-position:{d.get("fundo_pos","50% 50%")}"><div class="veu"></div>'
        from PIL import Image, ImageStat
        lum = ImageStat.Stat(Image.open(d["fundo"]).convert("L")).mean[0]
        forte = ' forte' if lum > 70 else ''  # foto clara: véu mais escuro para o texto
        return f'<div class="l cf{dens}{forte}">{bg}{head}{body}{seta}{rod}</div>'
    return f'<div class="l{dens}">{marca}{ilu}{head}{body}{seta}{rod}</div>'

def main():
    import unicodedata
    dados = json.loads(unicodedata.normalize("NFC", open(sys.argv[1], encoding="utf-8").read()))
    out = pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
    tmp = pathlib.Path(tempfile.mkdtemp())
    pags = []
    for i, d in enumerate(dados["laminas"], 1):
        f = tmp / f"{i}.html"
        f.write_text(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{lamina(d, i, len(dados["laminas"]))}</body></html>', encoding="utf-8")
        pags.append((str(f), str(out / f'{dados["prefixo"]}-{i:02d}.png')))
    js = "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});for(const [h,o] of %s){await p.goto('file://'+h,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:o});}await b.close();})();" % json.dumps(pags)
    subprocess.run(["node", "-e", js], check=True)
    print("\n".join(o for _, o in pags))

if __name__ == "__main__":
    main()
