# Revisão — vídeo de Stories "apresentação" e destaques das lâminas 2 a 6 do P1

08/12/2026 · `revisor` · Nicho regulado (OAB). Este parecer é uma lista de pontos de atenção e não substitui um parecer jurídico. Quem aprova é a Jhuliana.

## Veredito

**Bloqueado**, por dois motivos:

- **B1:** a foto do terno creme, editada com IA, aparece alternada com as fotos reais, e a aprovação da Jhuliana não está registrada.
- **B2:** o vídeo e o P1 anunciam o atendimento por conta própria, então só podem sair no Dia D.

Resolvido o B1, as duas peças ficam **liberadas com avisos, para publicar a partir do Dia D**. Os textos em si estão conformes: repetem frases já liberadas, têm identificação em todas as telas e não trazem promessa, preço nem comparação.

## O que foi lido

- **Peças:**
  - `07-conteudo/artes/gerar_stories.py` (lista `CENAS`, rodapé e cartão final);
  - os 5 quadros do vídeo (f1.5, f5, f8.5, f11.5 e f14.5);
  - o vídeo `stories-apresentacao.mp4`: 1080 × 1920, 15,6 s, sem áudio. Conferi a duração com o ffprobe e ela bate com 5 cenas de 3,6 s menos 4 transições de 0,6 s;
  - `07-conteudo/artes/montar_lote1.py` (bloco `DQ`);
  - `07-conteudo/artes/lote1/P1.json`;
  - as lâminas 1 a 7 do P1 na versão mais recente que encontrei no scratchpad (`lote1-v6/P1`, de 08/12, 12h29).
- **Fontes:**
  - `00-briefing.md`;
  - `05-voz.md` (seções 1, 3, 4 e 5 e a lista de palavras);
  - `07-conteudo/primeiros-posts.md` (P1);
  - `07-conteudo/canva/posts-lote-1.csv` (linha do P1);
  - `07-conteudo/linha-editorial.md` e `calendario.md` (os trechos sobre Stories, fotos e Dia D);
  - a página `/sobre` do site no ar.
- **Normas:**
  - Provimento 205/2021, lido inteiro no site da OAB em 08/12/2026 (oab.org.br/leisnormas/legislacao/provimentos/205-2021).
  - CED, art. 44: **não reli hoje**, porque a página da OAB não devolveu o texto. Vale a conferência do parecer de 02/12/2026 (`revisoes/2026-12-02-05-voz.md`).

---

## Bloqueios

### B1 — Foto do terno creme (editada com IA) alternada com as fotos reais

**Onde:**
- Stories, cena 2 ("Mais de 15 anos de advocacia") e cena 4 ("Você fala direto comigo"), com a foto `nova-6.jpg`;
- P1, lâmina 7 (fechamento).

O briefing registra a mesma foto no fechamento de P2, P4, P6, P8 e P9. Esses posts não estão nesta revisão, mas dependem da mesma decisão.

**O que se vê:**
- Nas cenas 1 e 3 (poltrona, foto real), ela tem cabelo loiro com mechas e blusa de gola alta preta.
- Nas cenas 2 e 4 (terno creme), o cabelo é ruivo acobreado e a pele, mais lisa.
- A aparência muda a cada 3 segundos. No P1, a capa é loira e o fechamento é ruivo.
- Só pela imagem, não dá para afirmar que é a mesma pessoa. Quem assiste vai ter a mesma dúvida.
- Em 07/12, o próprio briefing tinha deixado as fotos editadas de fora por mostrarem "cabelo diferente". Depois, o Rafael autorizou a do terno.
- Não há registro de que a Jhuliana tenha aprovado essa foto, e o briefing diz que quem aprova é ela (Bloco 10).

**Por que bloqueia:**
- **Art. 6º não se aplica a esta foto.** Ele veda informação sobre "dimensões, qualidades ou estrutura física do escritório", promessa de resultado e caso concreto. A foto do terno tem fundo liso, sem escritório. Conferido em 08/12/2026. O art. 6º valia para as editadas de escritório e vista noturna, que seguem fora.
- **Os artigos que pesam são outros:**
  - art. 1º, §1º: as informações "deverão ser objetivas e verdadeiras", e o §2º obriga a comprovar a veracidade quando a OAB pedir;
  - art. 3º, II: veda "informações que possam induzir a erro". Ambos conferidos em 08/12/2026.
- O art. 5º, §2º, permite "fotos dos(as) advogados(as)". O texto pressupõe que a foto mostre a advogada como ela é.
- Esta peça serve para mostrar quem atende. A objeção central do público é confiança (briefing, Bloco 3). Se quem chega à consulta não reconhece a pessoa da foto, o risco é de induzir a erro e de perder a confiança, que é justamente o argumento da peça.
- **Norma específica:** não achei, numa busca, norma da OAB que proíba ou autorize foto editada com IA na publicidade. A Recomendação 01/2024 do Conselho Federal trata de IA na prática jurídica, e eu não a li. Por isso, o risco é **laranja**: depende de a Jhuliana confirmar qual é a aparência atual dela. Vira **vermelho** se a foto não a representa como ela é hoje.

**Correção (escolher uma):**

**Opção A, recomendada:** tirar a foto editada do vídeo e do P1.
- **Stories:** as cenas 2 e 4 viram telas de texto em fundo liso marrom #22100E, com os mesmos textos e o mesmo rodapé. Isso segue a linha editorial, que já prevê "Stories de texto". O gerador precisa de uma opção de fundo liso, porque hoje só o cartão final é liso. Textos das cenas:
  - Cena 2: título "Mais de **15 anos** de advocacia"; linha de apoio "na área cível"; rodapé "Jhuliana Domingos · Advogada · OAB/SC 31.877".
  - Cena 4: título "Você fala **direto** comigo"; linha de apoio "Respondo às mensagens em até 24 horas úteis, de segunda a sexta"; mesmo rodapé.
- **P1, lâmina 7:** trocar a foto pela da poltrona sem nome, como no P3. Em `montar_lote1.py`, a configuração fica:
  `"P1": dict(capa="foto_full", foto=COM_NOME, ilu="pessoa", fim=POLTRONA),`
  A foto se repete entre a capa e o fechamento, mas com recorte diferente. Até a sessão de fotos com luz do dia, é o custo de usar só fotos reais.

**Opção B:** manter a foto, se a Jhuliana aprovar por escrito. Texto para registrar no briefing, Bloco 7:
> "Foto do terno creme (editada com IA a partir de foto dela): aprovada pela Jhuliana em __/__/____, ciente de que o cabelo e a pele foram alterados. Aparência atual dela: ____ (loiro com mechas / ruivo)."

Mesmo com a aprovação, o vídeo **não alterna as duas aparências**: usa só fotos que mostrem a aparência atual. Se a atual for a loira, vale a opção A no vídeo.

### B2 — As peças anunciam o atendimento por conta própria e só podem sair no Dia D

**Onde:**
- **Stories, cenas 1 a 4:** "Advogada civil em São José (SC)", "Online ou presencial… com hora marcada", "Você fala direto comigo" e o prazo de resposta.
- **P1:** as lâminas 3 a 5 e a legenda já liberada ("Hoje atendo por conta própria").

**Por que bloqueia antes do Dia D:**
- **O que o briefing manda:** o Bloco 9 manda não anunciar a atuação autônoma antes da saída, em janeiro de 2027. As cláusulas do contrato com o escritório estão `[A PREENCHER]`, e os clientes do escritório não podem ser abordados.
- **O calendário:** diz "Dezembro prepara, nada é publicado".
- **As frases ainda não são verdade:** hoje, "você fala direto comigo" e "respondo em até 24 horas úteis" não valem para quem escrever, porque o número de WhatsApp ainda não existe. Publicar antes contraria o art. 1º, §1º, do Prov. 205 ("verdadeiras").
- **O próximo passo não funciona:** o cartão final manda ao site, e os botões de WhatsApp do site estão quebrados. Conferi a página `/sobre` em 08/12/2026: são 5 links `wa.me/WHATSAPP_NUMERO`.

**Correção:** texto pronto para o `calendario.md`, Semana 1, Dia D:
> "Vídeo de apresentação (Stories, 15,6 s): publicar no Dia D, depois de abrir o perfil e publicar P1 a P3. Pode ir para o destaque 'Quem sou'. Não publicar antes em nenhum perfil: nem no @acondominialista, nem no perfil pessoal, nem no Status do WhatsApp. Condição: botões de WhatsApp do site funcionando com o número novo."

**Fora do escopo, mas é a mesma restrição:**
- O site está no ar desde 07/12 e a página `/sobre` já diz "Hoje atendo por conta própria". Não achei `meta robots` nem bloqueio no `robots.txt`, que responde vazio. Portanto, o site pode ser indexado. O calendário previa "site fora do índice" em dezembro.
- A decisão é do Rafael: pôr a página em `noindex` ou tirar a frase até o Dia D, conforme o que o contrato dela permitir.

---

## Avisos

**A1 — "ARRASTE →" em cima do texto (P1, lâmina 6).**
- A seta cobre o fim de "as pessoas fazem de verdade." Corrigir antes de publicar.
- Texto pronto, mais curto: "Aqui no perfil, você encontra conteúdo informativo sobre imóveis e aluguel, plano de saúde, trabalho, consumo, contratos e indenizações." A segunda frase sai. Ou mantém as duas e o "Arraste" desce.

**A2 — Acento solto na serifa.**
- Em "Você" (P1, lâmina 4, e Stories, cena 4) e em "Conteúdo" (P1, lâmina 6), o circunflexo e o agudo da Cormorant Garamond 600 ficam altos e afastados da letra.
- Conferi o código: os caracteres são compostos e não há acento combinante. A causa está na renderização da fonte, não no texto.
- No celular, pode parecer erro de digitação. Conferir numa tela pequena. Se incomodar, testar o peso 500, ou montar essas duas lâminas no Canva, que tem a fonte.

**A3 — O "15" do P1 pode ser lido como "I5".**
- Na lâmina 2, os algarismos de estilo antigo da Cormorant deixam o "1" parecido com um "I" maiúsculo.
- Sugestão para o gerador: usar algarismos alinhados no destaque (`font-variant-numeric: lining-nums`).

**A4 — Quebra de linha no meio do prazo.**
- No Stories (cena 4) e no P1 (lâmina 5), a quebra cai entre "24" e "horas úteis".
- Usar espaço não separável: "24&nbsp;horas úteis".

**A5 — "Retorno as mensagens" diverge do site.**
- O P1 e o vídeo dizem "Retorno as mensagens". O site diz "Respondo às mensagens em até 24 horas úteis, de segunda a sexta".
- "Retorno as mensagens" (sem crase, com "retornar" no sentido de responder) é uso comum e foi liberado. Não é erro de crase: com crase, mudaria o sentido para "volto às mensagens".
- Mesmo assim, vale padronizar pelo site. Texto pronto: "Respondo às mensagens em até 24 horas úteis, de segunda a sexta." Isso vale para a cena 4, a lâmina 5 do P1 e a legenda do P1.
- O destaque do P1 ("Resposta em até 24 horas úteis") já está coerente com essa forma.

**A6 — Pouco tempo de leitura nas cenas 3 e 4.**
- O texto termina de aparecer em cerca de 1 s e a cena dura 3,6 s, com 0,6 s de transição. Sobram cerca de 2 a 2,5 s para ler o título e uma linha de apoio de 11 a 12 palavras.
- No celular, quem não pausa perde a linha de apoio. Sugestão: 4,5 s nas cenas 3 e 4. O vídeo passa a ter 17,4 s.

**A7 — OAB duas vezes na cena 1.**
- A linha de apoio "OAB/SC 31.877" repete o rodapé, que já traz "Jhuliana Domingos · Advogada · OAB/SC 31.877".
- O rodapé já atende à identificação. A linha de apoio pode sair, ou virar "Jhuliana Domingos · Advogada civil", e então o rodapé sai dessa cena. Não é problema de conformidade, só de repetição.

**A8 — Origem da foto "poltrona com nome" ambígua no briefing.**
- O pedido diz que a foto é real.
- O briefing (atualização de 07/12, Rafael) diz que ele "reenviou as fotos editadas com IA e escolheu usar duas: a da poltrona com o nome dela dos dois lados (…) e a do terno creme". A frase dá a entender que as duas são editadas com IA.
- Registrar no briefing qual é a origem dessa foto (real com o nome aplicado em design, ou gerada) e quem a fez. Se também for editada com IA, o B1 se aplica a ela.

**A9 — O `05-voz.md` ficou para trás.**
- A seção 1, item 5, diz "as fotos são reais, com luz do dia". As duas fotos em uso têm luz baixa, e uma é editada.
- Atualizar o `05-voz.md` com a decisão que sair do B1, ou manter a regra e trocar as fotos depois da sessão de fotos.

**A10 — "Na área cível" precisa ser comprovável.**
- "Mais de 15 anos de advocacia" está sustentado pela inscrição em agosto de 2011, que dá 15 anos e 4 meses em dezembro (FATO, briefing).
- O recorte "na área cível" vem da resposta dela. Pelo art. 1º, §2º, ela pode ter de comprovar a informação se a OAB pedir. Se ela não tiver como mostrar atuação cível desde 2011, a frase fica só "Mais de 15 anos de advocacia".

---

## Conferido e passou

**Identificação:**
- Cada cena do vídeo tem o rodapé "Jhuliana Domingos · Advogada · OAB/SC 31.877".
- O cartão final traz "Jhuliana Domingos / Advogada civil · OAB/SC 31.877".
- As lâminas 1 a 7 do P1 têm o rodapé, e o fechamento repete nome e OAB.
- Nada obrigatório falta (CED, art. 44: nome e número de inscrição, conferido em 02/12/2026).
- Site e logo no cartão final: permitidos "em caráter informativo" (Prov. 205, art. 4º, §3º, conferido hoje).

**"Mais de 15 anos de advocacia" como destaque:** aceitável.
- É dado objetivo e verificável no CNA, e o site já mostra "desde agosto de 2011".
- Tempo de exercício não é anúncio de especialidade (art. 3º, III) nem comparação.
- O número grande é ênfase tipográfica, não expressão de autoengrandecimento (art. 3º, IV), porque não vem com "o mais", "referência" nem "experiente". Mantém essa condição.
- No P1, o destaque diz só "Mais de 15 anos". O parágrafo de baixo completa com "de advocacia na área cível", e a leitura fecha.

**"Você fala direto comigo" como destaque:** aceitável.
- Descreve quem atende e está na lista de frases liberadas do `05-voz.md`, seção 4 (verde no parecer de 02/12, com condição).
- Não está colado a uma objeção nem a "outros advogados", então não vira comparação implícita (art. 3º, IV).
- **Condições:** vale só enquanto for verdade na operação, sem secretária, robô ou triagem por terceiros, e só a partir do Dia D (B2).

**"Online ou presencial", "Resposta em até 24 horas úteis" e "Conteúdo informativo":**
- Os três são fatos do briefing (Bloco 2) ou descrição do perfil.
- "24 horas úteis" aparece sempre com "úteis" visível, em cobre. Não lê como "atendimento 24 horas", que é vedado pelo `05-voz.md`.

**O que não aparece:** preço, consulta, gratuidade, promessa de resultado, caso concreto, "especialista", escritório anterior, parceiro, família e sucessões. Também não há chamada de contratação: o vídeo termina no site, sem "me chame" nem urgência. Passa no art. 3º, caput e §1º, e no art. 6º.

**Sobriedade:** o vídeo não tem música nem ostentação. A foto da poltrona tem fundo liso e não mostra escritório (art. 6º e parágrafo único).

**Fidelidade aos textos liberados:**
- As linhas de apoio do vídeo e os parágrafos do P1 batem palavra por palavra com `primeiros-posts.md` e com o CSV.
- A exceção é a cena 3, que condensa a lâmina 3 sem mudar o sentido: "Por videochamada ou em Campinas, São José (SC), com hora marcada".
- Os destaques do bloco `DQ` são recortes dessas frases. Nada novo foi inventado.

**Coerência:**
- Um perfil (todos os que chegam pelo Google ou por indicação, estágios 3 a 5), uma etapa (Confia) e um próximo passo (o site).
- O próximo passo só entrega o que promete quando o WhatsApp do site funcionar (B2).

**Português:**
- Acentuação, concordância e pontuação corretas nos textos das duas peças. O ponto da crase está explicado no A5.
- Sem marcas de texto de IA: não há antítese "não é X, é Y", trio de adjetivos nem fecho de efeito.

**Celular:**
- No vídeo, o rodapé fica cerca de 300 px acima da borda de baixo, e o rosto e o nome da foto ficam abaixo da barra de progresso. Ficam livres as áreas que a interface do Instagram cobre.
- O contraste do texto claro sobre o degradê marrom é bom em todas as cenas.
- No P1, o contraste é bom nas lâminas claras e nas escuras.

## O que não consegui conferir

- O texto de hoje do CED, art. 44: a página da OAB não devolveu o texto. Vale a conferência de 02/12.
- A Recomendação 01/2024 da OAB sobre IA. Também não fiz uma busca completa por decisões dos Tribunais de Ética sobre imagens editadas com IA na publicidade.
- Se a Jhuliana viu e aprovou as fotos em uso.
- O vídeo quadro a quadro: vi os 5 quadros do meio das cenas e conferi a duração. As transições, não.
- Se as lâminas do P1 em `lote1-v6` são as que vão ao Canva. Revisei a versão mais recente do scratchpad.

## Quem aprova

A Jhuliana: a foto (B1), a data de publicação (B2) e o recorte "na área cível" (A10). O Rafael decide o site antes do Dia D (B2, fora do escopo).
