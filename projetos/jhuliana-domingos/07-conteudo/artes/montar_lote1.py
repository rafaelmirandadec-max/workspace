#!/usr/bin/env python3
"""Monta os JSON dos posts P1-P10 a partir de canva/posts-lote-1.csv e gera os PNG.
Uso: python3 montar_lote1.py PASTA_FOTOS PASTA_SAIDA
PASTA_FOTOS precisa ter foto-poltrona-limpa.jpg e nova-8.jpg (livro). As fotos ficam fora do repositório."""
import csv, json, sys, subprocess, pathlib, re
AQUI = pathlib.Path(__file__).parent
FOTOS, SAIDA = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
POLTRONA, LIVRO = str(FOTOS/"foto-poltrona-limpa.jpg"), str(FOTOS/"nova-8.jpg")
TERNO = str(FOTOS/"nova-6.jpg")  # terno creme, editada com IA
COM_NOME = str(FOTOS/"foto-poltrona-com-nome.jpg")  # poltrona com o nome dela dos dois lados (botões do print removidos)
CFG = {
 "P1": dict(capa="foto_full", foto=COM_NOME, ilu="pessoa", fim=TERNO),
 "P2": dict(capa="escura", ilu="conversa", fim=TERNO),
 "P3": dict(capa="foto_full", foto=str(FOTOS/"p3-capa.jpg"), ilu="pasta", fim=POLTRONA),
 "P4": dict(capa="clara", busca=True, ilu="casa", fim=TERNO),
 "P5": dict(capa="escura", busca=True, ilu="tribunal", fim=POLTRONA),
 "P6": dict(capa="clara", ilu="cartao", fim=TERNO),
 "P7": dict(capa="clara", busca=True, ilu="nota", fim=POLTRONA),
 "P8": dict(capa="escura", ilu="coracao", fim=TERNO),
 "P9": dict(capa="foto", foto=POLTRONA, ilu="lupa", fim=TERNO),
 "P10": dict(capa="clara", busca=True, ilu="chave", fim=POLTRONA),
}
def ital(t):
    # último trecho significativo do título em itálico cobre
    m = re.match(r"^(.*\s)(\S+[?.!]?)$", t.strip())
    if not m: return t
    w = m.group(2); pont = w[-1] if w[-1] in "?.!" else ""; w = w.rstrip("?.!")
    return f"{m.group(1)}<em>{w}</em>{pont}"
def lamina(txt):
    segs = [x.strip() for x in txt.split(" / ") if x.strip()]
    d = {"tipo": "texto"}
    if segs and len(segs) > 1 and len(segs[0]) <= 48 and not re.match(r"^\d\.", segs[0]):
        d["titulo"] = ital(segs[0].rstrip(":")); segs = segs[1:]
    d["paragrafos"] = segs
    return d
rows = list(csv.DictReader(open(AQUI.parent/"canva"/"posts-lote-1.csv", encoding="utf-8-sig")))
SO = sys.argv[3:]  # opcional: gerar só alguns posts (ex.: P1)
for r in [x for x in rows if not SO or x["post"] in SO]:
    pid = r["post"]; c = CFG[pid]
    capa = {"tipo": "capa", "titulo": ital(r["capa_titulo"]), "ilustra": c["ilu"]}
    if c.get("busca"): capa["busca"] = r["capa_subtitulo"]
    else: capa["sub"] = r["capa_subtitulo"]
    if c["capa"] == "foto_full":
        capa["foto_full"] = c["foto"]; capa.pop("ilustra")
    if c["capa"] == "foto":
        capa["foto"] = c["foto"]; capa.pop("ilustra")
        capa["foto_pos"] = "88% 30%" if c["foto"] == LIVRO else "40% 30%"
    if c["capa"] == "clara": capa["clara"] = True
    lams = [capa]
    for k in ["lamina_2","lamina_3","lamina_4","lamina_5","lamina_6","lamina_7"]:
        if r.get(k, "").strip():
            l = lamina(r[k])
            if pid != "P3": l["ilustra"] = c["ilu"]  # P3 v3: 4 situações por lâmina; o ícone cobria a última linha, fica a marca-d'água
            else:  # P3 v4: foto de fundo por área (Unsplash, ver primeiros-posts.md)
                l["fundo"] = str(FOTOS/f"p3-fundo-{len(lams)+1}.jpg")
            lams.append(l)
    fim = [x.strip() for x in r["lamina_final"].split(" / ") if x.strip()]
    lams.append({"tipo": "final", "foto": c["fim"], "titulo": "Jhuliana <em>Domingos</em>", "paragrafos": fim})
    if pid == "P1":  # layout "perfil", diferente dos outros carrosséis
        DQ = [("Mais de", '<span class="n">15</span><em>anos</em>'), ("", 'Online ou <em>presencial</em>'),
              ("", 'Você fala <em>direto</em> comigo'), ("Resposta em até", '24&nbsp;horas <em>úteis</em>'), ("", 'Conteúdo <em>informativo</em>')]
        for k, l in enumerate(lams[1:-1]):
            kick, big = DQ[k]
            pars = [x.replace("24 horas", "24\u00a0horas") for x in l["paragrafos"]]
            if k == 4: pars = pars[:1]  # revisor 08/12, A1: a 2ª frase ficava sob o "Arraste"
            lams[k+1] = {"tipo": "destaque", "tag": "Quem atende", "kicker": kick, "destaque": big, "paragrafos": pars, "escura": k % 2 == 1}
        lams[-1] = {"tipo": "final_painel", "foto": c["fim"], "foto_pos": "45% 15%", "titulo": "Jhuliana <em>Domingos</em>", "cargo": "Advogada civil<br>OAB/SC 31.877", "paragrafos": fim}
    j = AQUI/"lote1"/f"{pid}.json"; j.parent.mkdir(exist_ok=True)
    j.write_text(json.dumps({"prefixo": pid, "laminas": lams}, ensure_ascii=False, indent=1), encoding="utf-8")
    subprocess.run([sys.executable, str(AQUI/"gerar_carrossel.py"), str(j), str(SAIDA/pid)], check=True, stdout=subprocess.DEVNULL)
    print(pid, len(lams), "lâminas")
