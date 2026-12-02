# Site jhulianadomingos.adv.br: como publicar na Full Funnel

Cada página do site é um arquivo em `blocos/`. Cada arquivo é colado inteiro num bloco de código HTML da página correspondente na Full Funnel.

## 1. Criar as páginas na Full Funnel

| Arquivo | Endereço da página | Título SEO |
|---|---|---|
| `blocos/inicio.html` | `/` | Advogada civil em São José (SC) \| Jhuliana Domingos |
| `blocos/imoveis-e-aluguel.html` | `/imobiliario-sao-jose-sc` | Advogada imobiliária em São José (SC) \| Jhuliana Domingos |
| `blocos/plano-de-saude.html` | `/plano-de-saude-sao-jose-sc` | Plano de saúde e direito médico \| Advogada em São José (SC) |
| `blocos/trabalhista.html` | `/trabalhista-sao-jose-sc` | Advogada trabalhista em São José (SC) \| Jhuliana Domingos |
| `blocos/areas-civis.html` | `/areas-civis` | Seguros, consumidor e contratos em São José (SC) |
| `blocos/sobre.html` | `/sobre` | Sobre Jhuliana Domingos, advogada em São José (SC) |
| `blocos/contato.html` | `/contato` | Contato e agendamento \| Advogada em São José (SC) |
| `blocos/politica-de-privacidade.html` | `/politica-de-privacidade` | Política de privacidade \| Advogada em São José (SC) |

As **meta descrições** de cada página estão no topo de cada arquivo em `06-copy/site/`, na linha "Meta descrição". Elas vão nas configurações de SEO da página na Full Funnel.

Se a Full Funnel não aceitar algum desses endereços, use o que ela permitir e me avise: os links internos do site precisam ser ajustados.

## 2. Subir as imagens na biblioteca de mídia

Arquivos em `img/`, mais a foto da mesa (que não fica no repositório):

| Imagem | Marcador no código |
|---|---|
| `img/monograma-preta.png` | `MONOGRAMA_ESCURO_URL` |
| `img/monograma-cobre.png` | `MONOGRAMA_COBRE_URL` |
| `img/logo-branca.png` | `LOGO_CLARO_URL` |
| foto da mesa (a quadrada, blazer vinho) | `FOTO_MESA_URL` |

`img/logo-preta.png` fica de reserva (não é usado no site hoje).

## 3. Trocar os marcadores em cada bloco antes de colar

Use "localizar e substituir" no editor de texto, em cada arquivo:

- `WHATSAPP_NUMERO` → número novo com 55 e DDD, só dígitos (ex.: 5548999999999)
- `MONOGRAMA_ESCURO_URL`, `MONOGRAMA_COBRE_URL`, `LOGO_CLARO_URL`, `FOTO_MESA_URL` → endereços gerados pela Full Funnel
- `DATA_PUBLICACAO` (só na Política de privacidade) → data em que o site for ao ar

Sobrou algum marcador em MAIÚSCULAS com `_` no meio fora de um comentário (`<!-- ... -->`)? Então falta trocar. Os marcadores `FOTO_NOVA_URL` e `FOTO_IMOVEIS_URL` estão só em comentários, para quando chegarem as fotos novas.

## 4. Antes de publicar

- Nada vai ao ar antes da saída da Jhuliana do escritório (janeiro de 2027).
- **Política de privacidade:** a versão pronta diz que o site **não** usa estatística nem cookies de publicidade. Se instalar Google Analytics, pixel ou similar, troque os três trechos marcados "ESTATÍSTICA" (ver `06-copy/site/politica-de-privacidade.md`).
- Abra os links da Defensoria e do TJSC na página de Contato e confira se continuam no ar.
- Teste o botão de WhatsApp em todas as páginas.

## Para quem for alterar o site

O código-fonte fica em `src/` (estilo, cabeçalho, rodapé e o corpo de cada página em `src/paginas/`). Depois de qualquer mudança:

```
python3 build.py
```

Isso remonta os arquivos de `blocos/`. Para gerar uma prévia local com imagens: `python3 build.py --preview <pasta>` e copiar as imagens para `<pasta>/img/`.
