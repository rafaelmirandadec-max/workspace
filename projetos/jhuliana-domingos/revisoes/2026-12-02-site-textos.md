# Revisão — textos do site e do Google (Jhuliana Domingos, advocacia)

Data: 02/12/2026 · Revisor: @revisor · Terceira revisão do projeto
Peças revisadas (todas versão 1, `copywriter`, 02/12/2026):
- `06-copy/site/_comum.md`
- `06-copy/site/inicio.md`
- `06-copy/site/imoveis-e-aluguel.md`
- `06-copy/site/plano-de-saude-e-direito-medico.md`
- `06-copy/site/trabalhista.md`
- `06-copy/site/outras-areas-civis.md`
- `06-copy/site/sobre.md`
- `06-copy/site/contato.md`
- `06-copy/site/politica-de-privacidade.md`
- `06-copy/google-servicos.md`

Lido antes: `PROTOCOLO.md`, skill `conformidade`, seção 8 da skill `copywriting-resposta-direta`, `00-briefing.md` (com as decisões de 02/12/2026, inclusive as da noite), `04-funil.md`, `05-voz.md` v2, seção 4 do `01-pesquisa/dossie-civel.md`, seção 5 do `01-pesquisa/dossie-local.md` e os dois pareceres anteriores em `revisoes/`.

## Veredito

**Bloqueado em quatro pontos, liberado com avisos no resto.** Nenhum bloqueio exige reescrever página inteira. São um botão (que está em todas as páginas), duas frases jurídicas erradas ou imprecisas e a Política de privacidade, que ainda não cumpre a LGPD. Corrigidos os quatro, o site pode seguir para a Jhuliana aprovar e depois para o HTML.

- **Bloqueios:** B1, botão "Agendar consulta" (todas as páginas); B2, trabalhista apresentado como Direito Civil (Outras áreas civis); B3, contrato de gaveta "registrado no cartório" (Imóveis e aluguel); B4, encarregado de dados e direitos incompletos (Política de privacidade).
- **Página de saúde:** liberada com avisos. Não tem "liminar", não toma lado e as duas regras citadas de memória conferem.
- **Títulos e metas:** os 16 cabem no limite, e as contagens à mão bateram uma a uma com o Python.

Este parecer não é parecer jurídico. Quem aprova é a própria Jhuliana, como advogada responsável e controladora dos dados.

---

## Normas e fontes conferidas nesta revisão

Li as fontes em 02/12/2026, entre 19h30 e 19h35 UTC, pelo leitor do ambiente (o `curl` direto ao Planalto devolveu resposta vazia).

- **Provimento 205/2021**, site da OAB (oab.org.br/leisnormas/legislacao/provimentos/205-2021): arts. 2º (IV, VI, VIII), 3º (I a V e §1º), 6º e parágrafo único, Anexo Único (mala direta e grupos de WhatsApp). Batem com o que os pareceres anteriores citaram.
- **CLT** (Decreto-Lei 5.452/1943, Planalto): arts. 445, 451, 477, §6º, 844 e 846.
- **Lei 9.099/1995** (Planalto): arts. 3º, 8º, 9º e 41, §2º.
- **Lei 6.015/1973** (Planalto, versão compilada): arts. 216-A e 216-B.
- **Código Civil** (Planalto, versão compilada): arts. 108 e 1.245.
- **LGPD** (Lei 13.709/2018, Planalto, versão compilada): arts. 7º, 9º, 11, 18 e 41.
- **Resolução CD/ANPD nº 2/2022:** cópia do DOU de 28/01/2022 hospedada no gov.br (gov.br/palmares/.../resolucao-cd-anpd-n2-2022.pdf). O link do DOU em in.gov.br recusou a leitura. Conferi os arts. 2º, I, 3º, 4º e 11. **Não conferi** alterações posteriores nem a Resolução CD/ANPD nº 18/2024 (encarregado).
- **RN ANS nº 623/2024:** **não li o texto da norma.** Li o FAQ oficial da ANS sobre a RN 623, versão de 17/09/2025, em gov.br/ans (item 25), que descreve o art. 14.
- **Código de Ética Médica** (Res. CFM 2.217/2018), PDF do portal do CFM (portal.cfm.org.br/images/PDF/cem2019.pdf): arts. 88 e 89.
- **Contatos em São José (SC):** página "Contatos São José" do TJSC (tjsc.jus.br/contatos/sao-jose), página da Comarca de São José (tjsc.jus.br/comarcas/sao-jose) e a ficha do Núcleo Regional de São José da Defensoria no portal do Governo de SC (sc.gov.br/unidades-prestadoras/nucleo-regional-de-sao-jose-1899). O site da Defensoria (defensoria.sc.def.br) bloqueou o leitor.
- **Cadastro Nacional dos Advogados:** o endereço cna.oab.org.br abre a consulta pública. Não fiz a consulta da inscrição.

### Resultado da conferência dos fatos jurídicos citados de memória

**CLT, art. 445, parágrafo único. Confere.** "O contrato de experiência não poderá exceder de 90 (noventa) dias."

**CLT, art. 451. Confere.** O contrato por prazo determinado "prorrogado mais de uma vez passará a vigorar sem determinação de prazo". Logo, "até 90 dias, com uma única prorrogação dentro desse limite" está certo.

**CLT, art. 477, §6º. Confere.** O pagamento das verbas e a entrega dos documentos "deverão ser efetuados até dez dias contados a partir do término do contrato" (redação da Lei 13.467/2017).

**CLT, art. 844. Confere.** A falta do reclamante "importa o arquivamento da reclamação", e a do reclamado "importa revelia, além de confissão quanto à matéria de fato". O §2º acrescenta custas para o reclamante ausente. "A ausência tem consequências para os dois lados" está correto. Pelo art. 846, a tentativa de acordo é obrigatória ("Aberta a audiência, o juiz ou presidente proporá a conciliação"). O "normalmente" da página é mais fraco que a lei, mas não está errado.

**Lei 9.099, arts. 3º e 9º. Conferem.** O teto do Juizado é de 40 salários mínimos (art. 3º, I). Até 20, as partes "comparecerão pessoalmente, podendo ser assistidas por advogado"; acima disso, "a assistência é obrigatória" (art. 9º). **Falta uma informação que a página omite:** "No recurso, as partes serão obrigatoriamente representadas por advogado" (art. 41, §2º). Ver aviso A9.

**Lei 6.015, art. 216-A. Confere.** "É admitido o pedido de reconhecimento extrajudicial de usucapião, que será processado diretamente perante o cartório do registro de imóveis [...] a requerimento do interessado, representado por advogado". A usucapião em cartório "em algumas situações" está correta. O art. 216-B (Lei 14.382/2022) também prevê adjudicação compulsória em cartório para promessa de venda. É útil para corrigir o B3.

**Código Civil, art. 1.245. Confere, mas a frase da página vai além dele.** "Transfere-se entre vivos a propriedade mediante o registro do título translativo no Registro de Imóveis." O problema está no B3: o contrato de gaveta, em regra, não é o título que se registra (art. 108).

**RN ANS 623/2024, negativa por escrito. Confere pelo FAQ oficial da ANS.** O item 25 diz que "o artigo 14 da mesma Resolução impõe o dever de reduzir a termo e entrega ao solicitante nos casos de negativa de autorização para realização do procedimento ou serviço assistencial". Ou seja, a operadora tem de entregar a negativa por escrito, e não só quando a pessoa pede. A frase da página ("Se for negativa, peça por escrito, com o motivo") não está errada, mas fica aquém da norma. Ver aviso A6. Não li o texto da RN, então não cito prazo nem a redação literal do art. 14.

**Prontuário. Confere no essencial.** O Código de Ética Médica veda ao médico "negar ao paciente ou, na sua impossibilidade, a seu representante legal, acesso a seu prontuário, deixar de lhe fornecer cópia quando solicitada" (art. 88). "Familiares podem pedir em situações específicas" é vago o bastante para não errar. Não conferi a regra do CFM sobre pedido de familiar de paciente falecido, por isso a frase deve continuar vaga. O CEM vale para médicos. Outros profissionais têm código próprio, e por isso "ao hospital, à clínica ou ao profissional" está correto como orientação geral.

**Resolução CD/ANPD 2/2022, encarregado. Confere, mas a dispensa pode não valer para ela.** Ver o bloqueio B4.

**LGPD, arts. 7º, 11 e 18, citados na Política. Conferem nos incisos citados.** O art. 18 tem mais direitos do que a Política lista. Ver o B4.

---

## Bloqueios

### B1. Todas as páginas: o botão "Agendar consulta pelo WhatsApp"

**Decisão pedida: "Enviar mensagem pelo WhatsApp", em todas as páginas, no botão principal, no cabeçalho e no flutuante.**

**Por que bloqueia:**
- **A norma.** O Prov. 205, art. 3º, §1º, define a publicidade sóbria como a que informa "sem incitar diretamente ao litígio judicial, administrativo ou à contratação de serviços". O art. 2º, VIII, chama de captação o marketing que se destina "a angariar clientes pela indução à contratação dos serviços". "Agendar consulta" é o pedido de contratar a consulta paga, repetido três vezes por página. "Enviar mensagem" é o meio de contato, que é o que o Anexo Único e a cartilha do CFOAB (item 04) admitem no botão.
- **A coerência.** O botão não agenda nada. Ele abre uma conversa em que a Jhuliana, em até 24 horas úteis, diz se é área dela (Contato, passo 2; Outras áreas civis, chamada final). Na página Outras áreas civis, o título "Não sabe se o seu caso é desta área?" seguido de "Agendar consulta" se contradiz.
- **A consistência.** Hoje o site tem três rótulos: "Agendar consulta" (principal), "WhatsApp" (cabeçalho) e "Enviar mensagem pelo WhatsApp" (flutuante). O `05-voz.md` já usa "Enviar mensagem" no Instagram.

**Onde trocar:**
- `_comum.md`: [BOTÃO PRINCIPAL] e a alternativa. Apagar a alternativa e deixar só "Enviar mensagem pelo WhatsApp". O cabeçalho pode continuar "WhatsApp", por espaço.
- Configuração e corpo de: `inicio.md` (2 botões), `imoveis-e-aluguel.md` (2), `plano-de-saude-e-direito-medico.md` (2), `trabalhista.md` (2), `outras-areas-civis.md` (2), `sobre.md` (2), `contato.md` (2).
- **Mensagem pré-preenchida do Início:** trocar "Olá! Vim pelo site e gostaria de agendar uma consulta." por "Olá! Vim pelo site, pela página inicial." É a mesma lógica que o próprio `copywriter` aplicou no Sobre, e separa a origem na planilha.
- **Para a conversa principal:** o `04-funil.md` (seções 3.2 e 4) ainda diz "Agendar consulta pelo WhatsApp" e o link de agendamento do Google traz "gostaria de agendar uma consulta". Atualizar para não voltar ao texto antigo na montagem.

### B2. Outras áreas civis: trabalhista apresentado como parte do Direito Civil

**Trecho ([HERO]):** "O Direito Civil cuida das relações do dia a dia entre pessoas e empresas. Além de imóveis, plano de saúde e trabalhista, que têm páginas próprias, atuo em seguros, consumidor, contratos e indenizações".

**Por que bloqueia:** a frase põe o trabalhista dentro do Direito Civil. O Direito do Trabalho é outro ramo, com lei e Justiça próprias (CLT; Justiça do Trabalho). Num site de advogada, um erro de conceito na manchete da página que responde "o que faz uma advogada civil" é informação que pode "induzir a erro" (Prov. 205, art. 3º, II) e atinge a credibilidade que o site inteiro tenta construir. O Início, na pergunta frequente, define bem o Direito Civil e não comete esse erro.

**O que reescrever:** separar os dois. Direção: "O Direito Civil cuida das relações do dia a dia entre pessoas e empresas. Imóveis e plano de saúde têm páginas próprias. Aqui estão as outras áreas civis em que atuo: seguros, consumidor, contratos e indenizações, em São José (SC) e na Grande Florianópolis." O trabalhista sai da frase. Se quiser citar, é em frase separada: "O trabalhista também tem página própria."

**Atenção extra:** "plano de saúde [...] que têm páginas próprias" só é verdade se a página de saúde estiver no ar. Se o site subir sem ela, como o `04-funil.md` admite, a frase muda para não citar a página.

### B3. Imóveis e aluguel: "contrato de gaveta [...] é preciso registrar no cartório de imóveis"

**Trecho ([PERGUNTAS FREQUENTES]):** "Vale entre quem assinou, mas não transfere a propriedade. Para o imóvel ficar no nome de quem comprou, é preciso registrar no cartório de imóveis, e o caminho depende dos documentos que existem."

**Por que bloqueia:** quem lê entende que basta levar o contrato de gaveta ao cartório de imóveis. Em regra, não basta:
- a escritura pública "é essencial à validade dos negócios jurídicos que visem à [...] transferência [...] de direitos reais sobre imóveis de valor superior a trinta vezes o maior salário mínimo" (Código Civil, art. 108);
- o que se registra é o "título translativo" (art. 1.245), em geral a escritura;
- quando a escritura não sai, há outros caminhos, como a adjudicação compulsória, que hoje também pode ser feita em cartório (Lei 6.015, art. 216-B), e a usucapião (art. 216-A).

É informação jurídica imprecisa numa pergunta que o público faz de verdade ("contrato de gaveta tem validade", dossiê cível 1.3). O resto da resposta está certo.

**O que reescrever:** direção: "Vale entre quem assinou, mas não transfere a propriedade. O imóvel só passa para o nome de quem comprou com o registro no cartório de imóveis, em geral de uma escritura pública. Quando não dá para fazer a escritura, existem outros caminhos, que dependem dos documentos e da situação."

O cartão 2 da mesma página ("o caminho pode ser a escritura, a regularização no cartório ou a usucapião") já está correto e combina com essa resposta.

### B4. Política de privacidade: encarregado e direitos do titular

**B4.1. Encarregado.**
- **O que a lei diz:** "O controlador deverá indicar encarregado", e "a identidade e as informações de contato do encarregado deverão ser divulgadas publicamente [...] preferencialmente no sítio eletrônico do controlador" (LGPD, art. 41, caput e §1º).
- **A dispensa existe, mas talvez não para ela.** A Res. CD/ANPD 2/2022 dispensa os agentes de pequeno porte (art. 11), e pessoa natural que trata dados como controladora entra na definição (art. 2º, I). Mas o art. 3º, I, exclui da dispensa quem faz "tratamento de alto risco". Pelo art. 4º, alto risco é atender ao mesmo tempo a um critério geral e a um específico:
  - **Critério específico:** "utilização de dados pessoais sensíveis" (art. 4º, II, "d"). Ela recebe documentos de saúde, então esse critério ela atende.
  - **Critério geral:** "tratamento de dados pessoais que possa afetar significativamente interesses e direitos fundamentais", o que inclui situações que possam "ocasionar danos materiais ou morais aos titulares, tais como discriminação" (art. 4º, I, "b", e §2º). Documentos de saúde e de litígio vazados podem causar exatamente isso. É leitura minha, SUPOSIÇÃO, mas plausível.
- **Por que bloqueia:** a Política não indica encarregado e não afirma a dispensa. Se a dispensa não vale, a página publicada descumpre o art. 41, §1º.
- **Solução simples:** ela se indica como encarregada. Isso cumpre a lei nos dois cenários, e a própria Resolução trata a indicação como boa prática (art. 11, §2º). No item 1: "Encarregada pelo tratamento de dados pessoais: Jhuliana Blasius Domingos, contato@jhulianadomingos.adv.br." Não conferi a Res. CD/ANPD 18/2024, que regula o encarregado. Se o Rafael quiser certeza sobre uma pessoa natural se indicar como encarregada de si mesma, essa é a norma a ler.

**B4.2. Direitos do titular incompletos e parafraseados de forma errada.** O item 8 diz que os direitos "estão no art. 18 da LGPD", mas lista cinco dos nove. A LGPD exige "menção explícita aos direitos contidos no art. 18" (art. 9º, VII).
- **Falta a portabilidade** (art. 18, V).
- **Falta a oposição** a tratamento sem consentimento quando houver descumprimento da lei (art. 18, §2º).
- **"Eliminação dos dados, quando não houver obrigação legal de guardá-los"** não é o que o inciso VI diz. Ele garante a eliminação dos dados "tratados com o consentimento do titular, exceto nas hipóteses previstas no art. 16". Como a Política não usa consentimento como base (salvo, talvez, cookies), o mais correto é tirar esse item ou escrevê-lo como na lei.
- **"Anonimização, bloqueio ou eliminação"** está sem a terceira hipótese: "tratados em desconformidade com o disposto nesta Lei" (art. 18, IV).
- **Os incisos VIII e IX** (informação sobre não consentir e revogação do consentimento) só entram se houver cookie com consentimento. Decidir junto com o item 9.

**B4.3. Campos abertos.** A própria Política se marca em vermelho enquanto tiver `[A PREENCHER]`. Confirmo: ferramenta de estatística e cookies, provedor de e-mail, armazenamento, servidores fora do Brasil e data. Não publicar com nenhum desses abertos.

O resto da Política está correto. Ver os avisos A12 a A15.

---

## Bloqueios de publicação por pendência (não são erro de texto)

O texto está certo, mas a página não sobe enquanto o campo estiver aberto.

- **Sobre:** "UNIVALI [CONFIRMAR curso, campus e ano]" e "Especialista em Direito Imobiliário, [A PREENCHER: instituição e ano]". O título só é publicado com o certificado conferido (Prov. 205, art. 3º, III; art. 4º, §1º: títulos "verdadeiros e comprováveis quando solicitados pela Ordem"). Se a instituição não chegar a tempo, a linha sai e a página sobe sem ela.
- **Sobre:** link do Cadastro Nacional dos Advogados. O endereço `https://cna.oab.org.br/` abre a consulta pública (conferido). O marcador `[CONFERIR]` pode sair. A inscrição em si eu não consultei.
- **Contato:** o marcador `[CONFERIR em fonte oficial...]` sobre Defensoria e Juizado. Conferi e deixo os dados no aviso A11.
- **Política:** B4.3.
- **Rodapé:** "© [ano]". Será 2027.

---

## Avisos, página a página

### Comum (`_comum.md`)

**A1. A regra "liminar" × "24 horas úteis" está cumprida no texto publicado.** Procurei "liminar" em todas as páginas. Só aparece nas notas internas da página de saúde ("Decisão: sem 'liminar' nesta página"), incluindo o texto alternativo da seção. **Risco de montagem:** quem passar o arquivo para HTML pode copiar o texto alternativo. Recomendo apagar do `plano-de-saude-e-direito-medico.md` o parágrafo "Texto da seção, se entrar" ou marcá-lo em linha própria com "NÃO PUBLICAR".

**A2. Repetição do mesmo bloco em todas as páginas (marca de texto de IA).** Em cada página de área, "Eu retorno em até 24 horas úteis, de segunda a sexta" aparece três vezes: em "Como funciona o atendimento", na chamada final e no rodapé. "Atendimento online ou presencial em Campinas, São José (SC), com hora marcada" aparece no topo, em "Como funciona" e no rodapé. E "Você fala direto comigo, e eu explico cada etapa" abre quatro páginas do mesmo jeito. Lido no celular, rolando, parece texto montado por molde.
- **O que fazer:** em cada página, o prazo fica em um bloco do corpo e no rodapé. A chamada final pode trazer só a ação ("Conte em poucas linhas o que aconteceu."). Nas páginas de área, variar a segunda frase do topo ou tirá-la, porque o Início e o Sobre já a trazem.

### Início (`inicio.md`)

**A3. "A consulta é cobrada? Sim. É um atendimento profissional. Eu informo o valor pelo WhatsApp, antes de agendar." Resposta ao laranja do `04-funil.md`.**
- **Conformidade:** verde. Dizer que a consulta é cobrada não é referência a valor nem gratuidade "como forma de captação" (Prov. 205, art. 3º, I). Na verdade afasta a ideia de gratuidade.
- **Coerência:** a segunda frase contraria a decisão do briefing (Bloco 3 e decisões de 02/12): o valor "só é dito em conversa privada, a pedido". "Eu informo o valor antes de agendar" vira compromisso de mandar o valor a todos, sem pedido.
- **O que reescrever:** "Sim. É um atendimento profissional. O valor é informado em conversa privada, para quem perguntar."

**A4. "Quem responde as mensagens? Sou eu. Quem lê e responde a sua mensagem é a própria advogada."** A segunda frase repete a primeira. Também falta a crase: "responde às mensagens" (regência de "responder" no sentido de dar resposta). Direção: "Quem responde às mensagens? Sou eu, a própria advogada."

**A5. "Eu mesma atendo cada caso, do primeiro contato ao fim do trabalho."** Está correta enquanto ela atuar em todos os casos, inclusive nos de previdenciário e criminal feitos com o parceiro. Nesses, o cliente também tem outro advogado na procuração, o que não torna a frase falsa. Fica registrado como condição, igual à do "também atendo".

### Imóveis e aluguel (`imoveis-e-aluguel.md`)

- **B3** (bloqueio acima).
- **A6a. "O que levar para a consulta" e "Depois de agendar, você envia os documentos por e-mail."** O título manda levar; o fim do bloco manda enviar antes; e a consulta pode ser online. Direção: título "O que separar para a consulta" e primeira linha "Separe o que tiver. Depois de agendar, você envia por e-mail, e na consulta eu digo se falta alguma coisa."
- **A6b. "São os pontos em que os modelos prontos costumam ser genéricos, e a revisão antes de assinar serve para ajustá-los à sua situação."** "Ajustá-los" pode ser os pontos ou os modelos. Direção: "Modelos prontos costumam tratar esses pontos de forma genérica. A revisão antes de assinar serve para ajustar o contrato à sua situação."
- **Conferido e passa:** usucapião em cartório "em algumas situações" (Lei 6.015, art. 216-A); despejo sem prazo prometido; família e sucessões só como encaminhamento; "advogada imobiliária" no título SEO, que é área e não especialidade.

### Plano de saúde e direito médico (`plano-de-saude-e-direito-medico.md`)

**Liberada com avisos.** A página trata do tema sem tomar lado entre paciente e profissional, não pede dado de saúde no primeiro contato, não tem caso, "erro médico", "especialista" nem imagem sensível. "Liminar" não aparece no texto publicado (ver A1).

**A6. "A resposta da operadora. Se for negativa, peça por escrito, com o motivo."** Pelo FAQ oficial da ANS, a RN 623/2024, art. 14, obriga a operadora a "reduzir a termo e entrega[r] ao solicitante" a negativa. A orientação da página é segura, mas soa como se a pessoa dependesse de pedir.
- **Direção:** "A resposta da operadora. A negativa deve ser dada por escrito, com o motivo. Se não vier assim, peça."
- **No [CONFERIR] da página:** a confirmação está no FAQ oficial, e o texto da RN não foi lido. Para publicar a frase como acima, basta o FAQ. Não citar o número da RN nem prazo na página.
- **A linha de reserva do Registro** ("guarde a resposta como veio") não é necessária.

**A7. "A operadora tem ouvidoria, e a ANS recebe reclamações pelos canais oficiais dela."** "Dela" pode ser da operadora ou da ANS. Direção: "A operadora tem ouvidoria. A ANS também recebe reclamações, pelos canais oficiais da agência." Informar o canal administrativo é informação, não incitação ao litígio (Prov. 205, art. 3º, §1º), desde que fique assim, sem "reclame já".

**A8. Prontuário e responsabilidade.** "O paciente tem direito de acesso ao próprio prontuário" confere (CEM, art. 88). "Familiares podem pedir em situações específicas" deve continuar vago (não conferi a regra do CFM para familiares). "Hospitais, clínicas, profissionais e operadoras têm regras de responsabilidade diferentes" está correto em linhas gerais. Não reconferi o CDC, art. 14, §4º, que é o fundamento, mas a frase não o cita.

**Decisões dela que mudam a página, já bem marcadas:** frase dos dois lados; e a página só entra no menu e no Início quando estiver aprovada.

### Trabalhista (`trabalhista.md`)

**A9a. Bloco [PARA QUEM] sem a marcação de condicional no texto.** A frase "Atendo trabalhadores e empresas." está solta no arquivo, com a condição só numa nota em itálico. Nas outras páginas o condicional vem entre colchetes ("[SE A JHULIANA APROVAR...]"). Uniformizar, para a frase não ir ao HTML por engano.

**A9b. Neutralidade da pergunta "Posso procurar uma advogada enquanto ainda estou no emprego?"** A pergunta é do trabalhador e, com a resposta sobre sigilo, pode ser lida como "consulte sem o patrão saber". Não é vedada e não incita litígio. Mas a página promete servir aos dois lados, e as duas outras perguntas são neutras. Se ela não aprovar dizer "atendo trabalhadores e empresas", a página fica com uma pergunta de um lado só. Direção: trocar por uma pergunta que sirva aos dois, como "Empresa e trabalhador podem fazer acordo antes de um processo?" (é tema que ela pode responder em geral), ou manter e equilibrar com uma pergunta típica da empresa.

**Conferido e passa:** 90 dias e uma prorrogação (CLT, arts. 445, parágrafo único, e 451); dez dias para a rescisão (art. 477, §6º); consequências da ausência para os dois lados (art. 844); nenhum "seu patrão" ou "seu funcionário".

### Outras áreas civis (`outras-areas-civis.md`)

- **B2** (bloqueio acima).

**A9. Juizado: falta dizer que para recorrer é preciso advogado.** "Até 20 salários mínimos, a pessoa pode entrar sem advogado" está certo (Lei 9.099, art. 9º). Mas, sem a outra metade, a pessoa pode achar que vai do começo ao fim sozinha. "No recurso, as partes serão obrigatoriamente representadas por advogado" (art. 41, §2º). Direção: acrescentar "Para recorrer da sentença, é preciso advogado em qualquer valor." O marcador `[CONFERIR... Lei 9.099...]` pode sair. O "Procon de São José (SC)" do marcador não aparece no texto, que fala do Procon em geral. Não conferi o Procon municipal, e não é preciso para o texto como está.

**A10. "Advogada. Faz diferença quando o valor é maior, quando há contrato ou prova mais complexos, ou quando você quer entender os caminhos antes de decidir."** Resposta ao laranja do `copywriter`: "faz diferença" é oração persuasiva sobre o próprio serviço (Prov. 205, art. 3º, IV), na única frase do bloco que fala da advogada. As outras duas (Procon e Juizado) são descritivas. Direção, no mesmo tom das outras: "**Advogada.** É obrigatória no Juizado acima de 20 salários mínimos, no recurso e na Justiça comum. Também orienta antes de uma decisão, quando há contrato ou prova mais complexos."

**A10b. As linhas em itálico com voz de cliente.** "*Bateram no meu carro e não querem pagar. Qual advogado cuida de indenização?*" e "*Pagou a dívida e o nome continua sujo?*". A nota interna diz que são buscas do público, mas no site não há essa nota. Em primeira pessoa, a primeira lê como relato de alguém, perto de caso concreto (Prov. 205, art. 6º). A segunda é pergunta ao leitor sobre a situação dele seguida de botão, o formato que a cartilha do CFOAB (item 04) mostra como vedado ("FOI LESADO, POSSO LHE AJUDAR"). Laranja, não vermelho. Direção: títulos informativos em 3ª pessoa: "Batida de carro em que o outro motorista não quer pagar" e "Nome negativado depois de a dívida ser paga". O mesmo vale, em grau menor, para os subtítulos em itálico da página de Imóveis ("Inquilino não paga o aluguel. E agora?"). Esses já estão no `05-voz.md` como modelo certo, e ficam.

**"Na resposta, eu digo se é um assunto em que atuo."** Resposta ao laranja: dizer se é área dela não é analisar o caso nem orientação gratuita. Verde.

**Seguros:** neutro, como decidido. Verde.

### Sobre (`sobre.md`)

**A10c. "Respondo as mensagens em até 24 horas úteis".** Crase: "Respondo às mensagens".

**A10d. "Quer conversar sobre o seu caso?" (chamada final).** É convite a tratar do caso, a um passo de "fale comigo sobre seu problema". Nas outras páginas a chamada é "Conte em poucas linhas o que aconteceu", mais neutra. Direção: "Para falar comigo" ou repetir a fórmula das outras páginas.

**A10e. "Você fala direto comigo" logo depois de "Quem me procura fala comigo do primeiro contato ao fim do trabalho".** A mesma ideia em duas frases seguidas, de blocos diferentes. Tirar uma.

**Conferido e passa:** fatos na ordem e com fonte; "desde agosto de 2011" sustenta "mais de 15 anos" na publicação em janeiro de 2027 (15 anos e 5 meses); "Hoje atendo por conta própria" sem motivo nem contraste; o título de especialista só na formação, em linha própria; o sobretítulo sem o nome não é problema, porque o nome está no título da página e no rodapé.

### Contato (`contato.md`)

**A11. Defensoria e Juizado: os contatos oficiais conferidos.** A página não publica contato. Diz "me diga na mensagem, e eu passo o contato oficial". Conferi para ela ter em mãos, e recomendo uma mudança.

- **Defensoria Pública de SC, Núcleo Regional de São José.** Rua Domingos André Zanini, 277, sala 1216, Barreiros, São José (SC). E-mail saojose@defensoria.sc.gov.br. Atendimento externo de segunda a sexta, das 13h às 18h. FATO (portal do Governo de SC, sc.gov.br, lido em 02/12/2026). O telefone (48) 3665-6711 aparece só num diretório comercial (brasillocais.com). É PISTA e não deve ser passado sem conferir. O site da Defensoria bloqueou a leitura.
- **Juizado Especial Cível da Comarca de São José.** A "Secretaria de Atendimento dos Juizados Especiais Cíveis" fica na Rua Domingos André Zanini, 380, sala 101, Barreiros, no Fórum. O telefone de atendimento e informações da comarca é (48) 3287-5316, e o da "Secretaria da Tramitação Remota dos Juizados Especiais Cíveis" é (48) 3287-5412. FATO (TJSC, páginas da comarca e de contatos de São José, lidas em 02/12/2026).
- **Recomendação:** em vez de pedir que a pessoa diga na mensagem que não pode pagar (o que a faz expor a situação financeira no WhatsApp e cria trabalho para a Jhuliana), a página pode ter dois links para as páginas oficiais: a do núcleo da Defensoria no sc.gov.br e a da comarca no tjsc.jus.br. Links, não telefones, porque telefone muda e ela não acompanha. Direção: "A Defensoria Pública e, em alguns casos, o Juizado Especial podem atender. Os contatos oficiais estão em: [Defensoria Pública de SC, Núcleo de São José] e [Juizado Especial Cível, Comarca de São José]."

**A11b. "O contato é pelo WhatsApp."** A mesma página dá o e-mail logo abaixo, e a Política usa o e-mail para assuntos de dados. Direção: "O contato é pelo WhatsApp ou pelo e-mail."

**A11c. "Os honorários são combinados antes de qualquer passo."** Verde como informação de conduta, sem valor. Ficaria mais preciso como "combinados por escrito, no contrato de honorários, antes de qualquer passo" (CED, art. 48, §1º), se for o que ela faz. Continua dependendo de ela confirmar `[A PREENCHER]`, como a peça já diz.

### Política de privacidade (`politica-de-privacidade.md`)

- **B4** (bloqueio acima).

**A12. "Cumprimento de obrigação legal [...]: por exemplo, a guarda de documentos exigida da advocacia."** Não achei nem conheço norma que obrigue a advogada a guardar os documentos do cliente por prazo certo. O CED fala em devolver documentos ao fim da causa. Há obrigação de guardar os registros fiscais dos honorários recebidos, mas isso não está conferido aqui. Direção: tirar o exemplo ou trocar por "por exemplo, obrigações fiscais sobre os honorários recebidos", depois de conferido com o contador dela.

**A13. Transferência internacional.** "Algumas dessas ferramentas podem guardar dados em servidores fora do Brasil" está vago demais para o WhatsApp, que é da Meta e trata dados fora do país. Quando as ferramentas forem fechadas, dizer quais, sem "podem". Não conferi o art. 33 da LGPD nesta revisão. É o artigo que trata da transferência e deve ser lido por quem fechar o texto.

**A14. O que acontece se alguém mandar documento de saúde pelo WhatsApp mesmo assim.** A Política diz que esses documentos "não são enviados pelo WhatsApp", mas alguém vai enviar. A Política não pode descrever uma operação que não existe (`04-funil.md`, etapa 4). Direção, se for o que ela fizer: "Se chegarem por lá, eu transfiro para o arquivo do caso e apago da conversa."

**A15. Quem acessa o e-mail.** Documentos de saúde e de processo chegam em contato@jhulianadomingos.adv.br. Se o Rafael configurar a caixa e mantiver acesso, um terceiro passa a ter acesso a dado sensível e a material coberto por sigilo profissional. Recomendo que, depois de configurada, só ela tenha a senha, e que a Política diga isso numa linha: "Só eu tenho acesso a esse e-mail." O art. 9º, VI, da LGPD pede informar as "responsabilidades dos agentes que realizarão o tratamento". Uma linha dizendo que ela é a controladora e que as ferramentas do item 6 tratam os dados por conta dela resolve.

**A15b. Estatística com cookies e "interesse legítimo".** Pode estar correto, mas depende da ferramenta. Se a Full Funnel ou o Rafael instalarem ferramenta de terceiros com cookies não essenciais, pode ser preciso aviso de cookies com consentimento. O Guia de Cookies da ANPD não foi lido nesta revisão (PISTA). Decidir junto com o item 9.

**Conferido e passa:** identificação da controladora; canal de contato; finalidades; bases legais citadas, que batem com o Planalto (art. 7º, II, V, VI e IX; art. 11, II, "a" e "d"); prazo de guarda conforme a decisão do Rafael; ANPD como destino de reclamação (art. 18, §1º); "não incluo seu contato em listas de transmissão", coerente com o Anexo Único do Prov. 205 (mala direta).

### Google e WhatsApp (`google-servicos.md`)

**Liberado com avisos.**

**A16. "Audiência trabalhista: Preparação e acompanhamento em audiência na Justiça do Trabalho."** Tem 64 caracteres, e o arquivo diz que as descrições têm entre 90 e 200. Não é erro de conformidade, só de informação. Se ela quiser, acrescentar "Online ou presencial em São José (SC)."

**A17. Resposta ao laranja do pedido de avaliação ("Se escrever, não precisa contar nada do seu caso").** Verde. Não orienta o conteúdo nem sugere avaliação positiva. Só protege o sigilo e o dado da própria pessoa. A regra de pedir a todos e sem contrapartida está certa. A política de avaliações do Google continua PISTA, como o arquivo diz.

**Conferido e passa:** serviços sem preço, "especialista", resultado ou categoria de seguros; previdenciário e criminal fora dos serviços; confirmações com nome e OAB; endereço só depois do agendamento; lista de saúde sem laudo no WhatsApp; respostas a avaliações sem detalhe de caso (CED, art. 35); modelos proibidos de ir para saudação, catálogo, Status, listas e descrição.

---

## Conferido

### 1. Contagem de caracteres (Python, no terminal)

Extraí cada título e meta direto dos arquivos. Todos estão em NFC, então letra acentuada conta como um caractere. A contagem em UTF-16 deu o mesmo número.

| Página | Título SEO | Meta descrição |
|---|---|---|
| Início | 51 (decl. 51) | 148 (decl. 148) |
| Imóveis e aluguel | 57 (57) | 144 (144) |
| Plano de saúde | 59 (59) | 134 (134) |
| Trabalhista | 57 (57) | 131 (131) |
| Outras áreas civis | 48 (48) | 114 (114) |
| Sobre | 50 (50) | 129 (129) |
| Contato | 49 (49) | 126 (126) |
| Política | 51 (51) | 120 (120) |

Limites: título até 60, meta até 155. **Todos passam.** O título de saúde tem margem de 1. Se ganhar um caractere, o título do funil ("Advogada: plano de saúde e direito médico, São José (SC)") tem 56. O título reserva de Outras áreas, caso seguros saia ("Consumidor, contratos e indenizações em São José (SC)"), tem 53.

Descrições de serviço do Google, para referência: de 64 a 168 caracteres; nomes de 9 a 44.

### 2. Conformidade OAB, página por página

| Ponto | Início | Imóveis | Saúde | Trabalhista | Outras | Sobre | Contato | Política | Google |
|---|---|---|---|---|---|---|---|---|---|
| Nome + OAB | sim | sim | sim | sim | sim | sim | sim | sim | sim |
| Promessa de resultado | não | não | não | não | não | não | não | não | não |
| Valor, gratuidade, pagamento | A3 | não | não | não | não | não | não | não | não |
| "Especialista" | não | não | não | não | não | só formação | não | não | não |
| Caso concreto | não | não | não | não | A10b | não | não | não | não |
| Chamada de captação | B1 | B1 | B1 | B1 | B1, A10 | B1, A10d | B1 | — | não |
| Estrutura física, "escritório" | não | não | não | não | não | não | não | não | não |
| Autoengrandecimento ou comparação | não | não | não | não | A10 | não | não | não | não |
| "Liminar" + "24 horas úteis" | não | não | não (A1) | não | não | não | não | não | não |
| Neutralidade dos dois lados | — | — | sim | A9b | sim (seguros) | sim | — | — | sim |

Notas:
- **"Também atendo previdenciário e criminal":** aparece no Início, em Outras áreas e no Sobre, sem citar o parceiro, sem página e sem serviço no Google. Está conforme, com a condição já registrada de ela atuar em cada caso.
- **Família e sucessões:** só como "não atuo", com encaminhamento. Conforme.
- **"Campinas, São José (SC), com hora marcada":** informa onde ela atende, sem descrever o espaço. Não é "estrutura física" (Prov. 205, art. 6º).
- **"Advogada civil", "advogada imobiliária", "advogada trabalhista":** área de atuação, não especialidade (CED, art. 44, §1º).

### 3. Coerência entre páginas e com o briefing

- E-mail, canal de documentos, saúde fora do WhatsApp, as dez cidades, seguros neutro só em Outras áreas e o prazo de guarda batem com as decisões de 02/12/2026.
- Nenhum valor em nenhuma peça, nem nos modelos de WhatsApp. Coerente.
- Página de saúde condicionada no menu, no Início e no Sobre. A exceção é a frase de Outras áreas (B2, atenção extra).
- O `04-funil.md` ainda usa "Agendar consulta" e o e-mail `[A PREENCHER]` no rodapé. Precisa ser atualizado pela conversa principal (B1).

### 4. Invenção

Nenhum depoimento, número, caso, avaliação ou citação sem origem. As palavras do público vêm dos dossiês. A única prova numérica é "mais de 15 anos", sustentada pela inscrição de agosto de 2011.

### 5. Texto

- **Acentuação e concordância:** corretas nos textos públicos. Faltam duas crases ("responde às mensagens", "Respondo às mensagens", A4 e A10c).
- **Referentes ambíguos:** "ajustá-los" (A6b) e "canais oficiais dela" (A7).
- **Marcas de texto de IA:** a principal é a repetição de blocos iguais entre páginas e dentro da mesma página (A2). Há também redundância em frases seguidas (A4, A10e). Não achei transições mecânicas nem adjetivos empilhados.

### 6. O que não foi possível checar

- O texto da RN ANS 623/2024. Usei o FAQ oficial da ANS.
- A Res. CD/ANPD 18/2024 e eventuais alterações da Res. 2/2022.
- O Guia de Cookies da ANPD e o art. 33 da LGPD.
- O telefone da Defensoria em São José: o site oficial bloqueou a leitura.
- O Procon municipal de São José (o texto não depende dele).
- A inscrição 31.877 no CNA (a consulta pede interação).
- O limite de caracteres das descrições de serviço no painel do Google.
- Forma: o HTML ainda não existe. Legibilidade no celular e contraste ficam para a revisão da página montada. O contraste marrom sobre off-white (16,5:1) foi conferido no primeiro parecer. O cobre segue sem código.

---

## O que reescrever, em ordem

1. **B1, todas as páginas e `_comum.md`:** botão "Enviar mensagem pelo WhatsApp" em todo o site; mensagem do Início "Olá! Vim pelo site, pela página inicial."
2. **B2, Outras áreas civis:** tirar o trabalhista da frase sobre Direito Civil; condicionar a menção à página de saúde.
3. **B3, Imóveis:** resposta do contrato de gaveta com escritura e outros caminhos.
4. **B4, Política:** indicar a Jhuliana como encarregada; completar o art. 18 (portabilidade, oposição, "desconformidade") e corrigir o item da eliminação; fechar os campos abertos com o Rafael.
5. **Avisos de conformidade:** A3 (valor "a quem perguntar"), A10 ("faz diferença"), A10b (itálicos em 1ª pessoa), A9b (pergunta trabalhista), A10d (chamada do Sobre), A11 (Defensoria e Juizado por link oficial).
6. **Avisos de fato:** A6 (negativa por escrito), A7, A9 (recurso no Juizado), A12 (guarda de documentos), A13 a A15 (Política).
7. **Avisos de texto e montagem:** A1 (apagar o texto alternativo de liminar), A2 (repetição), A4, A6a, A6b, A9a, A10c, A10e, A11b, A16.

---

## Resumo para a conversa principal

1. **Entrega:** parecer em `projetos/jhuliana-domingos/revisoes/2026-12-02-site-textos.md`. Veredito: bloqueado em quatro pontos, liberado com avisos no resto. A página de saúde, a mais sensível, está liberada com avisos.
2. **Decisões principais:**
   - **Botão:** "Enviar mensagem pelo WhatsApp" em todo o site. "Agendar consulta" pede a contratação (Prov. 205, art. 3º, §1º, e art. 2º, VIII) e promete um agendamento que o botão não faz.
   - **Fatos jurídicos conferidos no texto oficial:** CLT, arts. 445, 451, 477 e 844, certos; Lei 9.099, arts. 3º e 9º, certos (falta o art. 41, §2º, recurso com advogado); Lei 6.015, art. 216-A, certo; Código Civil, art. 1.245, certo, mas a resposta do contrato de gaveta erra ao sugerir que ele se registra (art. 108). RN 623: o FAQ oficial da ANS confirma o dever de dar a negativa por escrito (art. 14). Prontuário: CEM, art. 88, confere.
   - **Erro de conceito:** trabalhista apresentado como Direito Civil em Outras áreas.
   - **LGPD:** a dispensa de encarregado da Res. ANPD 2/2022 pode não valer para quem trata dado de saúde (art. 3º, I, e art. 4º). A saída mais simples é ela se indicar como encarregada. O art. 18 está incompleto na Política.
   - **Contatos oficiais conferidos:** Defensoria, Núcleo de São José, Rua Domingos André Zanini, 277, sala 1216, saojose@defensoria.sc.gov.br, de segunda a sexta, das 13h às 18h. Juizado Especial Cível, Rua Domingos André Zanini, 380, sala 101, telefone (48) 3287-5316. Recomendo publicar só os links oficiais.
   - **Contagens:** os 16 títulos e metas passam, e todas as contagens à mão bateram com o Python.
3. **Pendências e o que dependem delas:**
   - **Jhuliana:**
     - instituição e ano da especialização, e a confirmação da UNIVALI. Sem isso, a página Sobre sobe sem essas linhas;
     - frase dos dois lados em saúde e trabalhista. Muda duas páginas e um serviço do Google;
     - se usa contrato de honorários escrito. Sustenta uma frase do Contato;
     - se aceita ser a encarregada de dados. Destrava a Política.
   - **Rafael:** ferramentas da Política (estatística, cookies, provedor de e-mail, armazenamento, servidores fora do país). Sem elas, a Política não sobe. Ele também deixa a caixa de e-mail só com acesso dela (A15).
   - **Conversa principal:** atualizar o `04-funil.md` e o link de agendamento do Google para o botão novo.
4. **Fase seguinte:** o `copywriter` aplica os quatro bloqueios e os avisos. É revisão pontual, sem reescrever páginas. Depois, a Jhuliana aprova os textos, e o HTML pode ser montado. A página montada volta ao `revisor` para a checagem de forma no celular e de contraste. A Política só sobe depois que o Rafael fechar as ferramentas.

---

## Fontes

- Provimento 205/2021: https://www.oab.org.br/leisnormas/legislacao/provimentos/205-2021
- CLT: https://www.planalto.gov.br/ccivil_03/decreto-lei/del5452.htm
- Lei 9.099/1995: https://www.planalto.gov.br/ccivil_03/leis/l9099.htm
- Lei 6.015/1973: https://www.planalto.gov.br/ccivil_03/leis/l6015compilada.htm
- Código Civil: https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm
- LGPD: https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm
- Res. CD/ANPD 2/2022 (cópia do DOU no gov.br): https://www.gov.br/palmares/pt-br/midias/arquivos-menu-acesso-a-informacao/legislacao/resolucao-cd-anpd-n2-2022.pdf
- FAQ RN 623, ANS (17/09/2025): https://www.gov.br/ans/pt-br/arquivos/assuntos/espaco-da-operadora-de-plano-de-saude/atendimento-ao-beneficiario/FAQ_RN_623__17.09.25.pdf/@@download/file
- Código de Ética Médica, CFM: https://portal.cfm.org.br/images/PDF/cem2019.pdf
- Defensoria, Núcleo Regional de São José (portal SC): https://www.sc.gov.br/unidades-prestadoras/nucleo-regional-de-sao-jose-1899
- TJSC, contatos de São José: https://www.tjsc.jus.br/contatos/sao-jose
- TJSC, Comarca de São José: https://www.tjsc.jus.br/comarcas/sao-jose
- Cadastro Nacional dos Advogados: https://cna.oab.org.br/
