#!/usr/bin/env python3
"""Vídeo sem som para os Stories (1080x1920, MP4) com as fotos da Jhuliana e textos já liberados.
Uso: python3 gerar_stories.py PASTA_FOTOS PASTA_SAIDA
Cada cena: foto com zoom lento + texto que entra em fade. Última cena: cartão marrom com o logo.
"""
import sys, json, base64, pathlib, subprocess, tempfile
from PIL import Image

AQUI = pathlib.Path(__file__).resolve().parent
IMG = AQUI.parents[1] / "site" / "img"
FOTOS, SAIDA = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
SAIDA.mkdir(parents=True, exist_ok=True)
W, H, FPS, DUR, XF = 1080, 1920, 30, 4.5, 0.6

# Textos repetidos do P1 e da bio, já liberados pelo revisor. Nada novo.
CENAS = [
    dict(foto="foto-poltrona-com-nome.jpg", pos=(0.5, 0.35), caber=True, titulo="Advogada civil em<br>São José <em>(SC)</em>", sub="Imóveis, contratos, saúde, seguros, consumidor e trabalho"),
    dict(foto="nova-6.jpg", pos=(0.5, 0.25), titulo="Mais de <em>15 anos</em><br>de advocacia", sub="na área cível"),
    dict(foto="nova-7.jpg", caixa=(0.53, 0.12, 0.66), quente=True, titulo="Online ou <em>presencial</em>", sub="Por videochamada ou em Campinas, São José (SC), com hora marcada"),
    dict(foto="nova-10.jpg", caixa=(0.52, 0.0, 0.64), titulo="Você fala <em>direto</em><br>comigo", sub="Respondo às mensagens em até 24&nbsp;horas úteis, de segunda a sexta"),
    dict(cartao=True),
]

CSS = """@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,600;1,500&family=Montserrat:wght@500;600&display=swap');
*{margin:0;padding:0;box-sizing:border-box} html,body{width:1080px;height:1920px;background:transparent;overflow:hidden}
.c{position:absolute;inset:0;font-family:Montserrat,sans-serif;color:#F4F3F2}
.fade{position:absolute;left:0;right:0;bottom:0;height:1200px;background:linear-gradient(0deg,rgba(34,16,14,.97) 0%,rgba(34,16,14,.93) 50%,rgba(34,16,14,.55) 75%,rgba(34,16,14,0) 100%)}
.t{position:absolute;left:100px;right:100px;bottom:470px}
h1{font-variant-numeric:lining-nums;font-feature-settings:'lnum' 1;font-family:'Cormorant Garamond',serif;font-weight:600;font-size:108px;line-height:1.0}
h1 em{font-style:italic;font-weight:500;color:#E09A66}
.f{width:150px;height:5px;background:linear-gradient(100deg,#A45D3B,#E09A66);margin:44px 0 36px}
.s{font-size:44px;line-height:1.4;opacity:.95}
.rod{position:absolute;left:0;right:0;bottom:300px;text-align:center;font-size:32px;font-weight:500;opacity:.9}
.card{background:#22100E}
.card .m{position:absolute;left:50%;top:560px;width:300px;transform:translateX(-50%)}
.card .n{position:absolute;left:0;right:0;top:960px;text-align:center}
.card h2{font-family:'Cormorant Garamond',serif;font-weight:600;font-size:96px}
.card h2 em{font-style:italic;font-weight:500;color:#E09A66}
.card p{font-size:40px;margin-top:22px;opacity:.92}
.card .site{margin-top:70px;font-size:42px;font-weight:600;color:#E09A66;letter-spacing:.02em}
"""

def uri(p): return "data:image/png;base64," + base64.b64encode(open(p, "rb").read()).decode()

def html_texto(c):
    if c.get("cartao"):
        return f'''<div class="c card"><img class="m" src="{uri(IMG/'monograma-cobre.png')}"><div class="n"><h2>Jhuliana <em>Domingos</em></h2>
<p>Advogada civil · OAB/SC 31.877</p><p class="site">jhulianadomingos.adv.br</p></div></div>'''
    return f'''<div class="c"><div class="fade"></div><div class="t"><h1>{c["titulo"]}</h1><div class="f"></div><div class="s">{c["sub"]}</div></div>
<div class="rod">Jhuliana Domingos · Advogada · OAB/SC 31.877</div></div>'''

def fundo(c, destino):
    """Recorta a foto em 9:16 no ponto pedido, em 2x para o zoom ficar nítido."""
    im = Image.open(FOTOS / c["foto"]).convert("RGB")
    w, h = im.size; alvo = 9 / 16
    if c.get("caber"):  # mostra a largura inteira (o nome nos dois lados) e completa com a cor do fundo da foto
        im = im.resize((W * 2, int(h * W * 2 / w)), Image.LANCZOS)
        cor = tuple(int(sum(v) / len(v)) for v in zip(*list(im.crop((0, 0, im.width, 40)).resize((im.width // 8, 5)).getdata())))
        tela = Image.new("RGB", (W * 2, H * 2), cor); tela.paste(im, (0, 0))
        faixa = Image.new("RGB", (W * 2, 200), cor)
        mask = Image.linear_gradient("L").resize((W * 2, 200))
        tela.paste(faixa, (0, im.height - 200), mask)
        tela.save(destino, quality=95); return
    if c.get("caixa"):  # recorte fechado no rosto (cx, topo, largura em fração), tira cenário e objetos com marca
        cx, topo, fr = c["caixa"]; cw = int(w * fr); ch = int(cw / alvo)
        x = min(max(int(w * cx - cw / 2), 0), w - cw); y = min(int(h * topo), h - ch)
        im = im.crop((x, y, x + cw, y + ch))
        if c.get("quente"):  # P&B levemente aquecido para combinar com o marrom
            from PIL import ImageOps
            im = ImageOps.colorize(im.convert("L"), black="#1a0c0a", white="#f3e6dc", mid="#8a6a5a")
        im.resize((W * 2, H * 2), Image.LANCZOS).save(destino, quality=95); return
    if w / h > alvo:
        cw = int(h * alvo); x = int((w - cw) * c["pos"][0]); im = im.crop((x, 0, x + cw, h))
    else:
        ch = int(w / alvo); y = int((h - ch) * c["pos"][1]); im = im.crop((0, y, w, y + ch))
    im.resize((W * 2, H * 2), Image.LANCZOS).save(destino, quality=95)

def main():
    tmp = pathlib.Path(tempfile.mkdtemp())
    pags, clips = [], []
    for i, c in enumerate(CENAS):
        f = tmp / f"t{i}.html"
        f.write_text(f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{html_texto(c)}</body></html>", encoding="utf-8")
        pags.append((str(f), str(tmp / f"t{i}.png")))
    js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});"
          "for(const [h,o] of %s){await p.goto('file://'+h,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:o,omitBackground:true});}await b.close();})();" % json.dumps(pags))
    subprocess.run(["node", "-e", js], check=True)
    n = int(DUR * FPS)
    for i, c in enumerate(CENAS):
        out = tmp / f"c{i}.mp4"; txt = tmp / f"t{i}.png"
        if c.get("cartao"):
            filt = f"[0:v]format=rgba,fade=in:st=0.2:d=0.8:alpha=1[t];color=c=0x22100E:s={W}x{H}:d={DUR}:r={FPS}[b];[b][t]overlay=0:0:format=auto,format=yuv420p[v]"
            args = ["-loop", "1", "-t", str(DUR), "-i", str(txt)]
        else:
            bg = tmp / f"b{i}.jpg"; fundo(c, bg)
            z0 = c.get("zoom_ini", 1.0)
            zoom = f"{z0}+{0.08 / n:.6f}*on"
            filt = (f"[0:v]zoompan=z='{zoom}':x='iw/2-(iw/zoom/2)':y='{"0" if c.get("topo") else "ih/2-(ih/zoom/2)"}':d={n}:s={W}x{H}:fps={FPS}[b];"
                    f"[1:v]format=rgba,fade=in:st=0.35:d=0.7:alpha=1[t];[b][t]overlay=0:0:format=auto,format=yuv420p[v]")
            args = ["-loop", "1", "-i", str(bg), "-loop", "1", "-t", str(DUR), "-i", str(txt)]
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *args, "-filter_complex", filt, "-map", "[v]",
                        "-t", str(DUR), "-r", str(FPS), "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", str(out)], check=True)
        clips.append(out)
    # junta com transição suave entre as cenas
    ins, chain, ult, off = [], "", "0:v", 0.0
    for i, cl in enumerate(clips):
        ins += ["-i", str(cl)]
    for i in range(1, len(clips)):
        off += DUR - XF
        lab = f"x{i}"
        chain += f"[{ult}][{i}:v]xfade=transition=fade:duration={XF}:offset={off:.2f}[{lab}];"
        ult = lab
    chain += f"[{ult}]format=yuv420p[v]"
    final = SAIDA / "stories-apresentacao.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", chain, "-map", "[v]", "-an",
                    "-c:v", "libx264", "-crf", "20", "-preset", "slow", "-movflags", "+faststart", "-r", str(FPS), str(final)], check=True)
    print(final)

if __name__ == "__main__":
    main()
