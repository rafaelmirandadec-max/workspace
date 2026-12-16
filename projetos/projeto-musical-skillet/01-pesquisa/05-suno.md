# Frente 5 — O Suno como ferramenta (estado em dezembro de 2026)

Coleta: 16/12/2026, entre 19h19 e 19h32 (UTC). Pesquisador: researcher do Arsenal.
Escopo: versão atual do Suno, recursos, metatags, dueto, nomes de artistas, português do Brasil, direitos e passagem do Suno para a banda real. Fecha com 5 prompts de estilo e 1 modelo de letra.

## Conclusão primeiro

1. **O modelo atual é o v6.1** (lançado em 14/12/2026, dois dias antes desta coleta). Ele chega com duas promessas que tocam direto no projeto: pronúncia melhor "em vários idiomas" e obediência maior às instruções entre colchetes, "incluindo duetos melhores". Nenhum teste independente em português ou em dueto foi achado ainda: o modelo é novo demais. **FATO** (blog e central de ajuda do Suno).
2. **Dueto continua sendo pista, não comando.** Etiquetas como [Male Vocal], [Female Vocal] e [Both] orientam, mas não travam quem canta cada verso. Todas as fontes de terceiros concordam nisso. O que funciona melhor: descrever as duas vozes no campo Style com contraste forte de timbre e registro, alternar por seção (não por meia frase) e deixar o canto simultâneo para frases curtas com a mesma letra. Quando uma seção sai errada, conserta-se só ela (Replace Section/edição por texto), sem gerar tudo de novo. **PISTA** (cruzamento de 4 guias de terceiros e um guia brasileiro com teste próprio).
3. **"Skillet" no prompt não passa.** O Suno declara que remove nomes de artistas e redireciona para características musicais; o filtro pode bloquear a geração. O caminho é descrever: rock pesado sinfônico, cordas em staccato, guitarras em afinação baixa, pulsos eletrônicos, voz masculina grave e rasgada, voz feminina limpa em respostas. **FATO** quanto à política; **PISTA** quanto às descrições que funcionam.
4. **Português do Brasil funciona, com dois problemas recorrentes:** sotaque escorregando para Portugal (ou, no outro extremo, um "carioca" que ninguém pediu) e palavras trocadas. As correções relatadas estão na letra (grafia como se canta, palavras substituídas, vogais esticadas) e no Style ("Brazilian Portuguese vocals" no começo). Não há controle de sotaque regional. **PISTA**.
5. **Para lançar, só plano pago, e com download contado.** Desde 03/09/2026, só tem uso comercial a faixa baixada por um canal autorizado num plano pago: Pro dá 20 downloads/mês e Premier, 60. Música feita no grátis é do Suno e só pode ter uso não comercial. **FATO** (termos de uso e central de ajuda).
6. **Para a banda real, o caminho é: stems + tempo + MIDI.** Pro separa até 12 stems; o Premier abre o Suno Studio, que exporta multipista em WAV e gera MIDI a partir de cada stem. O plano do Rafael de regravar com vozes reais é o que mais protege o projeto: a voz e a letra humanas pesam na autoria e nas regras das plataformas. **FATO** (recursos); **SUPOSIÇÃO** (efeito na autoria, ver seção 6).

---

## Fontes

Oficiais do Suno (lidas em 16/12/2026):
- Blog "v6.1 and v6.1-wild: crisper vocals and more control" (14/12/2026): https://suno.com/blog/v6-1-and-v6-1-wild-crisper-vocals-more-control-and-bigger-exploration
- Blog "Introducing v6" (09/09/2026): https://suno.com/blog/introducing-v6
- Blog "An update to our downloads policy and Terms of Service" (10/08/2026): https://suno.com/blog/suno-updates-tos
- Blog "How We're Building the Future of Music Responsibly" (06/08/2026, segundo a Wikipédia): https://suno.com/blog/building-the-future-of-music-responsibly
- Blog "Promoting Human Artistry and a Healthy Music Ecosystem" (07/12/2026): https://suno.com/blog/promoting-human-artistry-and-a-healthy-music-ecosystem
- Blog "Suno Bridge" (13/11/2026): https://suno.com/blog/introducing-bridge
- Blog "Your Voice, Reimagined" (05/06/2026): https://suno.com/blog/6-tips-for-voices
- Termos de uso (revisão de 10/08/2026, vigência a partir de 03/09/2026): https://suno.com/terms
- Página de preços: https://suno.com/pricing
- Central de Segurança: https://suno.com/safety
- Central de ajuda, artigos: modelos disponíveis (13924737), FAQ v6.1 (15140993), FAQ v6 (13924481), duração (13924929), recursos do v6 (15305601), Custom Models (11362497, 14616897), gênero da voz (10153473), Edit Lyrics (15021953), letra própria (2415873), Exclude (3161921), Creative Sliders (6141377), Voices (11362369, 11362433), stems (13925185, 12702337), editor (6141505), exportar do Studio (13925249), MIDI no Create (14594177), Cover (2872257), Add Vocals (6882817), Crop (3166529), downloads (13876865, 13876929), direitos e propriedade (2410177, 2416769, 2425729, 2430081, 2478401, 2478529, 2746945, 2871105, 9601601, 9601665, 9601985, 9602241, 9602305, 9604993). Endereço base: `https://help.suno.com/en/articles/<número>`.

Notícia e referência:
- Wikipédia, "Suno" (editada em 09/12/2026), com cronologia de modelos e processos, apoiada em Music Business Worldwide, Variety, The Verge e 404 Media: https://en.wikipedia.org/wiki/Suno

Terceiros (guias e comunidade):
- Jack Righteous, guia de dueto (revisado em 13/11 e 23/11/2026): https://jackrighteous.com/blogs/guides-using-suno-ai-music-creation/duet-harmony-theme-meta-tags-suno
- Jack Righteous, bloqueio por moderação: https://jackrighteous.com/blogs/guides-using-suno-ai-music-creation/suno-prompt-contained-inappropriate-material
- Undetectr, duetos no v6 (11/09/2026): https://undetectr.com/blog/suno-v6-duet-prompts
- sunoai-music.ai (site de terceiro que revende acesso, não é o Suno), guia de dueto no v6.1 (16/12/2026): https://sunoai-music.ai/blog/suno-v6-1-duet-and-production-cues-guide
- music2prompt, teste do limite do Style (20/11/2026): https://music2prompt.app/blog/suno-v6-character-limits/
- Vocuno, prompts e metatags no v6 (21/09, atualizado em 12/11/2026): https://vocuno.com/blog/suno-ai-prompt
- Roo's Newsletter, gritos e vozes rasgadas (11/12/2026): https://roo.beehiiv.com/p/suno-metal-screams-prompt
- BandPrompts, ficha "Skillet": https://bandprompts.com/band/skillet
- SiliconSense, ficha "Evanescence" (01/09/2026; prompt completo atrás de pagamento): https://siliconsense.club/artist/evanescence
- MixMasterAI, ficha "Linkin Park": https://www.mixmasterai.co/suno-prompts/artist/linkin-park-style
- Guia brasileiro no GitHub (kaiojv2), testes no v6-mini e no v6 com sertanejo em dueto: https://github.com/kaiojv2/suno-guide
- Digital Inova Lab, "Suno AI em português" (14/12/2026): https://digitalinovalab.com/blog/suno-ai-portugues-como-gerar-letra-voz-idioma
- YouTube, Guilherme Cysne, "Erro de Sotaque no Suno?" (cerca de dez/2025), comentários lidos: https://www.youtube.com/watch?v=eSjl7GtGUi4
- YouTube, AI Tune Craft, comparação Suno v6 × Mozart AI (cerca de out/2026), comentários lidos: https://www.youtube.com/watch?v=u7ZFOHF1tt0
- The AI Musicpreneur, regras de 14 plataformas para música com IA (checadas em 10/11/2026): https://www.aimusicpreneur.com/ai-music-industry/ai-music-streaming-rules-2026/
- Resultados de busca (só o trecho exibido) de tópicos do r/SunoAI de 2024, via DuckDuckGo.

### Bloqueios de acesso
- **Reddit:** old.reddit.com exige login e www.reddit.com devolveu "blocked by network security" (16/12/2026). Não li nenhum tópico do r/SunoAI por inteiro. Só vi os trechos que a busca mostra, todos de 2024 (modelos v3 a v3.5), e por isso servem como histórico, não como retrato do v6.
- **Discord do Suno:** exige login, não foi acessado.
- **YouTube:** um vídeo (RecNow Music IA, teste do v6.1 com capítulos "pronúncia em português" e "dueto", publicado em 15/12/2026) caiu em bloqueio 429 do Google. Não sei o resultado dos testes dele. Os outros vídeos abriram só com título, descrição e comentários: não assisti a nenhum vídeo.
- **Limites dos campos Lyrics e Exclude:** o Suno não publica. O número de 5.000 caracteres para a letra aparece só em sites de terceiros que não mostram como mediram.

---

## 1. Versões e planos

**Linha do tempo dos modelos.** v4 (nov/2024) → v4.5 (mai/2025) → v5 e Suno Studio (set/2025) → v4.5-all grátis (out/2025) → v5.5 com Voices, Custom Models e My Taste (26/03/2026) → Studio 2.0 com MIDI, efeitos e automação (13/08/2026) → família v6 (09/09/2026), quando **todos os modelos anteriores foram aposentados** → v6.1 e v6.1-wild (14/12/2026). **FATO** (Wikipédia; blog do Suno).

**Modelos disponíveis hoje** (central de ajuda, artigo editado em 14/12/2026). **FATO**:
- **v6.1**: o mais preciso e o que mais segue o prompt. Segundo o Suno, traz voz e instrumentos mais claros, "pronúncia mais precisa entre idiomas", qualidade estável até o fim de músicas longas, menos vazamento entre stems e mais obediência a prompts detalhados, MIDI e indicações entre [colchetes], "incluindo duetos melhores".
- **v6.1-wild**: tem as mesmas melhorias, mas varia mais entre uma geração e outra. O blog diz que nele "o seu punk vai ter vozes rasgadas" (tradução livre).
- **v6 / v6-wild**: continuam no seletor.
- **v6-mini**: o único modelo do plano grátis.

**Problema conhecido do v6 que o v6.1 diz corrigir:** áudio abafado e perda de qualidade no fim de músicas longas. O próprio Suno reconhece isso no blog do v6.1. Na comunidade, um comentário em vídeo de out/2026 descreve: "the sound quality degrades gradually as the song progresses [...] the vocal timbre itself may shift so much that it no longer resembles the voice from the opening, almost as if two different people were singing the same song" (@trungnghiaAImusic, YouTube, cerca de out/2026). Para um dueto isso é grave, porque a voz feminina pode "virar outra pessoa" no fim da música. **FATO** (o Suno admite) + **PISTA** (relato).

**Planos** (página de preços em 16/12/2026; valores em dólar, anual entre parênteses). **FATO**:

| Plano | Preço/mês | Modelos | Downloads/mês | Uso comercial | Stems | Studio |
|---|---|---|---|---|---|---|
| Free | US$ 0 | v6-mini | nenhum mensal | não | não | não |
| Pro | US$ 10 (8) | v6, v6.1 e wild | 20 | sim | Auto e Split from Mix | não |
| Premier | US$ 30 (24) | todos | 60 (Studio sem limite) | sim | os 3 tipos | sim, mais Bridge |
| Platinum | US$ 120 (100) | todos | 120 | sim | os 3 tipos | sim, mais Visuals |

O Pro e os planos acima incluem Voices (a própria voz), Custom Models, Add Vocals/Add Instrumental, edição avançada (substituir ou acrescentar seção) e upload de até 30 minutos de áudio. No grátis o upload vai até 8 minutos. Cada geração produz duas músicas e custa 10 créditos. O Max Mode custa mais. **FATO**.

**Decisão prática:** o projeto precisa no mínimo do **Pro**, por causa do v6.1, dos stems, dos downloads e do uso comercial. O **Premier** só se justifica se o Rafael quiser MIDI pelo Studio, exportação multipista sem limite de download ou o Bridge (só Ableton Live 12 no Mac). **SUPOSIÇÃO** apoiada na tabela acima.

---

## 2. Recursos, campo a campo

Cada cartão traz o que é, o status e o que muda para o projeto.

**Simple × Advanced (antigo Custom Mode)**
- O que é: no Simple, você escreve uma descrição só e o Suno decide o resto. No v6 ele aceita misturar texto, áudio, imagem, vídeo, músicas e playlists num pedido só. No Advanced (a central de ajuda ainda o chama de "Custom" em artigos antigos), Lyrics e Styles ficam em campos separados.
- Status: **FATO** (FAQ v6; artigo de recursos do v6).
- Para o projeto: use o Advanced, porque a letra é própria e a divisão de vozes precisa estar escrita.

**Campo Styles**
- O que é: gênero, clima, instrumentos, voz, produção e andamento.
- Limite: **1.000 caracteres**. O texto que passa disso é cortado sem aviso. Foi medido por terceiro no v6-mini em 20/11/2026. O Suno não publica o número.
- Status: **PISTA** (um teste documentado, confirmado por vários guias).
- Para o projeto: o que importa vai no começo (idioma, gênero, vozes). Os 5 prompts da seção 9 ficam entre 470 e 510 caracteres.

**Campo Lyrics**
- O que é: a letra mais as metatags entre colchetes.
- Limite: não publicado. Terceiros falam em 5.000 caracteres.
- Status: **PISTA**.
- Para o projeto: uma letra de 3 a 4 minutos com tags fica bem abaixo disso.

**Exclude Styles**
- O que é: lista do que não deve entrar. Fica nas opções avançadas.
- Status: **FATO** quanto à existência. **PISTA**: um teste de terceiro não achou o campo no plano grátis com o v6-mini.
- Para o projeto: use para "English vocals", "autotune" e "rap". Instrução negativa ("no...") escrita no Styles pode ser lida como pedido de adicionar a coisa.

**Vocal Gender**
- O que é: escolhe masculino ou feminino nas opções avançadas.
- Status: **FATO**.
- Para o projeto: deixe **sem escolher** no dueto, senão a geração puxa tudo para uma voz só. O guia brasileiro do GitHub fez assim: "Vocal Gender sem escolher (as vozes vêm das tags)".

**Weirdness e Style Influence**
- O que é: Weirdness vai de seguro a caótico (50% é o normal). Style Influence vai de solto a forte.
- Status: **FATO** quanto à existência (artigo do Suno de cerca de 2 anos). **PISTA** de que continuam no v6: guias de nov/2026 os listam.
- Para o projeto: comece com os padrões. Suba o Style Influence (65 a 70%) se o Suno ignorar o estilo, como fez o guia brasileiro.

**Variety (novo no v6)**
- O que é: o Suno reescreve parte das suas tags de estilo para dar variedade. **Em 0, o estilo fica exatamente como você escreveu.**
- Status: **FATO** (FAQ v6). Terceiros descrevem escalas diferentes (0 a 4; "Normal"), então confira no app.
- Para o projeto: deixe em 0 quando quiser testar um prompt com controle.

**Max Mode (novo no v6)**
- O que é: gasta mais créditos para "acertar". O Suno indica o recurso para músicas com mais de 2 minutos, covers fiéis e para **manter voz e estilo consistentes do começo ao fim**.
- Status: **FATO** (FAQ v6).
- Para o projeto: use só na versão final, que é onde a voz feminina não pode "virar outra".

**Personas → Voices**
- O que é: o botão Voices substituiu o Personas. As "Style Personas" continuam dentro do menu Voices e guardam a identidade vocal e de estilo de uma música. Voices é a **sua própria voz**: grava-se ou sobe-se de 15 s a 4 min de canto (escolhendo os melhores 2 min), depois se lê em voz alta uma frase de verificação para provar que a voz é de quem está enviando. Só para maiores de 18 anos, com restrição por região.
- Status: **FATO** (artigos 11362369 e 11362433). O FAQ (de 9 meses atrás) ainda manda usar o "v5.5", que foi aposentado, então está desatualizado.
- Para o projeto: (a) o Rafael pode criar a Voice dele e gerar guias já com o timbre dele. (b) **A cantora não pode entrar pela conta do Rafael**: a verificação existe justamente para impedir o uso da voz de "colaboradores, parceiros criativos e figuras públicas". Ela teria de criar a voz na conta dela. (c) **Não existe forma legítima de usar a voz da Sandy**: o timbre tem de ser descrito em palavras. (d) Terceiros relatam que **duas vozes salvas na mesma geração não é um recurso documentado**. O que funciona é uma voz salva fazendo o principal e a segunda voz descrita no Style (PISTA). (e) Disponibilidade no Brasil: `[verificar no app]`.

**Custom Models**
- O que é: treina uma versão do modelo com pelo menos 6 músicas suas, até 3 modelos por conta. No Premier dá para compartilhar com até 10 pessoas. Exige ter os direitos de tudo o que for enviado.
- Status: **FATO**.
- Para o projeto: serve mais adiante, quando houver 6 faixas próprias gravadas pela dupla, para "fixar" o som do projeto. Não serve para treinar em gravações do Skillet: os termos proíbem.

**Cover**
- O que é: muda o estilo mantendo a melodia. **Só funciona em músicas suas.**
- Status: **FATO**.
- Para o projeto: dá para gerar uma versão solo boa e depois fazer um Cover com o estilo de dueto. Terceiros relatam que o Cover no v6 segura bem a melodia (PISTA). Também dá para subir uma demo gravada pelo Rafael (voz e violão) e fazer o Cover no estilo da banda.

**Extend**
- O que é: continua uma música a partir de um ponto. O v6 gera até 8 minutos de uma vez.
- Status: **FATO**.
- Para o projeto: use para refazer só o final, se a qualidade cair.

**Replace Section, Edit Lyrics e edição por texto**
- O que é: troca um trecho ou uma palavra. No v6 isso também se faz em linguagem natural ("mude o refrão para..."; "troque a palavra X por Y"). O Edit Lyrics gera duas versões novas e pode alterar um pouco o resto da música.
- Status: **FATO** (as edições avançadas exigem Pro ou acima).
- Para o projeto: é a principal ferramenta para corrigir a voz errada num verso e uma pronúncia errada.

**Stems**
- O que é: Auto Split (até 12 stems, 50 créditos). Split from Mix (um instrumento ou a voz mais o resto, 10 créditos por stem). Advanced Split (escolha entre cerca de 100 instrumentos, só no Premier).
- Status: **FATO**.
- Para o projeto: o Split from Mix da voz gera o playback para ensaiar e tocar ao vivo, uso que o próprio Suno cita.

**Suno Studio e Studio 2.0**
- O que é: estação de trabalho no navegador. Exporta a música inteira, um trecho ou multipista em WAV. Faz "Get MIDI" de cada stem (10 créditos). Tem efeitos, automação e editor de MIDI. Só Premier e Platinum.
- Status: **FATO**.
- Para o projeto: é a ponte para a banda real (seção 7).

**Upload de áudio e de MIDI**
- O que é: sobe um áudio (até 8 min no grátis, 30 min no pago) ou um arquivo MIDI (só no Simple, no navegador do computador, Pro e Premier). O áudio enviado passa pela checagem da Audible Magic contra uso não autorizado.
- Status: **FATO**.
- Para o projeto: o Rafael pode compor a melodia no violão ou no teclado e mandar como MIDI ou demo. O Suno faz o arranjo em volta.

**Bridge (beta)**
- O que é: o Suno dentro do Ableton Live 12 no Mac. Gera partes que seguem o tom e o andamento da sessão.
- Status: **FATO**.
- Para o projeto: só interessa se a produção for em Ableton no Mac.

---

## 3. Metatags e dueto

### O que o Suno diz oficialmente
- O Suno **não publica uma lista oficial de metatags**. Dois guias de terceiros afirmam isso (Vocuno; music2prompt) e eu não achei lista na central de ajuda. **PISTA forte**.
- O blog do v6.1 diz que o modelo "responde melhor a instruções entre colchetes, que chamamos de *production cues*", e que isso "ajuda duetos melhores, e as duas vozes entram onde devem". **FATO** (é a promessa do fabricante, ainda sem teste independente).

### O que a comunidade relata que funciona (v6 e v6.1)

**Etiquetas de estrutura, as mais confiáveis.** [Intro], [Verse 1], [Pre-Chorus], [Chorus], [Post-Chorus], [Bridge], [Break], [Breakdown], [Interlude], [Instrumental], [Guitar Solo], [Outro] e [End], que manda a música parar e vai depois do [Outro]. Fonte: Vocuno, nov/2026, que avisa: "They are strong hints, not commands". **PISTA**.

**Etiquetas de voz.** [Male Vocal], [Female Vocal], [Duet], [Both], [Harmony], [Harsh Vocals], [Clean Vocals], [Growl], [Spoken Word] e [Whispered]. Elas também podem ir combinadas com a seção: `[Verse 1 - Male Vocal]`, `[Chorus - Duet, Layered Harmonies]`. A recomendação é usar de 2 a 5 palavras dentro do colchete e **uma mudança por colchete**. Fontes: sunoai-music.ai, 16/12/2026; Roo's Newsletter, 11/12/2026. **PISTA**.

**Parênteses = vozes de apoio.** O que vai entre (parênteses) costuma ser cantado como eco, backing vocal ou ad-lib: "Hold the lantern steady (hold it steady)". Por isso **instrução nunca vai entre parênteses**, ou ela é cantada. Fontes: Vocuno; sunoai-music.ai. **PISTA** (as duas fontes concordam).

**Cada tag na sua linha**, com uma linha em branco entre seções. Uma tag no meio do verso pode ser cantada (Vocuno). **PISTA**.

**Como forçar a troca de voz** (cruzamento de Jack Righteous, Undetectr, sunoai-music.ai e do guia brasileiro):
1. **Declare as duas vozes no Styles com contraste de registro e timbre.** "Nunca escreva só 'duet'". Escreva algo como "clear bright female soprano and low warm male baritone" (sunoai-music.ai).
2. **Dê a cada voz uma seção inteira antes de alternar por linha.** A estrofe 1 é de um, a estrofe 2 é do outro, e só depois vêm a pergunta e resposta.
3. **Repita a regra no Styles e na tag.** O Undetectr sugere apelidar as vozes ("Singer A: male, low baritone..." / "Singer B: female...") e usar o apelido em toda tag. Segundo eles, "redundancy helps here".
4. **Nas trocas por linha, use linhas curtas** (6 sílabas ou menos, segundo o Undetectr; de 7 a 9 sílabas com a mesma contagem dos dois lados, segundo o sunoai-music.ai). Linha longa deixa espaço para trocar de cantor no meio da frase.
5. **Canto simultâneo só com a mesma letra.** Duas letras diferentes ao mesmo tempo (contracanto com outra letra) "is beyond what anyone reported working" (Undetectr). Escreva o contracanto como pergunta e resposta ou como eco entre parênteses.
6. **Etiquete também o intro e o outro.** "An untagged outro is where the wrong singer appears" (Undetectr).
7. **Conserte só o pedaço que errou** com Replace Section ou edição por texto.

**O que não funciona ou é instável:**
- "Labels like [Female], [Male] and [Both] are creative cues, not guaranteed singer-track assignments" (Jack Righteous, revisado em 13/11/2026). **PISTA**.
- O relato de um leitor do Jack Righteous, Barry Faber, de nov/2026, é o caso clássico: definiu verso masculino, verso feminino e refrão juntos e ouviu as vozes trocadas.
- No r/SunoAI, segundo o Undetectr, os relatos se dividem: um usuário diz que o v6 "seems to listen better to the instructions" e logo depois que "once again a new model failed the duet test"; outro diz que as vozes "finally harmonized without swapping mid-sentence". Essas citações são de segunda mão: o Reddit estava bloqueado e não pude conferir.
- Em 2024 (v3/v3.5), o problema era bem pior. Trechos de busca do r/SunoAI: "No matter what directions I put in lyrics or style I cannot get a male and female voice on the same song"; "It's possible but very hard. [...] suno just kinda does what I feels like most of the time"; "I got a perfect country male/female duet completely by accident". Esses trechos mostram de onde a ferramenta partiu, não o estado atual.
- Separar stems **não separa a cantora do cantor** quando as vozes saem misturadas (Jack Righteous). O vídeo "Finalmente! Como fazer duetos REAIS no Suno AI" (AI With TechZnap, cerca de jul/2026, só os capítulos lidos) mostra o contorno: separar os stems no Studio, gerar a segunda voz num Cover, separar de novo e alinhar as duas vozes à mão. É trabalhoso, mas é o único jeito de ter voz masculina e feminina em faixas separadas.
- Do guia brasileiro (sertanejo em dueto, v6): "O dueto simultâneo pedido no Styles (male and female duet, harmonized) não separou bem as duas vozes. O que funcionou melhor: cada linha com a sua tag ([Male], [Female]) [...] e [Both] só numa frase do final."

### Vozes rasgadas e gritos (o "drive" do Rafael)
- O Suno tende a **amaciar vozes extremas**: o grito vira um "raspy shout". A trilha mais confiável para grito é o metalcore. Fontes: Roo's Newsletter, 11/12/2026, apoiada em Undetectr e MusicSeed. **PISTA**.
- Para o som do Skillet isso é **vantagem**: o John Cooper usa mais a voz rasgada e cantada do que o gutural. "Gritty", "raspy", "distorted belts" e "powerful baritone" ficam na zona em que o Suno acerta. Peça [Harsh Vocals] ou [Screamed] só em frases curtas da ponte ou do breakdown. **SUPOSIÇÃO** apoiada no relato acima e no briefing.
- Linhas gritadas funcionam melhor curtas (4 a 8 sílabas) e com consoantes fortes. Refrões limpos funcionam melhor com vogais abertas que dá para sustentar (Roo). **PISTA**.
- Palavras "gentle", "smooth" e "bright" no Style puxam a faixa inteira para o lado suave (Roo). No dueto, isso pede cuidado: descreva a doçura **na voz feminina**, não no arranjo. **PISTA** + **SUPOSIÇÃO**.

---

## 4. Nomes de artistas

- **Política oficial:** "Unlike many AI music platforms, we've never allowed prompts for specific artists or copyrighted songs. Instead, when a prompt references a specific artist, we remove the artist's name and redirect the request toward descriptive musical characteristics." Os nomes de artistas também foram tirados dos metadados de treino. **FATO** (blog do Suno, ago/2026).
- **Bloqueio na prática:** a moderação pode impedir a geração quando o pedido tem "names of well-known artists or people", termos registrados ou ofensivos. O Suno não diz qual palavra causou o bloqueio. O conserto sugerido é testar um Style neutro com a mesma letra para descobrir se o problema está no estilo, no título ou na letra. Fonte: Jack Righteous, citando a orientação de moderação do Suno. **PISTA**.
- **Contexto que endurece a regra:** em 01/09/2026, Jason Isbell e mais três artistas abriram uma ação coletiva por uso comercial de nome e imagem sem consentimento. Em nov/2026, o Suno diz ter adicionado salvaguardas contra o uso não autorizado de nomes e imagem de artistas. **FATO** (Wikipédia; blog do Suno de 07/12/2026). O texto dessas salvaguardas de novembro não foi achado.
- **Também vale para o título e a letra.** Não escreva "Skillet", "John Cooper", "Jen Ledger", "Sandy" nem títulos de músicas deles em campo nenhum. **SUPOSIÇÃO** prudente, apoiada no guia de moderação.
- **A pesquisa acadêmica vai contra a ideia de que tirar o nome impede a imitação:** um preprint (arXiv 2509.00654, 2025) conclui que descrições recuperam boa parte do efeito do nome. Para o projeto isso é bom (dá para chegar perto do som), mas é também o motivo de o Rafael escrever letra e melodia próprias e não pedir "a música X do Skillet em português". **PISTA** (só o resumo da busca, o artigo não foi lido).

**Como a comunidade descreve bandas vizinhas sem citar o nome** (todas **PISTA**, sites de terceiros, nenhuma testada por mim):
- *Ficha "Skillet" (BandPrompts):* "2000s symphonic hard rock, staccato strings, chugging drop-tuned guitars, electronic beats, gritty intense male vocals, melodic female responses, inner-battle lyrics, explosive gym-ready chorus". É o ponto de partida mais próximo do projeto. "Inner-battle lyrics" é tema, não som, e o melhor lugar para isso é a letra.
- *Ficha "Evanescence" (SiliconSense):* o prompt completo é pago. O trecho aberto diz: "Cinematic American gothic nu-metal built on contrast: a classically trained female mezzo-soprano moving from hushed, piano-lit verses into..." e as tags são "#nu-metal #gothic metal #symphonic #female vocals".
- *Ficha "Linkin Park" (MixMasterAI):* "nu-metal and rap-rock fusion, dual male vocals (one rapped one clean melodic), distorted electric guitars, electronic and turntable textures, hard-hitting live drums, alternating screamed and sung deliveries, 100 to 125 BPM, F# minor".
- *Ficha "metal sinfônico com growls" (Roo):* "Symphonic metal, 130 BPM, orchestra and choir, heavy riffs, double-kick drums, female operatic vocals with male harsh growls, dramatic". O papel das vozes é o inverso do Skillet: no Skillet, a voz pesada é a masculina e a limpa é a feminina, mas sem ópera.
- *Breaking Benjamin:* não achei ficha aberta. As descrições usuais da banda ("post-grunge, melodic hard rock, dark") não foram verificadas como prompt.

---

## 5. Português do Brasil no Suno

**O que se sabe:**
- O v6.1 promete "words across languages are pronounced more accurately and clearly". **FATO** (promessa). Nenhum teste independente em português foi achado. O teste do RecNow Music IA de 15/12/2026 existe, mas não abriu (bloqueio 429).
- O Suno não tem configuração de sotaque. "Não há uma configuração de sotaque. O que mais influencia é o gênero musical descrito no estilo" (Digital Inova Lab, 14/12/2026). **PISTA**.
- O sotaque estrangeiro aparece mais "em estilos que a IA associa ao inglês, como certos tipos de rock e pop" (Digital Inova Lab). **Esse é exatamente o caso do projeto**: rock pesado em português é o cenário de maior risco de sotaque. **PISTA** + **SUPOSIÇÃO**.

**Relatos literais de usuários brasileiros** (comentários no vídeo de Guilherme Cysne sobre sotaque de Portugal, postados de cerca de dez/2025 a ago/2026, quando o Suno ainda rodava v4.5 e v5. Não sabemos se continuam valendo no v6.1):
- "o Suno viciou e agora por mais q eu coloque todos os detalhes de voz ele só faz o português de angola ou portugual sei lá" (@sobestage)
- "E quando ele canta em português do Brasil, mas ele altera algumas palavras por conta própria, do nada. Exemplo: a palavra girando, está sendo pronunciada pelo Suno: Dirando. [...] A palavra: Riscos, ele cantou 'viscos'" (@barbaragomes1402)
- "o meu fica com sotaque de carioca, onde o S vira X kkk tem como mudar isso?" (@Viniciuss182)
- "queria deixar minha música com meu sotaque paulista do interior ao inves de carioca [...] já tentei colocar no prompt mas não foi, sempre fica com sotaque carioca" (@RimaClandestina)
- "Sou do sul de Minas e falo poRta, mas o suno só canta porrta." (@airtoncunha8973)
- O caminho contrário também acontece, e lusitanos reclamam do sotaque brasileiro: "Eu tou com o problema contrario, digo que quero o sotaque de portugues europeu e ele so me da versoes em PT brasileiro ou angolano." (@zebetomusic)
- Truque citado: "Era só fazer o cover da versão que vc enviou antes. Ai no cover fazer o novo prompt, e dizer que é voz masculina com sotaque português brasileiro atual ou moderno." (@SinapsesMusicais)
- O vídeo ensina a mudar o hash (MD5) de um arquivo de áudio enviado para o Suno tratá-lo como novo. Houve quem dissesse que funcionou ("mudei o hash do arquivo como você instruiu e deu certo?", @claytonshoficial) e quem dissesse que não ("mudei o arquivo no md5 , coloquei no prompt para ser cantor brasileiro, nada", @eliasdasilva7784). **Não recomendo**: só faz sentido quando se trabalha a partir de upload, não há evidência sólida e pode ser lido como contornar os sistemas do Suno. **SUPOSIÇÃO**.

**Truques com mais de uma fonte (PISTA):**
1. **Idioma no começo do Styles:** "Brazilian Portuguese vocals" como primeira tag (guia do GitHub; Vocuno: "say it in the Styles field too"; Digital Inova Lab: "cantado em português do Brasil").
2. **"English vocals" no Exclude** (guia do GitHub, Template C).
3. **Escreva como se canta e com grafia sempre igual:** "pra, cê, tá, pro"; "Sempre pra, nunca para num lugar e pra no outro" (guia do GitHub). Um alerta da mesma fonte: "não tire o R do final dos verbos (cantar, voltar) se não for esse o sotaque que você quer".
4. **Troque a palavra que sai errada** em vez de insistir: "peito → coração" (GitHub); "Trocar por equivalente em português, quando possível" (Digital Inova Lab).
5. **Grafia fonética só na letra que vai para o Suno.** Guarde a letra "limpa" separada (Digital Inova Lab). O mesmo truque aparece em inglês, num tópico do r/SunoAI de 2024 (só o trecho da busca): "change the spelling of the word to something which apparently reads better from the AI's perspective".
6. **Siglas e números por extenso:** "erre agá" em vez de "RH" (Digital Inova Lab).
7. **Vogais esticadas e maiúsculas nos pontos de força:** "chamaaaa", "NÃOOO DEIXAAAAAA". Pontos ("........") seguram a pausa (guia do GitHub, sertanejo). No rock, use isso com moderação, nas palavras longas do refrão. **SUPOSIÇÃO** para o gênero.
8. **Linhas de tamanho parecido** (10 a 12 sílabas no guia do GitHub). Nas trocas de voz, linhas mais curtas (seção 3).
9. **Palavras em inglês no meio da letra:** evite. Se for inevitável, escreva como se pronuncia. **SUPOSIÇÃO** apoiada nos itens 4 e 5. Metatags ficam em inglês, porque não são cantadas (Vocuno).
10. **Hífen para separar sílabas:** **não achado** em nenhuma fonte desta coleta como truque para o português. Fica como hipótese a testar.

**Tutoriais brasileiros localizados** (títulos e descrições, sem assistir):
- Guilherme Cysne, "O jeito certo de usar o Suno V6" (cerca de set/2026, 9,2 mil visualizações).
- Musica no Digital | Diego Rafael, "CORRIJA DE UMA VEZ POR TODAS PROBLEMAS NA LETRAS DAS MUSICAS NO SUNO!".
- Invasão Tech IA, "Como Corrigir a Letra no Suno Sem Refazer a Música".
- RecNow Music IA, "Atualização Suno v6.1: o que mudou (eu testei na prática)" (15/12/2026), com capítulos sobre pronúncia em português e dueto. **É o primeiro a assistir.**
- IA Para TODOS, "Como Fazer Dueto no Suno AI: Homem e Mulher Cantando" (cerca de mai/2026).
- TE News, "MESMA VOZ em todas as músicas no Suno (funciona no GRÁTIS)" (cerca de out/2026).
- YECKXO, "Novos termos do Suno: talvez você não tenha permissão para lançar sua própria música" (cerca de nov/2026, 161 mil visualizações).

---

## 6. Direitos, uso comercial e processos

**Quem é dono do quê** (central de ajuda e termos, vigentes desde 03/09/2026). **FATO**:
- **Plano grátis:** a música pertence ao Suno. O usuário só pode usá-la para fins pessoais e não comerciais. Assinar depois **não dá direito retroativo** ("may offer retroactive rights in certain cases, but this is not guaranteed").
- **Pro ou Premier:** o Suno cede ao usuário "all of its right, title and interest" sobre a saída, mas "makes no representation or warranty to you that any copyright will vest in any Output". Ou seja: você é dono do que o Suno tiver, e o Suno não garante que exista direito autoral sobre isso.
- **Regra nova do download:** "You may commercially exploit Output [...] provided you have obtained a permitted download". Música não baixada pelos canais oficiais não pode ser explorada comercialmente. Gravar a tela ou o som, ou fazer stream ripping, é proibido.
- **Download trial do grátis** (até 7 para quem entrou antes de 03/09/2026) **não dá uso comercial**.
- **A letra escrita por você é sua em qualquer plano.**
- **Remix de música de outra pessoa nunca dá uso comercial.** Remix de música própria, no plano pago, pode dar.
- **Não remova nem altere marca d'água, impressão digital ou metadados do Suno** para esconder a origem. Isso está nos termos. **Alerta:** o site Undetectr, citado aqui como fonte sobre dueto, vende exatamente esse serviço para "passar" na triagem das distribuidoras. Usá-lo fere os termos do Suno.
- **Licença que você dá ao Suno:** tudo o que for enviado (letra, áudio, voz) entra numa licença mundial, perpétua e irrevogável para o Suno usar, inclusive para treinar modelos, com "license to your likeness, voice rights". Os direitos morais são renunciados. **Isso importa se a cantora for gravar a voz dela no Suno.** Ela precisa saber disso antes. `[A PREENCHER]` (decisão dela e do Rafael).
- **Registro de autoria:** nos EUA, o que é 100% IA não tem proteção. A letra própria pode ser registrada, e a obra inteira depende de "significant human contribution" (artigos 2430081 e 2746945). Fora dos EUA, procure um advogado.

**Distribuição (Spotify etc.):**
- O Suno diz que, com plano pago, dá para distribuir "using the distributor of your choice", sem atribuir a música ao Suno. **FATO**.
- Segundo levantamento de terceiro (checado em 10/11/2026): Spotify, Apple Music, YouTube Music, SoundCloud, DistroKid e RouteNote aceitam música com IA nas regras normais (sem se passar por outra pessoa, sem spam, com direitos próprios). TuneCore, LANDR, Deezer, TIDAL e Qobuz aceitam com limites (por exemplo, TuneCore só de modelos licenciados, TIDAL sem royalties para o que é 100% IA). Bandcamp, Beatport e CD Baby recusam o que é total ou majoritariamente IA. **PISTA** (fonte única de terceiro, não conferi as páginas das plataformas).
- A Believe (dona da TuneCore) bloqueava desde abr/2026 faixas de plataformas de IA sem licença. Com o acordo de 08/09/2026, as faixas dos modelos novos do Suno passaram a poder ser distribuídas pela Believe e pela TuneCore. **FATO** (Wikipédia, citando a MBW).
- O YouTube e outras plataformas anunciaram que vão excluir da monetização faixas "totalmente geradas por IA". O Suno lançou em dez/2026 as "Liner Notes", que mostram o esforço humano numa música, e um selo de "autoria humana". **FATO** quanto ao anúncio do Suno. A regra do YouTube não foi lida na fonte.
- **Para o projeto:** como o Rafael e a cantora vão **regravar as vozes** e a letra é deles, o lançamento final tende a sair da categoria "totalmente IA". O instrumental gerado continua sendo saída do Suno (do Rafael, se o plano for pago e o arquivo baixado, mas sem garantia de direito autoral). **SUPOSIÇÃO**. Confirme com a distribuidora escolhida e, se houver dinheiro envolvido, com um advogado. `[A PREENCHER]`

**Processos e acordos (estado em dez/2026).** **FATO** (Wikipédia, com fontes da MBW, Variety, The Verge e 404 Media):
- **Warner (WMG):** acordo e licença em nov/2025. O Suno comprou o Songkick. Artistas da Warner podem optar por liberar nome, voz e composições.
- **BMG:** licença global em ago/2026, que também encerra o uso passado.
- **Believe/TuneCore:** parceria em 08/09/2026.
- **O v6 foi treinado do zero** com dados licenciados dos parceiros e dados de usuários. Em 22/09/2026, o Suno admitiu que isso inclui "creations" de usuários, não só preferências. **Ou seja, as músicas que o Rafael gerar podem entrar no treino.**
- **Universal (UMG) e Sony:** continuam processando. Em ago/2026, acrescentaram a acusação de ripping do YouTube (o Suno admitiu ter usado o yt-dlp e alega uso justo). Em 18/09/2026, abriram um **segundo processo** dizendo que o v6 é "the fruit of the same poisoned tree", com 60.202 gravações listadas.
- **Outros:** GEMA ganhou contra o Suno em Munique (31/07/2026). Koda (Dinamarca, nov/2025), SOCAN (Canadá, set/2026), Round Hill (ago/2026) e uma ação coletiva de artistas (set/2026) estão em andamento.
- Um vazamento de 2026 mostrou treino com áudio raspado do YouTube Music, da Deezer, do Genius e de outros (404 Media).
- **Risco para o usuário:** não achei relato de usuário final processado por usar o Suno. O risco jurídico está na empresa e na política das plataformas, que muda rápido. **SUPOSIÇÃO**.

Sobre o Skillet: a frente 01 registra discos do Skillet pela Lava/Atlantic, gravadora do grupo Warner, ao menos até 2016. A gravadora atual não foi checada aqui `[confirmar na frente 01]`. Se continuar na Atlantic, a Warner tem acordo com o Suno. Isso **não** autoriza imitar a banda: a liberação de artistas da Warner é por adesão ("opt in") e virá em produtos próprios, ainda não lançados. **SUPOSIÇÃO** a partir do anúncio da WMG.

---

## 7. Do Suno para a banda real

Fluxo recomendado, com o que cada passo exige:

1. **Compor no Suno com letra própria** (Advanced, v6.1). Gere de 3 a 5 vezes cada versão, com o Variety em 0 quando estiver testando o prompt. Plano Pro.
2. **Escolher a versão final e consertar trechos** com Replace Section ou Edit Lyrics. Refaça a versão final com o **Max Mode** para a voz ficar estável. Pro.
3. **Baixar o arquivo** pelo botão oficial. Ele gasta um dos 20 downloads do mês no Pro, e é esse download que dá o uso comercial. Pro.
4. **Ver o andamento** no Song Editor, que mostra o tempo da música. Pro.
5. **Separar os stems:** Auto Split (até 12 faixas, 50 créditos) para mixar ou ensaiar; Split from Mix da voz (10 + 10 créditos) para ter o playback instrumental e a voz-guia. O v6.1 promete "less stem bleed". Pro.
6. **MIDI das partes** (cordas, sintetizadores, baixo, melodia da voz) pelo "Get MIDI" no Studio, 10 créditos por stem. Serve para o tecladista e o arranjador escreverem as partes, ou para trocar os sons por bibliotecas de orquestra de verdade. Premier.
7. **Exportar multipista em WAV** do Studio para a DAW (Reaper, Logic, Pro Tools etc.). Premier.
8. **Gravar as vozes reais por cima do instrumental**, usando a voz do Suno como guia de melodia e divisão. A voz do Suno sai da mixagem final. **SUPOSIÇÃO** de fluxo, coerente com os recursos acima.
9. **Banda ao vivo:** o playback das cordas e dos eletrônicos (os stems sem bateria, guitarra e baixo) pode virar trilha de apoio no show, como o Skillet faz com as cordas. **SUPOSIÇÃO**.

Atalhos e alternativas:
- **Voices:** o Rafael grava a própria voz no Suno e gera as guias já com o timbre dele. Ajuda a escolher o tom certo antes de ir para o estúdio. Pro, maior de 18 anos, `[verificar disponibilidade no Brasil]`.
- **Começar pela demo humana:** o Rafael grava voz e violão ou teclado e sobe o arquivo. Faz um Cover no estilo da banda ou usa o Add Instrumental. Aqui a melodia nasce humana desde o início, o que reforça a autoria. **SUPOSIÇÃO**.
- **Começar por MIDI:** sobe o MIDI da melodia ou dos acordes no Simple. O v6.1 promete seguir o MIDI mais de perto. Pro, navegador do computador.

Limites a saber:
- **O tom (tonalidade) não é escolhido de forma confiável pelo prompt.** Terceiros escrevem tom e BPM no Style, mas o Vocuno recomenda tratar o BPM "as a hint". Para a voz da cantora, talvez seja preciso transpor na DAW ou pedir de novo. **PISTA** + **SUPOSIÇÃO**.
- As guitarras não saem em duas faixas separadas (esquerda e direita). Um comentário de out/2026 diz: "Suno does not ever produce true two guitar tracks. [...] Suno fumbles the ball on ALL models with switch off leads" (@cloudrunner7, YouTube). Na regravação real, isso se resolve gravando as guitarras de verdade. **PISTA**.
- Vozes misturadas não se separam em "cantor" e "cantora" pelo stem (seção 3).

---

## 8. O que contradiz a ideia inicial

- **"O Suno faz o dueto sozinho":** ainda não de forma confiável. Até o fabricante só promete "melhor" no v6.1. Conte com várias gerações e conserto por trecho.
- **"Ter a voz da Sandy":** o Suno proíbe o uso de voz ou imagem de terceiros, e a verificação do Voices bloqueia vozes que não são de quem envia. Só dá para **descrever** o timbre. O mesmo vale para o John Cooper.
- **"Português do Brasil sai natural no rock":** o rock é justamente o estilo em que o sotaque estrangeiro mais aparece, segundo uma fonte brasileira. E o sotaque regional (carioca ou paulista) não é controlável.
- **"Voz rasgada de verdade":** o Suno amacia gritos. A boa notícia é que o drive do Skillet fica mais no rasgado e cantado do que no gutural.
- **"Gero e lanço":** sem plano pago, com download oficial e com regras da distribuidora, não dá. Faixas 100% IA estão perdendo monetização em algumas plataformas.
- **"Tudo o que eu subo fica comigo":** o Suno recebe licença perpétua sobre o que se envia, voz incluída, e diz que usa criações de usuários no treino.

---

## 9. Cinco prompts de estilo para dueto tipo Skillet

Regras usadas: idioma primeiro; gênero; andamento; 3 ou 4 instrumentos; as duas vozes descritas com contraste; arranjo do dueto; nenhum nome de artista. Todos ficam abaixo de 1.000 caracteres (a contagem está entre parênteses). Configuração sugerida: v6.1, Advanced, Vocal Gender em branco, Variety 0 nos testes, Max Mode só na versão final. **SUPOSIÇÃO** de método, apoiada nas seções 3 a 5. Nenhum destes prompts foi testado no app.

**Exclude sugerido para todos:** `English vocals, European Portuguese accent, autotune, rap, country, pop punk` (76 caracteres). Os itens "European Portuguese accent" e "pop punk" são aposta minha, não relato.

**P1. Hino de arena (o som central)** (501 caracteres)
```
Brazilian Portuguese vocals, symphonic hard rock, 2010s arena rock, 140 BPM, driving staccato string section, drop-tuned chugging electric guitars, pulsing electronic synths, punchy live drums, male and female duet, male lead: low gritty baritone with raspy distorted belts, female lead: sweet clear mezzo-soprano, light breathy tone, precise pitch, verses traded between voices, huge anthemic chorus with both voices together, female echo backing vocals, cinematic, powerful, polished modern rock mix
```

**P2. Balada pesada (começa no piano e explode)** (491 caracteres)
```
Brazilian Portuguese vocals, symphonic rock power ballad, 76 BPM, solo piano intro, soaring cello and violin section, slow build to heavy distorted guitars, big live drums in the chorus, male and female duet, female lead: sweet clear mezzo-soprano, soft and breathy in the verses, male lead: warm low baritone that turns raspy and gritty in the chorus, close harmonies on the final chorus, emotional, hopeful, quiet verses, explosive chorus, cinematic strings swell, polished modern rock mix
```

**P3. Mais pesado, com ponte gritada** (505 caracteres)
```
Brazilian Portuguese vocals, heavy symphonic alternative metal, 150 BPM, staccato strings and industrial electronic pulses, drop-tuned palm-muted guitars, double-kick drums, half-time breakdown, male and female duet, male lead: aggressive gritty baritone, raspy distorted belts, short screamed lines in the bridge, female lead: clean sweet mezzo-soprano singing the melodic hook, call and response between voices, anthemic chorus with both voices, dark, defiant, high energy, tight modern metal production
```

**P4. Rock eletrônico (fase mais pop)** (471 caracteres)
```
Brazilian Portuguese vocals, electronic hard rock, modern rock radio, 128 BPM, synth arpeggios and electronic drums blended with live drums, distorted guitar riffs, orchestral string stabs, male and female duet, male lead: low raspy baritone with gritty drive, female lead: bright clear mezzo-soprano, sweet and airy, verse 1 male, verse 2 female, chorus both voices in unison, catchy shout-along hook, uplifting, energetic, glossy polished production, wide stereo synths
```

**P5. Épico orquestral (abertura de show)** (489 caracteres)
```
Brazilian Portuguese vocals, cinematic orchestral hard rock, 120 BPM, full string orchestra and brass, choir pads, heavy drop-tuned guitars, thunderous tom-heavy drums, electronic pulse under the verses, male and female duet, male lead: deep powerful baritone with raspy distorted edge, female lead: pure clear mezzo-soprano, gentle breathy verses, soaring high notes, epic call and response bridge, massive final chorus with both voices and choir, triumphant, dramatic, wide cinematic mix
```

Se o resultado vier sem contraste entre as vozes, a variação a testar é a do Undetectr: apelide as vozes no Style ("Singer A: male, low gritty baritone... Singer B: female, sweet clear mezzo-soprano...") e use o apelido nas tags da letra.

---

## 10. Modelo de letra com divisão de vozes

A letra abaixo é **original e provisória**: serve só para mostrar a formatação e deve ser trocada pela letra do projeto. As tags ficam em inglês (não são cantadas), uma por linha, com linha em branco entre as seções. Os parênteses são ecos e backing vocals.

```
[Intro - staccato strings, synth pulse, no vocals]

[Verse 1 - Male Vocal, low and gritty]
Eu carrego um peso que ninguém vê
Cada noite a mesma guerra dentro de mim
Fecho os olhos e ainda ouço a voz
Que me diz que é melhor desistir

[Verse 2 - Female Vocal, soft and clear]
Eu te vejo lutar sem dizer
Que a ferida ainda está aberta em você
Mas eu fico, não vou te deixar
Segura a minha mão até o sol nascer

[Pre-Chorus - Female Vocal]
Quando tudo cair (cair)
Eu vou estar aqui

[Chorus - Duet, both voices together]
Não vou me entregar
Mesmo que o mundo desabe
Vamos levantar (levantar)
Mais forte do que antes

[Verse 3 - Male Vocal]
Tá escuro, mas eu sei andar
[Female Vocal]
Eu sou a luz quando você cansar
[Male Vocal]
Se eu cair
[Female Vocal]
Eu te levanto

[Chorus - Duet, both voices together]
Não vou me entregar
Mesmo que o mundo desabe
Vamos levantar (levantar)
Mais forte do que antes

[Bridge - Call and Response]
[Male Vocal, harsh shouted]
Ninguém me cala!
[Female Vocal]
Eu tô aqui
[Male Vocal, harsh shouted]
Ninguém me para!
[Female Vocal]
Eu tô aqui

[Breakdown - heavy guitars, half-time]

[Guitar Solo]

[Final Chorus - Duet, both voices, female harmony above]
Não vou me entregaaar
Mesmo que o mundo desabe
Vamos levantaaar (levantar)
Mais forte do que antes

[Outro - Female Vocal, soft, strings only]
Mais forte do que antes

[End]
```

Notas do modelo:
- Os versos 1 e 2 dão uma estrofe inteira a cada voz antes das trocas por linha, como recomendam as fontes da seção 3.
- O verso 3 e a ponte trocam de voz a cada linha curta (até 6 a 8 sílabas). É o trecho de maior risco: se sair trocado, conserte só ele.
- As frases gritadas estão só na ponte, são curtas e têm consoante forte.
- O canto simultâneo acontece só onde a letra é a mesma para os dois (refrão).
- "Tá" e "pra" ficam escritos como se cantam. Mantenha sempre a mesma grafia.
- As vogais esticadas aparecem só no refrão final.
- O [End] vai depois do [Outro], para a música não continuar sozinha.

---

## O que isso muda para as próximas fases

**Para o `03-guia-suno.md`:**
- Comece pela configuração: v6.1, Advanced, Vocal Gender em branco, Variety 0 nos testes, Max Mode na versão final, plano Pro no mínimo.
- Trate dueto como um processo em três etapas: gerar, escolher, consertar por trecho. Não é um prompt único.
- Inclua a lista de pronúncia do projeto: palavras que o Suno errar e a troca que funcionou, para reaproveitar entre as músicas.
- Deixe uma seção "o que não escrever": nomes de artista ou música em qualquer campo, instrução entre parênteses, contracanto com letra diferente.

**Para a composição das letras (frente de letras e dossiê):**
- Linhas curtas nas trocas de voz. Refrão com letra idêntica para as duas vozes. Vogais abertas nas notas longas. Poucas palavras em inglês.
- O papel de "resposta" da voz feminina (que as outras frentes descrevem no Skillet) é o formato que o Suno executa melhor: pergunta e resposta e eco entre parênteses. **SUPOSIÇÃO** a cruzar com a frente de som e produção.

**Evidências mais fortes:**
- A política de nomes, os direitos e downloads, os planos e os recursos de stems e MIDI têm fonte oficial.
- O método de dueto (contraste no Style, alternância por seção, mesma letra no canto conjunto) tem 4 a 5 fontes de terceiros que concordam.

**Evidências mais fracas:**
- Desempenho do v6.1 em português e em dueto: tem dois dias e nenhum teste independente.
- Truques de sotaque: relatos de modelos antigos.
- Os limites de campo, exceto o Style.

---

## Pendências

- `[A PREENCHER]` **Plano do Rafael** (Free, Pro ou Premier). Isso muda quais recursos o guia pode usar: no Free não há v6.1, stems, downloads comerciais e talvez nem Exclude.
- `[A PREENCHER]` **A cantora vai criar uma Voice no Suno?** Se sim, ela precisa aceitar a licença perpétua do Suno sobre a própria voz.
- `[A PREENCHER]` **O objetivo é lançar comercialmente** (Spotify) ou é um projeto pessoal? Isso define plano, download e distribuidora.
- `[verificar no app]` Se o Voices está disponível no Brasil. Se o Exclude e os sliders aparecem no plano dele. A escala do Variety.
- `[medir]` Desempenho real do v6.1 com os 5 prompts e o modelo de letra: quantas gerações até um dueto limpo, palavras com pronúncia errada, sotaque.
- `[assistir]` Vídeo do RecNow Music IA sobre o v6.1 (testes de português e dueto), que estava bloqueado nesta coleta.
- `[confirmar na frente 01]` A gravadora atual do Skillet (relevante para o acordo Warner–Suno).

Sem essas respostas, o guia sai escrito para o **plano Pro** e para **lançamento comercial**, o cenário mais exigente. Se o Rafael estiver no grátis, a parte de stems, MIDI e distribuição não se aplica.
