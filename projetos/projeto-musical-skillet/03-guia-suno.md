# Guia prático — músicas no estilo Skillet, em português, no Suno

Versão 1, 16/12/2026. Feito para o **plano Pro** e para **lançar no Spotify**, decisões do Rafael de 16/12/2026. Base: `02-dossie-skillet.md` e as frentes 02 a 05 de `01-pesquisa/`.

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

**A sua (masculina, grave com drive).** Base: `raspy gritty male rock vocals`. Para o refrão ter força: `powerful belted chorus with grit`. Para o peso pontual: `short harsh screamed lines in the bridge`, `distorted vocal effect in breakdown`.
Atenção: "deep" e "baritone" puxam a melodia para baixo e podem tirar a energia do refrão. Use só se o Suno estiver cantando alto demais para a sua voz. O Suno tende a amaciar gritos; para o som do Skillet isso ajuda, porque o John mais rasga do que grita.

**A dela (timbre tipo Sandy).** Núcleo: `light airy soprano, sweet bell-like voice, clear crystalline tone, precise pitch`. Para introdução e ponte: `soft breathy and intimate`.
Evite `operatic`, `powerful diva` e `belting female vocals`, que puxam para lírico ou potência, o oposto desse timbre. Descreva a doçura **na voz dela**, não no arranjo: "gentle" e "smooth" soltos no estilo amolecem a música inteira.

**O contraste é o que faz o Suno separar as vozes.** Sempre descreva as duas, com timbre e registro diferentes. Nunca escreva só "duet".

---

## 4. Cinco prompts de estilo

Todos abaixo de 1.000 caracteres (o que passa disso é cortado sem aviso).

**E1. Hino de arena, o som central (546 caracteres)**
```
Brazilian Portuguese vocals, symphonic hard rock, 2010s arena rock, 135 BPM, minor key, soaring violin and cello section, staccato strings, drop C chugging palm-muted guitars, crunchy high-gain rhythm guitar, subtle synth layers, punchy live drums, male and female duet, male lead: raspy gritty male rock vocals, powerful belted chorus with grit, female co-lead: light airy soprano, sweet bell-like voice, clear crystalline tone, precise pitch, female sings pre-chorus, both voices on the chorus, massive anthemic chorus, polished modern rock mix
```

**E2. Balada que começa no piano e explode (502)**
```
Brazilian Portuguese vocals, symphonic rock power ballad, 90 BPM, solo piano intro, soaring cello and violin section, slow build to heavy distorted guitars, big drums in the chorus, male and female duet, female lead in verses: light airy soprano, soft breathy and intimate, sweet bell-like tone, male vocals: warm low voice turning raspy and gritty in the chorus, close harmonies on the final chorus, emotional, hopeful, quiet verses, explosive chorus, cinematic strings swell, polished modern rock mix
```

**E3. Mais pesado, com ponte gritada (530)**
```
Brazilian Portuguese vocals, heavy symphonic alternative metal, 160 BPM half-time feel, staccato strings, industrial electronic pulses, drop B palm-muted guitars, half-time breakdown, male and female duet, male lead: aggressive raspy gritty male vocals, distorted belts, short harsh screamed lines in the bridge, distorted vocal effect in breakdown, female co-lead: light clear soprano singing the melodic pre-chorus, call and response between voices, anthemic chorus with both voices, dark, defiant, tight modern metal production
```

**E4. Rock eletrônico de rádio (468)**
```
Brazilian Portuguese vocals, electronic hard rock, modern rock radio, 126 BPM, synth arpeggios blended with live drums, distorted guitar riffs, orchestral string stabs, male and female duet, male lead: raspy gritty male rock vocals, female co-lead: bright clear soprano, sweet and airy, verse 1 male, pre-chorus female, chorus both voices, catchy shout-along hook in the first 15 seconds, uplifting fight song, energetic, glossy polished production, wide stereo synths
```

**E5. Épico orquestral, abertura de show (469)**
```
Brazilian Portuguese vocals, cinematic orchestral hard rock, 120 BPM, full string orchestra, choir pads, heavy drop-tuned guitars, thunderous tom-heavy drums, electronic pulse under the verses, male and female duet, male lead: powerful raspy male vocals with distorted edge, female co-lead: pure clear light soprano, gentle breathy intro and outro, epic call and response bridge, massive final chorus with both voices and choir, triumphant, dramatic, wide cinematic mix
```

Se as vozes saírem embaralhadas, teste a variação com apelidos: troque o trecho das vozes por `Singer A: male, raspy gritty rock vocals. Singer B: female, light airy soprano, sweet bell-like voice.` e use `[Singer A]` e `[Singer B]` nas marcações da letra.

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
- uma marcação por linha, com linha em branco entre as seções;
- marque também a intro e o fim, que é onde o Suno mais erra quem canta;
- dê uma estrofe inteira a cada voz antes de começar a trocar por linha;
- nas trocas por linha, use frases curtas, de 6 a 8 sílabas;
- os dois cantam juntos só onde a letra é a mesma;
- `[End]` vai depois do `[Outro]`, para a música não continuar sozinha.

---

## 6. Português no Suno

O rock é o estilo em que o Suno mais escorrega para sotaque de Portugal ou troca palavras ("girando" virou "dirando" num relato). Não há controle de sotaque regional. O que tem mais de uma fonte:
- `Brazilian Portuguese vocals` como **primeira** coisa do estilo, e `English vocals` no Exclude;
- escreva como se canta (`tá`, `pra`, `cê`) e mantenha sempre a mesma grafia;
- palavra que sai errada: troque por outra, não insista;
- siglas e números por extenso;
- vogal esticada (`vitaaal`) só no refrão final, com moderação.

Regras de prosódia para escrever a letra (frente 04):
- **tônica no tempo forte:** leia o verso batendo palma no tempo 1;
- **fim de frase gritada em oxítona ou monossílabo:** paz, voz, chão, dor, fim, luz, céu, sou, vou, já, aqui, coração;
- **vogal aberta nas notas longas:** já, fé, pé, só, voz, céu;
- **evite** ênclise de hinário ("levanta-te", "salva-me"), jargão de culto ("unção", "vitória", "guerreiro") e rima de infinitivo (viver/vencer/esquecer);
- **"esta noite" é longo:** use "hoje", "agora", "já".

---

## 7. Letra-piloto: "Sinal Vital"

Original, rascunho para o primeiro teste. É o arquétipo "acordar vivo" com cena brasileira: um quarto de UTI. Ele está em coma e luta por dentro; ela é a voz que ele ouve do lado de fora. Fé implícita: ela pode ser a pessoa amada ou Deus. Use com o prompt E1.

```
[Intro - Female Vocal, soft, piano and strings]
Eu tô aqui do lado de fora
Ouve a minha voz

[Verse 1 - Male Vocal, low and gritty]
Luz branca no teto, um bipe sem fim
O corpo parado e a guerra em mim
Me chamam de longe, não sei de onde vem
A linha tá reta e eu não sou ninguém

[Pre-Chorus - Female Vocal, light airy]
Se você me ouvir (me ouvir)
Aperta a minha mão
Não solta, não

[Chorus - Duet, both voices, male lead]
Tem sinal vital! (sinal vital)
Bate, coração
Ninguém apaga a luz
Ninguém me põe no chão

[Post-Chorus - Male Vocal, shouted]
Ei! Eu ainda tô aqui!

[Verse 2 - Male Vocal]
Eu vi o breu de perto
[Female Vocal]
E eu fiquei no corredor
[Male Vocal]
Ouvi meu nome no escuro
[Female Vocal]
Era eu, era o amor
[Male Vocal]
O peso é demais
[Female Vocal]
Me dá a metade, vem

[Pre-Chorus - Female Vocal, light airy]
Se você me ouvir (me ouvir)
Aperta a minha mão
Não solta, não

[Chorus - Duet, both voices, male lead]
Tem sinal vital! (sinal vital)
Bate, coração
Ninguém apaga a luz
Ninguém me põe no chão

[Bridge - Male Vocal, harsh screamed]
Hoje não!
[Female Vocal, soft whisper]
Respira
[Male Vocal, harsh screamed]
Hoje não!
[Female Vocal, soft whisper]
Volta pra mim

[Breakdown - half-time, heavy guitars, distorted vocal effect]

[Pre-Chorus - Female Vocal]
Se você me ouvir (me ouvir)
Aperta a minha mão

[Final Chorus - Duet, both voices, female harmony above]
Tem sinal vitaaal! (sinal vital)
Bate, coração
Ninguém apaga a luz
Ninguém me põe no chão

[Outro - Female Vocal, soft, strings only]
Bate, coração

[End]
```

O que testar com ela: se o pré-refrão sai com a voz dela; se a troca por linha do verso 2 e da ponte respeita as marcações; se "vital", "coração" e "chão" saem com sotaque brasileiro; se o grito da ponte fica rasgado ou amaciado.

---

## 8. Fluxo de trabalho

1. **Gerar:** letra + um prompt (E1 para começar), Variety 0. Gere de 3 a 5 vezes.
2. **Escolher** a melhor e anotar o que errou: voz trocada, pronúncia, sotaque, estrutura.
3. **Consertar só o trecho** com Replace Section ou edição por texto ("troque a palavra X por Y"). Não gere a música toda de novo.
4. **Versão final com Max Mode.**
5. **Baixar pelo botão oficial.** É esse download que dá o uso comercial (20 por mês no Pro). Baixar música do plano grátis, gravar a tela ou o som não vale.
6. **Separar os stems** (Auto Split, até 12 faixas) e tirar o playback sem voz.
7. **Gravar as vozes reais** de vocês por cima do instrumental, usando a voz do Suno só como guia de melodia e divisão. A voz do Suno sai da mixagem final.
8. **Distribuir.** Spotify, DistroKid e outros aceitam música feita com IA nas regras normais. Confirme as regras da distribuidora que escolher.

**Tom da música:** o Suno não obedece tom de forma confiável pelo prompt. Se o refrão ficar alto demais para a sua voz grave, ou baixo demais para ela, transponha na DAW ou gere de novo. Os refrões do Skillet sobem até Lá4–Dó5 na voz masculina.

**Registro de testes:** guarde uma lista "palavra que o Suno errou → troca que funcionou" e reaproveite em todas as músicas.

---

## 9. Direitos e cuidados para lançar

- **Plano pago e download oficial** são as duas condições para uso comercial. Música feita no plano grátis é do Suno e não vira sua se você assinar depois.
- **A letra é de vocês** em qualquer plano. Para o instrumental, o Suno cede o que tem, mas não garante que exista direito autoral sobre ele.
- **Não remova a marca d'água nem os metadados do Suno.** Fere os termos, e há sites que vendem esse serviço.
- **Voices (subir a própria voz):** o que se envia entra numa licença perpétua do Suno, inclusive para treino. Se a cantora quiser usar, a voz tem de ser criada na conta dela, e ela precisa saber disso antes. Não existe jeito legítimo de usar a voz da Sandy.
- **As músicas que vocês gerarem podem entrar no treino do Suno** (o próprio Suno admitiu em 22/09/2026).
- **Gravadoras:** Warner, BMG e Believe fizeram acordo com o Suno; Universal e Sony continuam processando. Não há relato de usuário processado, mas as regras das plataformas mudam rápido.
- **Regravar com as vozes reais** é o que mais protege o projeto: tira a música da categoria "totalmente IA" e fortalece a autoria (SUPOSIÇÃO). Se houver dinheiro envolvido, vale consultar um advogado.

---

## Pendências

- `[A PREENCHER]` Grau de fé nas letras. Este guia supõe fé implícita, como o Skillet.
- `[A PREENCHER]` Vocês vão subir as próprias vozes no Suno (Voices) ou só regravar depois?
- `[verificar no app]` Se Voices está disponível no Brasil; se Exclude e os controles aparecem no Pro; a escala do Variety.
- `[medir]` Rodar E1 com "Sinal Vital": quantas gerações até um dueto limpo, palavras erradas, sotaque.
- `[assistir]` Vídeo "Atualização Suno v6.1: o que mudou (eu testei na prática)", do canal RecNow Music IA (15/12/2026), com testes de português e dueto. Estava bloqueado para nós.
