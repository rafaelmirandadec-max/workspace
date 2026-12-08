# Ficha do modelo — carrosséis do Instagram no Canva (Criação em massa)

Versão 1 — 03/12/2026 · Responsável: @content-strategist · Para: Rafael, que monta as artes no Canva (briefing, decisão de 02/12/2026)

**Arquivo de dados:** `posts-lote-1.csv`, nesta pasta. UTF-8 com BOM, vírgula como separador, uma linha por post (P1 a P10), gerado por script a partir do `primeiros-posts.md` versão 2. Se o texto mudar no `primeiros-posts.md`, o CSV precisa ser gerado de novo; não edite os dois à mão.

**Status:** P1 a P10 liberados pelo `revisor` em 03/12/2026, com validação técnica da Jhuliana nos pontos marcados. Nada é publicado antes do Dia D.

---

## 1. Formato e grade

- **Tamanho:** 1080 × 1350 px (retrato 4:5), uma página por lâmina.
- **Margens:** 96 px nas laterais, 120 px no topo, 150 px embaixo (a faixa de baixo é do rodapé). Área útil do texto: 888 px de largura.
- **Por que 96 px nas laterais:** a grade do perfil mostra hoje um recorte mais estreito que o post (3:4), que corta cerca de 34 px de cada lado de uma arte 4:5. Com 96 px, título e rodapé ficam a salvo. PISTA (mudança de grade do Instagram em 2025, conta feita por mim; não conferida em página oficial).
- **Alinhamento:** texto alinhado à esquerda nas lâminas de conteúdo; capa e lâmina final podem ser centralizadas.
- **Rodapé:** linha de base a 1.290 px do topo, centralizado (ver seção 4).

## 2. Fontes e tamanhos

As duas estão no Canva. Os tamanhos são para a arte de 1080 px; no celular, a arte aparece com cerca de um terço do tamanho, por isso nada de texto abaixo de 28 px.

| Onde | Fonte | Peso | Tamanho | Entrelinha |
|---|---|---|---|---|
| Título da capa com até 6 palavras | Cormorant Garamond | 600 | 96 a 110 px | 1,05 |
| Título da capa com 7 palavras ou mais | Montserrat | SemiBold | 60 a 68 px | 1,15 |
| Frase da caixa de busca (capa "busca") | Montserrat | Regular | 36 a 40 px | 1,2 |
| Subtítulo da capa "título" | Montserrat | Regular | 36 a 40 px | 1,3 |
| Texto das lâminas de conteúdo | Montserrat | Regular | 42 a 46 px (mínimo 38) | 1,35 |
| Primeira frase da lâmina, se quiser destacar | Montserrat | SemiBold | igual ao texto | 1,35 |
| Número da lâmina | Montserrat | SemiBold | 28 px | — |
| Rodapé | Montserrat | Medium | 28 px | — |
| "Conteúdo informativo" na lâmina final | Montserrat | Regular | 30 px | — |

Fonte da capa por post: P1, P2, P3 e P7 em Cormorant Garamond (até 6 palavras). P4, P5, P6, P8, P9 e P10 em Montserrat SemiBold (7 palavras ou mais). Regra prática: contou mais de 6 palavras, Montserrat.

## 3. Cores

- **Marrom** #22100E: texto sobre off-white; fundo das capas marrons.
- **Off-white** #F4F3F2: fundo padrão (cerca de 70% das lâminas); texto sobre marrom.
- **Cobre em gradiente** #A45D3B → #E09A66 (ângulo de 100°, igual ao site): **só em detalhes.** Filete, monograma, ícone da lupa, linha fina sobre o número da lâmina.
- **Nunca cobre em texto pequeno.** Contraste medido por mim (fórmula da WCAG, Python): #E09A66 sobre off-white dá 2,1:1, ilegível; #A45D3B sobre off-white dá 4,5:1, no limite; marrom sobre off-white dá 16,5:1. Por isso, número da lâmina, rodapé e "Conteúdo informativo" ficam em marrom (ou off-white no fundo escuro).
- **Fundo marrom:** no máximo 1 em cada 3 posts da grade. No lote 1, só as capas de P2, P5 e P8; as lâminas internas desses posts continuam off-white.

## 4. Identificação obrigatória (CED, art. 44)

- **Texto:** "Jhuliana Domingos · Advogada · OAB/SC 31.877". O mínimo exigido é nome e número de inscrição; "Advogada" segue a linha editorial.
- **Onde:** no rodapé de **todas as páginas, sem exceção** (capa, conteúdo e final), centralizado, linha de base a 1.290 px, Montserrat Medium 28 px, marrom no fundo claro e off-white no fundo escuro.
- **Como:** é texto fixo do modelo. **Não conecte o rodapé a nenhuma coluna do CSV**, para não sumir numa página sem dado.
- **Na capa com foto (P1):** coloque o rodapé sobre uma faixa off-white ou marrom de 110 px de altura na base da foto, para garantir a leitura.
- Na lâmina final, o logo não substitui o rodapé: o logo não traz o número da OAB.

## 5. Logos (arquivos em `projetos/jhuliana-domingos/site/img/`)

- **logo-preta.png** (640 × 302, fundo transparente): monograma, "JHULIANA DOMINGOS" e "ADVOCACIA" em preto. Para a lâmina final em fundo off-white.
- **logo-branca.png** (640 × 302): a mesma versão em branco. Para a lâmina final em fundo marrom.
- **monograma-cobre.png** (600 × 600, gradiente cobre): o "JD" no círculo. Detalhe opcional no canto superior da capa (90 a 120 px) ou centralizado na lâmina final.
- **monograma-preta.png** (256 × 256): versão pequena. Use no máximo a 120 px; acima disso, perde nitidez.

Regras de uso:
- Logo completo **só na lâmina final**, com 360 a 420 px de largura (nunca mais que 640 px, que é o tamanho do arquivo).
- Nas lâminas de conteúdo, nenhum logo: o rodapé basta.
- Não esticar, não recolorir, não aplicar sombra, não colocar o monograma cobre sobre foto.
- Espaço livre em volta do logo de pelo menos a altura do "J" do monograma.
- Estes PNG são cópias leves para o site. Se a arte pedir mais resolução, use os originais do Drive, pasta "JHU ADV > IDENTIDADE VISUAL".
- A linha "COPYWRITER" da marca nunca entra nestas artes.

## 6. Os três modelos de página

### Modelo A — Capa (página 1)

Duas variações. Monte as duas no mesmo arquivo de modelo ou em dois arquivos (ver seção 7, passo 2).

**A1, capa "busca"** (P4, P5, P7, P10)
- Caixa de busca: retângulo de 888 × 112 px, cantos totalmente arredondados, fundo branco (#FFFFFF) com borda de 2 px em marrom a 25% de opacidade, a 380 px do topo. Ícone de lupa genérico em traço, à esquerda, em cobre. Sem logo do Google.
- Dentro da caixa: campo **capa_subtitulo** (a frase exatamente como o público digita, em minúsculas e sem corrigir acento).
- Abaixo da caixa, a 48 px: campo **capa_titulo**.
- Filete cobre de 120 × 3 px abaixo do título.
- Rodapé fixo.

**A2, capa "título"** (P2, P3, P6, P8, P9)
- Campo **capa_titulo** centralizado na vertical, entre 420 e 760 px.
- Filete cobre de 120 × 3 px abaixo do título.
- Campo **capa_subtitulo** abaixo do filete (P2 e P3 têm subtítulo; P6, P8 e P9 não: apague a caixa vazia).
- Monograma cobre opcional no topo, 96 px.
- Rodapé fixo.

**P1, capa com foto:** monte à mão (não entra bem na criação em massa). Foto dela em tela cheia (até a sessão de luz do dia, a foto 1, sem legenda de escritório), título "Advogada civil em São José (SC)" e o subtítulo "Jhuliana Domingos · OAB/SC 31.877" numa faixa off-white na parte de baixo, mais o rodapé. As lâminas 2 a 7 do P1 podem vir do CSV normalmente.

### Modelo B — Conteúdo (páginas 2 a 7)

- Fundo off-white.
- No topo, a 120 px: número da lâmina ("2", "3"…) em Montserrat SemiBold 28 px, marrom, com uma linha cobre de 40 × 3 px logo acima. O número é digitado no modelo, não vem do CSV.
- Caixa de texto de 888 px de largura, a partir de 220 px do topo, conectada a **lamina_2** na página 2, **lamina_3** na página 3, e assim por diante até **lamina_7**.
- Até 40 palavras por lâmina (o CSV já respeita esse teto: a maior tem 40).
- Rodapé fixo.

### Modelo C — Final (página 8)

- Fundo off-white.
- Campo **lamina_final** no terço de cima, alinhado à esquerda ou centralizado.
- Logo preto (ou branco, se o fundo for marrom) centralizado, 360 a 420 px de largura, a cerca de 820 px do topo.
- Rodapé fixo.
- "Conteúdo informativo" já vem dentro do texto da lamina_final, quando o post é jurídico ou de atendimento. Não repita no modelo.

## 7. Passo a passo da Criação em massa

Os nomes de menus do Canva mudam com frequência. O passo a passo abaixo é o fluxo conhecido da ferramenta, PISTA, não conferida na tela nesta data.

1. **Crie o modelo.** Novo design de 1080 × 1350 px com 8 páginas: página 1 capa (Modelo A), páginas 2 a 7 conteúdo (Modelo B), página 8 final (Modelo C). Coloque em cada página caixas de texto com um texto de exemplo.
2. **Separe capa "busca" e capa "título".** O jeito mais simples é duplicar o design: "Modelo busca" (capa A1) e "Modelo título" (capa A2). As páginas 2 a 8 são iguais nos dois.
3. **Abra a Criação em massa.** No menu lateral, "Apps" → procure "Criação em massa" (em inglês, "Bulk create").
4. **Envie os dados.** Escolha "Enviar dados" / "Upload data" e selecione `posts-lote-1.csv`. Confira se os acentos apareceram certos na prévia (o arquivo tem BOM para isso).
5. **Conecte os campos.** Clique com o botão direito em cada caixa de texto → "Conectar dados" → escolha a coluna: capa_titulo, capa_subtitulo, lamina_2 … lamina_7, lamina_final. **Não conecte** post, tema, legenda e texto_alternativo: essas colunas são para você consultar e para a publicação.
6. **Escolha as linhas.** No modelo "busca", gere só P4, P5, P7 e P10. No modelo "título", só P2, P3, P6, P8 e P9. Se o Canva não deixar desmarcar linhas, apague as linhas que não são daquele modelo na tabela de dados do próprio Canva ou numa cópia do CSV (não altere o arquivo original).
7. **Gere os designs.** "Continuar" → "Gerar". O Canva cria um design por linha, com as 8 páginas.
8. **Acabamento, post a post:**
   - **Páginas vazias:** P1, P3 e P6 têm 7 lâminas (apague a página 7, que fica vazia). P9 tem 6 (apague as páginas 6 e 7). Os demais têm 8.
   - **Quebras de linha:** o CSV usa " / " onde o texto tinha quebra de linha. Troque cada " / " por Enter na arte. São de zero a três por lâmina.
   - **Negrito:** o CSV vai sem negrito. Se quiser, aplique SemiBold à primeira frase de cada lâmina, como no `primeiros-posts.md`.
   - **Capas marrons:** em P2, P5 e P8, troque o fundo da capa para #22100E e o texto para #F4F3F2 (a caixa de busca do P5 continua branca).
   - **Fonte do título da capa:** se o modelo usa Cormorant Garamond, troque para Montserrat SemiBold 60 a 68 px em P4, P5, P6, P8, P9 e P10 (seção 2).
   - **Texto que estoura a caixa:** reduza até 38 px, nunca menos. Se ainda não couber, avise o `content-strategist` para cortar o texto, em vez de espremer.
9. **Confira cada design antes de exportar:**
   - rodapé com nome e OAB/SC 31.877 em todas as páginas;
   - nenhuma caixa vazia ou com texto de exemplo;
   - cobre só em detalhe, nunca em texto;
   - última lâmina com "Conteúdo informativo" quando o texto traz (todos, menos P1 e P3);
   - texto igual ao do `primeiros-posts.md` (a criação em massa não muda texto, mas um corte manual pode mudar).
10. **Exporte** em PNG, 1080 × 1350, uma imagem por página, e nomeie a pasta com o número do post (P4, P5…).
11. **Ao publicar:** cole a legenda a partir do `primeiros-posts.md`, que tem as quebras de linha certas (no CSV elas viraram " / "), e preencha o texto alternativo de cada post com a coluna texto_alternativo ("Configurações avançadas" → "Texto alternativo", no Instagram).

## 8. Colunas do CSV

- **post:** P1 a P10.
- **tema:** nome interno do post.
- **capa_titulo:** título da capa.
- **capa_subtitulo:** na capa "busca", a frase da caixa de busca; na capa "título", o subtítulo (vazio em P6, P8 e P9). No P1, o nome e a OAB que vão sobre a foto.
- **lamina_2 a lamina_7:** texto das lâminas internas, uma coluna por lâmina; vazias quando o post tem menos lâminas.
- **lamina_final:** texto da última lâmina de cada post (página 8 do modelo).
- **legenda:** legenda completa, com " / " entre parágrafos. Só para consulta.
- **texto_alternativo:** para o campo de acessibilidade do Instagram.

## Pendências desta ficha

- **Rótulos dos menus do Canva** `[conferir na tela]`: podem estar com outros nomes.
- **Seleção de linhas na criação em massa** `[conferir na tela]`: se não existir, use o caminho alternativo do passo 6.
- **P10** `[aguarda o revisor]`: montar a arte pode, agendar não.
- **Fotos com luz do dia:** até a sessão, a capa do P1 usa a foto 1.
