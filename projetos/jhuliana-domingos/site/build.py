#!/usr/bin/env python3
"""Monta os blocos HTML do site jhulianadomingos.adv.br.

Saída:
  blocos/<pagina>.html   -> trecho para colar no bloco de código da Full Funnel
  (opcional) --preview <pasta> -> páginas completas para ver no navegador, com imagens locais

Marcadores que o Rafael troca na Full Funnel (procurar e substituir em cada bloco):
  WHATSAPP_NUMERO  -> número com DDI e DDD, só dígitos (ex.: 5548999999999)
  LOGO_ESCURO_URL  -> logo-preta.png enviado à mídia da Full Funnel
  LOGO_CLARO_URL   -> logo-branca.png enviado à mídia da Full Funnel
  FOTO_MESA_URL    -> foto da mesa (Início, "Quem atende")
  FOTO_PRINCIPAL_URL -> foto da poltrona, fundo marrom (topo do Início)
  FOTO_LIVRO_URL   -> foto com o livro de Direito Civil (topo do Sobre)
  MONOGRAMA_ESCURO_URL -> monograma-preta.png (cabeçalho)
  MONOGRAMA_COBRE_URL  -> monograma-cobre.png (selo decorativo)
"""
import sys, re, html
from pathlib import Path
from urllib.parse import quote

RAIZ = Path(__file__).parent
SRC = RAIZ / "src"

PAGINAS = {
    # arquivo: (slug, item ativo do menu, mensagem do WhatsApp, título SEO)
    "inicio": ("/", "/", "Olá! Vim pelo site, pela página inicial.",
               "Advogada civil em São José (SC) | Jhuliana Domingos"),
    "imoveis-e-aluguel": ("/imobiliario-sao-jose-sc", "/imobiliario-sao-jose-sc",
               "Olá! Vim pelo site, pela página de imóveis.",
               "Advogada imobiliária em São José (SC) | Jhuliana Domingos"),
    "plano-de-saude": ("/plano-de-saude-sao-jose-sc", "/plano-de-saude-sao-jose-sc",
               "Olá! Vim pelo site, pela página de saúde.",
               "Plano de saúde e direito médico | Advogada em São José (SC)"),
    "trabalhista": ("/trabalhista-sao-jose-sc", "/trabalhista-sao-jose-sc",
               "Olá! Vim pelo site, pela página trabalhista.",
               "Advogada trabalhista em São José (SC) | Jhuliana Domingos"),
    "areas-civis": ("/areas-civis", "/areas-civis",
               "Olá! Vim pelo site, pela página de outras áreas.",
               "Seguros, consumidor e contratos em São José (SC)"),
    "sobre": ("/sobre", "/sobre", "Olá! Vim pelo site, pela página Sobre.",
               "Sobre Jhuliana Domingos, advogada em São José (SC)"),
    "contato": ("/contato", "/contato", "Olá! Vim pelo site, pela página de contato.",
               "Contato e agendamento | Advogada em São José (SC)"),
    "politica-de-privacidade": ("/politica-de-privacidade", None,
               "Olá! Vim pelo site e gostaria de agendar uma consulta.",
               "Política de privacidade | Advogada em São José (SC)"),
}

MENU = [
    ("/", "Início"),
    ("/imobiliario-sao-jose-sc", "Imóveis e aluguel"),
    ("/plano-de-saude-sao-jose-sc", "Plano de saúde"),
    ("/trabalhista-sao-jose-sc", "Trabalhista"),
    ("/areas-civis", "Outras áreas civis"),
    ("/sobre", "Sobre"),
    ("/contato", "Contato"),
]

ICONE_WA = ('<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2c-1.5 0-3-.4-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.4.1-.7.3-.2.3-.9.9-.9 2.2s.9 2.5 1 2.7c.1.2 1.8 2.8 4.4 3.9 1.6.7 2.3.8 3.1.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3Z"/></svg>')

BOTAO_TEXTO = "Enviar mensagem pelo WhatsApp"


def link_wa(msg):
    return f"https://wa.me/WHATSAPP_NUMERO?text={quote(msg)}"


def menu_html(ativo):
    itens = []
    for href, nome in MENU:
        cur = ' aria-current="page"' if href == ativo else ""
        itens.append(f'<a href="{href}"{cur}>{nome}</a>')
    return "\n        ".join(itens)


def montar(nome):
    slug, ativo, msg, titulo = PAGINAS[nome]
    wa = link_wa(msg)
    corpo = (SRC / "paginas" / f"{nome}.html").read_text(encoding="utf-8")
    botao = (f'<a class="jd-botao" href="{wa}" target="_blank" rel="noopener">'
             f'{ICONE_WA}{BOTAO_TEXTO}</a>')
    botao_cobre = botao.replace('class="jd-botao"', 'class="jd-botao jd-botao--cobre"')
    trocas = {"{{BOTAO}}": botao, "{{BOTAO_COBRE}}": botao_cobre, "{{WA}}": wa}
    for k, v in trocas.items():
        corpo = corpo.replace(k, v)
    topo = (SRC / "topo.html").read_text(encoding="utf-8")
    topo = topo.replace("{{MENU}}", menu_html(ativo)).replace("{{WA}}", wa).replace("{{ICONE_WA}}", ICONE_WA)
    rodape = (SRC / "rodape.html").read_text(encoding="utf-8")
    rodape = rodape.replace("{{WA}}", wa).replace("{{ICONE_WA}}", ICONE_WA)
    css = (SRC / "base.css").read_text(encoding="utf-8")
    extra = SRC / "paginas" / f"{nome}.css"
    if extra.exists():
        css += "\n" + extra.read_text(encoding="utf-8")
    js = (SRC / "script.js").read_text(encoding="utf-8")
    bloco = (f"<!-- jhulianadomingos.adv.br | página {slug} | título SEO: {titulo} -->\n"
             f"<style>\n{css}</style>\n"
             f'<div class="jd">\n{topo}\n<main>\n{corpo}\n</main>\n{rodape}\n</div>\n'
             f"<script>\n{js}</script>\n")
    if "{{" in bloco:
        sobra = sorted(set(re.findall(r"\{\{[A-Z_]+\}\}", bloco)))
        raise SystemExit(f"{nome}: marcadores sem troca: {sobra}")
    return bloco, titulo


def main():
    saida = RAIZ / "blocos"
    saida.mkdir(exist_ok=True)
    preview = None
    if "--preview" in sys.argv:
        preview = Path(sys.argv[sys.argv.index("--preview") + 1])
        preview.mkdir(parents=True, exist_ok=True)
    feitas = []
    for nome in PAGINAS:
        if not (SRC / "paginas" / f"{nome}.html").exists():
            continue
        bloco, titulo = montar(nome)
        (saida / f"{nome}.html").write_text(bloco, encoding="utf-8")
        feitas.append(nome)
        if preview:
            doc = bloco.replace("LOGO_ESCURO_URL", "img/logo-preta.png") \
                       .replace("LOGO_CLARO_URL", "img/logo-branca.png") \
                       .replace("FOTO_MESA_URL", "img/foto-mesa.webp") \
                       .replace("FOTO_PRINCIPAL_URL", "img/foto-poltrona.jpg") \
                       .replace("FOTO_LIVRO_URL", "img/foto-livro.jpg") \
                       .replace("MONOGRAMA_ESCURO_URL", "img/monograma-preta.png") \
                       .replace("MONOGRAMA_COBRE_URL", "img/monograma-cobre.png")
            # links internos apontam para os arquivos locais
            for f, (slug, *_r) in PAGINAS.items():
                doc = doc.replace(f'href="{slug}"', f'href="{f}.html"')
            doc = ('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">'
                   '<meta name="viewport" content="width=device-width, initial-scale=1">'
                   f'<title>{html.escape(titulo)}</title>'
                   '<style>body{margin:0;background:#F4F3F2}</style></head><body>\n'
                   + doc + "</body></html>\n")
            (preview / f"{nome}.html").write_text(doc, encoding="utf-8")
    print("Páginas montadas:", ", ".join(feitas))


if __name__ == "__main__":
    main()
