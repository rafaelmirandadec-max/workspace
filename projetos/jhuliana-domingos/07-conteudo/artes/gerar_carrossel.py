#!/usr/bin/env python3
"""Gera lâminas 1080x1350 (PNG) de um carrossel a partir de um JSON.
Uso: python3 gerar_carrossel.py carrossel.json pasta_saida
Cada lâmina: {"tipo": "capa"|"texto"|"lista"|"final", "tag", "titulo", "sub", "paragrafos": [], "itens": [], "fonte"}
"""
import json, sys, html, base64, pathlib, subprocess, tempfile

RAIZ = pathlib.Path(__file__).resolve().parents[2]
IMG = RAIZ / "site" / "img"
def uri(p): return "data:image/png;base64," + base64.b64encode(open(p, "rb").read()).decode()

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
ul { list-style: none; display: grid; gap: 26px; }
li { font-size: 46px; line-height: 1.32; padding-left: 58px; position: relative; }
li::before { content: ""; position: absolute; left: 0; top: .62em; width: 34px; height: 4px; background: linear-gradient(100deg,#A45D3B,#E09A66); }
.nota { font-size: 40px; margin-top: 44px; font-weight: 500; }
.rod { position: absolute; left: 0; right: 0; bottom: 56px; text-align: center; font-size: 28px; font-weight: 500; letter-spacing: .02em; }
.marca { position: absolute; right: -140px; bottom: -120px; width: 620px; opacity: .07; }
.seta { position: absolute; right: 110px; bottom: 130px; font-size: 30px; font-weight: 600; color: #8A4A2B; letter-spacing: .08em; }
.mono { position: absolute; top: 120px; right: 110px; width: 110px; }
.final { display: flex; flex-direction: column; justify-content: center; height: 1100px; padding-top: 0; }
.final .logo { width: 420px; margin-top: 90px; }
.final p { font-size: 40px; }
"""

def lamina(d, i, total):
    t = d["tipo"]; e = html.escape
    rod = '<div class="rod">Jhuliana Domingos · Advogada · OAB/SC 31.877</div>'
    if t == "capa":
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
    seta = '<div class="seta">ARRASTE →</div>' if i < total - 1 else ''
    return f'<div class="l"><img class="marca" src="{uri(IMG/"monograma-preta.png")}">{head}{body}{seta}{rod}</div>'

def main():
    dados = json.load(open(sys.argv[1], encoding="utf-8"))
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
