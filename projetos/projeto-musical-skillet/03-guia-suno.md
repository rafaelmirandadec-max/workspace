# Guia prático — músicas no estilo Skillet, em português, no Suno

Versão 3, 16/12/2026. Feito para o **plano Pro**, para **lançar no Spotify** e para **usar as vozes geradas pelo Suno** como guia, regravadas depois por vocês (decisões do Rafael de 16/12/2026). Base: `02-dossie-skillet.md` e as frentes 02 a 05 de `01-pesquisa/`. Revisado em 16/12/2026 (`revisoes/2026-12-16-dossie-e-guia.md`).

**Nada aqui foi testado no app ainda.** Os prompts seguem o que a pesquisa achou, mas o modelo atual (v6.1) saiu em 14/12/2026 e ainda não há teste independente dele em português nem em dueto. Trate a primeira rodada como teste e anote o que funcionou (seção 8).

---

## 1. Configuração

- **Modelo:** v6.1. O v6.1-wild varia mais e rasga mais a voz; use para explorar.
- **Modo:** Advanced (letra e estilo em campos separados).
- **Vocal Gender:** em branco. Se escolher, o Suno puxa tudo para uma voz só.
- **Variety:** 0 enquanto testa um prompt, para o estilo sair do jeito que você escreveu.
- **Style Influence:** padrão. Suba para 65–70% se o Suno ignorar o estilo.
- **Max Mode:** só na versão final. Ajuda a voz feminina não "virar outra pessoa" no fim da música.
- **Exclude:** `English vocals, European Portuguese accent, autotune, rap, country, pop punk`

---

## 2. O que nunca escrever

- **Nomes:** "Skillet", "John Cooper", "Jen Ledger", "Sandy" e títulos de músicas deles, em campo nenhum (estilo, título ou letra). O Suno remove ou bloqueia, e há processo em andamento por uso de nome de artista.
- **Instrução entre parênteses:** o que vai entre parênteses é cantado como eco ou voz de apoio.
- **Contracanto com letra diferente ao mesmo tempo:** ninguém relatou que funciona. Use pergunta e resposta ou eco.
- **Frase inteira em inglês na letra:** marca a música como cópia e piora o sotaque.

---

## 3. Descrever as vozes

**A sua (masculina, grave com drive).** Base: `raspy gritty baritone rock vocals`. Para o refrão ter força: `powerful belted chorus with grit`. Para o peso pontual: `short harsh screamed lines in the bridge`, `distorted vocal effect in breakdown`.
O registro grave (baritone) está nos prompts porque o contraste de registro com a voz dela é o que mais ajuda o Suno a separar as vozes, e porque é a sua voz. Há uma suspeita, ainda não testada, de que "baritone" e "deep" tirem energia do refrão. **Teste o E1 com e sem "baritone"** e fique com o que soar melhor. O Suno tende a amaciar gritos (PISTA); para o som do Skillet isso ajuda, porque o John mais rasga do que grita.

**A dela (timbre tipo Sandy).** Núcleo: `light airy soprano, sweet bell-like voice, clear crystalline tone, precise pitch`. Para introdução e ponte: `soft breathy and intimate`.
Evite `operatic`, `powerful diva` e `belting female vocals`, que puxam para lírico ou potência, o oposto desse timbre. Descreva a doçura **na voz dela**, não no arranjo: "gentle" e "smooth" soltos no estilo amolecem a música inteira.

**O contraste é o que faz o Suno separar as vozes.** Sempre descreva as duas, com timbre e registro diferentes. Nunca escreva só "duet".

Se a voz dela sair com cara de pop brasileiro demais, teste tirar o "Brazilian" do começo do estilo e deixar o idioma só na letra e no Exclude.

---

## 4. Cinco prompts de estilo

Todos abaixo de 1.000 caracteres (o que passa disso é cortado sem aviso).

**E1. Hino de arena, o som central (550 caracteres)**
```
Brazilian Portuguese vocals, symphonic hard rock, 2010s arena rock, 135 BPM, minor key, soaring violin and cello section, staccato strings, drop C chugging palm-muted guitars, crunchy high-gain rhythm guitar, subtle synth layers, punchy live drums, male and female duet, male lead: raspy gritty baritone rock vocals, powerful belted chorus with grit, female co-lead: light airy soprano, sweet bell-like voice, clear crystalline tone, precise pitch, female sings pre-chorus, both voices on the chorus, massive anthemic chorus, polished modern rock mix
```

**E2. Balada que começa no piano e explode (502)**
```
Brazilian Portuguese vocals, symphonic rock power ballad, 90 BPM, solo piano intro, soaring cello and violin section, slow build to heavy distorted guitars, big drums in the chorus, male and female duet, female lead in verses: light airy soprano, soft breathy and intimate, sweet bell-like tone, male vocals: warm low voice turning raspy and gritty in the chorus, close harmonies on the final chorus, emotional, hopeful, quiet verses, explosive chorus, cinematic strings swell, polished modern rock mix
```

**E3. Mais pesado, com ponte gritada (527)**
```
Brazilian Portuguese vocals, heavy symphonic alternative metal, 160 BPM half-time feel, staccato strings, industrial electronic pulses, drop B palm-muted guitars, half-time breakdown, male and female duet, male lead: aggressive raspy gritty baritone, distorted belts, short harsh screamed lines in the bridge, distorted vocal effect in breakdown, female co-lead: light clear soprano singing the melodic pre-chorus, call and response between voices, anthemic chorus with both voices, dark, defiant, tight modern metal production
```

**E4. Rock eletrônico de rádio (472)**
```
Brazilian Portuguese vocals, electronic hard rock, modern rock radio, 126 BPM, synth arpeggios blended with live drums, distorted guitar riffs, orchestral string stabs, male and female duet, male lead: raspy gritty baritone rock vocals, female co-lead: bright clear soprano, sweet and airy, verse 1 male, pre-chorus female, chorus both voices, catchy shout-along hook in the first 15 seconds, uplifting fight song, energetic, glossy polished production, wide stereo synths
```

**E5. Épico orquestral, abertura de show (477)**
```
Brazilian Portuguese vocals, cinematic orchestral hard rock, 120 BPM, full string orchestra, choir pads, heavy drop-tuned guitars, thunderous tom-heavy drums, electronic pulse under the verses, male and female duet, male lead: powerful raspy baritone with distorted edge, female co-lead: pure clear light soprano, gentle and breathy in the intro and outro, epic call and response bridge, massive final chorus with both voices and choir, triumphant, dramatic, wide cinematic mix
```

Se as vozes saírem embaralhadas, teste a variação com apelidos: troque o trecho das vozes por `Singer A: male, raspy gritty baritone rock vocals. Singer B: female, light airy soprano, sweet bell-like voice.` e use `[Singer A]` e `[Singer B]` nas marcações da letra.

---

## 5. A estrutura do dueto

O molde vem do que o Skillet faz mais vezes:

1. **Intro:** ela, suave (ou instrumental com cordas).
2. **Verso 1:** você, grave e rouco.
3. **Pré-refrão:** ela, subindo.
4. **Refrão:** os dois, você à frente.
5. **Pós-refrão:** você, grito curto ou "oh-oh".
6. **Verso 2:** alternando linhas curtas, em pergunta e resposta.
7. **Pré-refrão:** ela.
8. **Refrão:** os dois.
9. **Ponte:** você rasgando, ela respondendo baixinho.
10. **Breakdown** (opcional).
11. **Pré-refrão:** ela, reabrindo a música.
12. **Refrão final:** os dois, ela uma harmonia acima.
13. **Fim:** ela sozinha, delicada.

Regras de formatação:
- uma marcação por linha, com linha em branco entre as seções, e curta: de 2 a 5 palavras, uma mudança por colchete;
- marque também a intro e o fim, que é onde o Suno mais erra quem canta;
- dê uma estrofe inteira a cada voz antes de começar a trocar por linha;
- nas trocas por linha, use frases curtas (até 6 sílabas segundo um guia, de 7 a 9 segundo outro) e com a **mesma contagem de sílabas dos dois lados**;
- os dois cantam juntos só onde a letra é a mesma;
- `[End]` vai depois do `[Outro]`, para a música não continuar sozinha.

---

## 6. Português no Suno

Segundo uma fonte brasileira, o rock é o estilo em que o sotaque estrangeiro mais aparece. Usuários relatam sotaque de Portugal ou de Angola e palavras trocadas ("girando" virou "dirando"), mas em modelos antigos. Não há controle de sotaque regional. Truques relatados (PISTA; os dois primeiros têm mais de uma fonte):
- `Brazilian Portuguese vocals` como **primeira** coisa do estilo, e `English vocals` no Exclude;
- escreva como se canta (`tá`, `pra`, `cê`) e mantenha sempre a mesma grafia;
- palavra que sai errada: troque por outra, não insista;
- siglas e números por extenso;
- vogal esticada (`fiiim`) só no refrão final, com moderação.

Regras de prosódia para escrever a letra (frente 04):
- **tônica no tempo forte:** leia o verso batendo palma no tempo 1;
- **fim de frase gritada em oxítona ou monossílabo:** paz, voz, chão, dor, fim, luz, céu, sou, vou, já, aqui, coração;
- **vogal aberta nas notas longas:** já, fé, pé, só, voz, céu;
- **evite** ênclise de hinário ("levanta-te", "salva-me"), jargão de culto ("unção", "vitória", "guerreiro") e rima de infinitivo (viver/vencer/esquecer);
- **"esta noite" é longo:** use "hoje", "agora", "já".

Temas pesados (suicídio, automutilação, luto) podem entrar, decisão do Rafael. Para tratar com cuidado, como o Skillet faz em "The Last Night" (SUPOSIÇÃO de método, apoiada na frente 04):
- nunca descreva método, ferimento ou cena de ato;
- a dor fica no verso, e a saída chega no refrão ou na ponte: a música termina com alguém que fica;
- a voz dela pode ser quem segura do outro lado (ligação, mão, porta), como no arquétipo "Fica na Linha";
- na divulgação dessas faixas, inclua o CVV (188, ligação gratuita, 24 horas) na descrição e nos posts;
- a moderação do Suno pode bloquear palavras explícitas; use imagem em vez de termo clínico.

---

## 7. Letra-piloto: "Rasgando o Breu"

Original, rascunho para o primeiro teste. É o arquétipo "acordar vivo" com cena brasileira: um quarto de UTI. Ele está desacordado e luta por dentro; ela é a voz que ele ouve de fora. Fé implícita, como decidido pelo Rafael: ela pode ser a pessoa amada ou Deus, e a letra não diz qual. Use com o prompt E1.

O título é provisório. Antes de lançar, confira se título e gancho não lembram música do Skillet: a primeira versão desta letra se chamava "Sinal Vital", tradução de *Vital Signs*, coletânea da banda de 2014, e foi trocada por isso. "Bate, Coração" também ficou de fora como título, porque é o nome de um sucesso da Elba Ramalho.

```
[Intro - Female Vocal, soft]
Eu tô aqui, do outro lado
Ouve a minha voz

[Verse 1 - Male Vocal]
Luz branca no teto, um bipe sem fim
Meu corpo é uma casa trancada pra mim
Me chamam de longe, um eco sem voz
A linha tá reta e me deixa a sós

[Pre-Chorus - Female Vocal]
Se ainda há calor (calor)
Aperta a minha mão
Não solta, não

[Chorus - Both]
Bate, coração! (bate, coração)
Ainda não é o fim
Eu ouço a sua voz
Rasgando o breu em mim

[Post-Chorus - Male Vocal, shouted]
Ei! Acorda! Já!

[Verse 2 - Male Vocal]
Eu vi o breu de perto
[Female Vocal]
E eu não saí de lá
[Male Vocal]
Ouvi meu nome ao longe
[Female Vocal]
Fui eu quem te chamou
[Male Vocal]
O peso é demais
[Female Vocal]
Me dá metade, vem

[Pre-Chorus - Female Vocal]
Se ainda há calor (calor)
Aperta a minha mão
Não solta, não

[Chorus - Both]
Bate, coração! (bate, coração)
Ainda não é o fim
Eu ouço a sua voz
Rasgando o breu em mim

[Bridge - Male Vocal, screamed]
Hoje não!
[Female Vocal, whisper]
Respira
[Male Vocal, screamed]
Hoje não!
[Female Vocal, whisper]
Volta pra mim

[Breakdown - Male Vocal, growl]
Hoje não

[Pre-Chorus - Female Vocal]
Se ainda há calor (calor)
Aperta a minha mão

[Final Chorus - Both, harmony]
Bate, coração! (bate, coração)
Ainda não é o fiiim
Eu ouço a sua voz
Rasgando o breu em mim

[Outro - Female Vocal, soft]
Bate, coração

[End]
```

"Bate, coração" no refrão é expressão comum, mas é também o título de um sucesso da Elba Ramalho. Serve para o teste; antes de lançar, decida se mantém ou troca o gancho.

O que testar com ela: se o pré-refrão sai com a voz dela; se a troca por linha do verso 2 e da ponte respeita as marcações; se "coração", "fim" e "breu" saem com sotaque brasileiro; se o grito da ponte fica rasgado ou amaciado. No verso 2, as linhas dele têm de 5 a 7 sílabas e as dela, 6; se o Suno trocar a voz no meio da frase, iguale as contagens.

---

## 8. Fluxo de trabalho

1. **Gerar:** letra + um prompt (E1 para começar), Variety 0. Gere de 3 a 5 vezes.
2. **Escolher** a melhor e anotar o que errou: voz trocada, pronúncia, sotaque, estrutura.
3. **Consertar só o trecho** com Replace Section ou edição por texto ("troque a palavra X por Y"). Não gere a música toda de novo.
4. **Versão final com Max Mode.**
5. **Baixar pelo botão oficial.** É esse download que dá o uso comercial (20 por mês no Pro). Baixar música do plano grátis, gravar a tela ou o som não vale.
6. **Separar os stems** (Auto Split, até 12 faixas) e tirar o playback sem voz.
7. **Gravar as vozes reais** de vocês por cima do instrumental, usando a voz do Suno só como guia de melodia e divisão. A voz do Suno sai da mixagem final.
8. **Distribuir.** Segundo um levantamento de terceiro (PISTA, fonte única), Spotify e DistroKid aceitam música com IA desde que não se passe por outra pessoa, não seja spam e os direitos sejam seus. Algumas plataformas limitam ou cortam a monetização de faixa 100% IA. Confirme as regras da distribuidora antes de subir.

**Tom da música:** o Suno não obedece tom de forma confiável pelo prompt. Se o refrão ficar alto demais para a sua voz grave, ou baixo demais para ela, transponha na DAW ou gere de novo. Os refrões do Skillet sobem até Lá4–Dó5 na voz masculina.

**Registro de testes:** guarde uma lista "palavra que o Suno errou → troca que funcionou" e reaproveite em todas as músicas.

---

## 9. Direitos e cuidados para lançar

- **Plano pago e download oficial** são as duas condições para uso comercial. Música feita no plano grátis é do Suno; assinar depois pode dar direito retroativo em alguns casos, mas não é garantido.
- **A letra é de vocês** em qualquer plano, mas tudo o que vocês enviam ao Suno (letra, áudio, voz) entra numa licença mundial, perpétua e irrevogável para ele usar, inclusive no treino. Para o instrumental, o Suno cede o que tem, mas não garante que exista direito autoral sobre ele.
- **Não remova a marca d'água nem os metadados do Suno.** Fere os termos, e há sites que vendem esse serviço.
- **Voices (subir a própria voz):** vocês decidiram não usar; as vozes do Suno servem só de guia. Se mudarem de ideia: o que se envia entra numa licença perpétua do Suno, inclusive para treino, e a voz da cantora teria de ser criada na conta dela. Não existe jeito legítimo de usar a voz da Sandy.
- **As músicas que vocês gerarem podem entrar no treino do Suno** (o próprio Suno admitiu em 22/09/2026).
- **Indústria:** Warner e BMG (gravadora e editora) e a distribuidora Believe fizeram acordo com o Suno; Universal e Sony continuam processando. Não achamos relato de usuário processado, mas as regras das plataformas mudam rápido.
- **Regravar com as vozes reais** é o que mais protege o projeto: tira a música da categoria "totalmente IA" e fortalece a autoria (SUPOSIÇÃO). Se houver dinheiro envolvido, vale consultar um advogado.

---

## Pendências

- `[verificar no app]` Se Exclude e os controles aparecem no Pro; a escala do Variety.
- `[medir]` Rodar E1 com "Rasgando o Breu": quantas gerações até um dueto limpo, palavras erradas, sotaque.
- `[assistir]` Vídeo "Atualização Suno v6.1: o que mudou (eu testei na prática)", do canal RecNow Music IA (15/12/2026), com testes de português e dueto. Estava bloqueado para nós.
