# Textos comuns do site jhulianadomingos.adv.br

Versão 2 · 02/12/2026 · @copywriter
**O que mudou da versão 1 (parecer `revisoes/2026-12-02-site-textos.md`):** B1, botão principal fixado em "Enviar mensagem pelo WhatsApp" e alternativa apagada; A2, regra de no máximo duas ocorrências do prazo de retorno por página de área (o rodapé conta como uma); rodapé com o ano 2027.

Uso: blocos que se repetem em todas as páginas. Cada página aponta para cá com [MENU], [RODAPÉ] e [BOTÃO FLUTUANTE]. Nada daqui é publicado antes da saída do escritório (Dia D, janeiro de 2027).

Base: `00-briefing.md` (com as decisões de 02/12/2026), `04-funil.md` seção 4.1, `05-voz.md` v2, `02-avatar.md` v2.1 e os dois pareceres em `revisoes/`.

---

## Regras que valem para todas as páginas (para quem montar o HTML)

- **Identificação:** "Jhuliana Domingos, advogada, OAB/SC 31.877" aparece no topo (sobretítulo do [HERO]) e no rodapé de todas as páginas (CED, art. 44).
- **Cidade:** sempre "São José (SC)" ou "Grande Florianópolis". Nunca "São José" sozinho, nem em lista de cidades.
- **Palavra da área:** "advogada civil". "Cível" só na frase "mais de 15 anos de advocacia na área cível".
- **Um botão só por página:** o de WhatsApp, sempre com o mesmo texto ("Enviar mensagem pelo WhatsApp") e a mesma cor. Links internos são navegação. Nunca "Agendar consulta" (Prov. 205, art. 3º, §1º, e art. 2º, VIII; parecer B1).
- **Prazo de retorno ("em até 24 horas úteis"):** no máximo duas vezes por página de área, contando o rodapé como uma. A chamada final traz só a ação (parecer A2).
- **Marcador do número:** `WHATSAPP_NUMERO`. Link no formato `https://wa.me/WHATSAPP_NUMERO?text=` seguido da mensagem da página, codificada para URL.
- **Documentos do caso:** vão por e-mail (contato@jhulianadomingos.adv.br), só depois do agendamento. Documentos de saúde nunca pelo WhatsApp (Rafael, 02/12/2026).
- **Seguros:** só dentro de Outras áreas civis, em texto neutro, sem página nem categoria própria (Rafael, 02/12/2026).
- **"Liminar" e "24 horas úteis" nunca na mesma página.** Como o rodapé traz "24 horas úteis", a palavra "liminar" não aparece em nenhuma página do site (ver nota na página de saúde).
- **Fora de todas as páginas:** valor, "grátis", "acessível", forma de pagamento, "especialista" (exceto a linha de formação no Sobre), "a melhor", resultado, caso concreto, "meu escritório", avaliações reproduzidas, número de avaliações, foto de hospital, jaleco, paciente, martelo ou balança.

---

## [MENU]

Logo (imagem "Jhuliana Domingos Advocacia", leva ao Início)

Itens, nesta ordem:
- Início
- Imóveis e aluguel
- Plano de saúde *(só entra no menu quando a página estiver no ar)*
- Trabalhista
- Outras áreas civis
- Sobre
- Contato

Botão do cabeçalho: **WhatsApp**
Mensagem pré-preenchida: a mesma da página em que a pessoa está.

No celular: menu recolhido em "Menu"; o botão "WhatsApp" fica visível ao lado do logo.

---

## [BOTÃO FLUTUANTE] (opcional, canto inferior direito no celular)

Texto acessível do ícone: **Enviar mensagem pelo WhatsApp**
Mensagem pré-preenchida: a mesma da página.

Se o cabeçalho já mostra o botão no celular, o flutuante pode ficar de fora. Os dois juntos não competem, porque levam ao mesmo lugar.

---

## [BOTÃO PRINCIPAL] (usado em todas as páginas)

Texto do botão: **Enviar mensagem pelo WhatsApp**

O mesmo texto em todo o site: no botão principal e no flutuante. O cabeçalho fica "WhatsApp", por espaço.

---

## [LINHAS FIXAS DE ESCOPO]

Usadas no Início, em Outras áreas civis e no Sobre:

> Também atendo previdenciário e criminal.

> Não atuo em família e sucessões; nesses casos, indico colegas da área.

Condição da primeira linha: só vale enquanto ela for constituída e atuar em cada caso de previdenciário e criminal. Se passar a só encaminhar, a linha vira "Em previdenciário e criminal, indico colegas da área." (parecer de 02/12/2026, A4).

---

## [RODAPÉ]

Logo pequeno (imagem)

**Jhuliana Domingos, advogada · OAB/SC 31.877**
Advogada civil em São José (SC) e na Grande Florianópolis.

Atendimento online, por videochamada, ou presencial em Campinas, São José (SC), com hora marcada.
De segunda a sexta, com retorno em até 24 horas úteis.

WhatsApp: [botão ou número, marcador `WHATSAPP_NUMERO`]
E-mail: contato@jhulianadomingos.adv.br

Links: Início · Sobre · Contato · Política de privacidade

As informações deste site são de caráter informativo e não substituem a análise de cada caso.

© 2027 Jhuliana Domingos Advocacia

---

## [DADOS ESTRUTURADOS] (para o bloco JSON-LD da página inicial)

Texto dos campos, sem rua, coerente com o endereço oculto no Google:
- Tipo: `LegalService`
- Nome: Jhuliana Domingos Advocacia
- Site: https://jhulianadomingos.adv.br
- Telefone: `WHATSAPP_NUMERO`
- Localidade: São José, SC, Brasil
- Área atendida: São José, Florianópolis, Palhoça, Biguaçu, Santo Amaro da Imperatriz, Governador Celso Ramos, Antônio Carlos, São Pedro de Alcântara, Águas Mornas e Tijucas (todas em SC; lista do `04-funil.md`, confirmada pelo Rafael em 02/12/2026)
- E-mail: contato@jhulianadomingos.adv.br
- Descrição curta: Advogada civil em São José (SC). OAB/SC 31.877. Atendimento online ou presencial com hora marcada.

Que o Google aceite JSON-LD no corpo da página é PISTA (`04-funil.md`, 4.1), não reconferida.

---

## Referências e checklist (vale para todas as páginas)

**Fichas da biblioteca usadas como referência de estrutura:** `sou-coluna.md` (primeira consulta descrita passo a passo; ressalva "quem explica é a consulta") e `alice-plano-pme.md` (prova por estrutura verificável e rodapé com registro, no lugar de depoimento). Modelei só a ordem das seções. Nenhuma frase, número ou depoimento dessas páginas foi usado. O que as fichas marcam em "Cuidado de conformidade" (eficácia em número, depoimento de resultado, avaliações com resultado) ficou fora.

**Itens do checklist de `padroes.md` que ficaram de fora em todas as páginas, e por quê:**
- **Prova numérica depois da dobra** (clientes, casos, causas): vedada (Prov. 205, art. 6º). A única prova numérica é "mais de 15 anos", com fonte (inscrição em agosto de 2011).
- **Casos concretos e prova de pessoas:** vedados, mesmo anônimos (Prov. 205, art. 6º).
- **Avaliações do Google na página:** fora até a Jhuliana decidir (briefing, Bloco 10).
- **Oferta com preço, parcela e garantia:** valor e forma de pagamento são vedados em publicidade (Prov. 205, art. 3º, I). Garantia de resultado não existe em advocacia.
- **Entregáveis em cartões:** não se aplica a serviço jurídico. Os cartões do site são de áreas e situações.
- **Sem menu de navegação:** o checklist vale para página de campanha. Este é um site institucional com oito páginas, e o menu é necessário.
- **Verificador contra golpe:** fora por decisão de 02/12/2026.

**Itens atendidos:** processo em etapas ("Como funciona o atendimento"); onde e com quem (Campinas, São José (SC), rosto e nome); WhatsApp confirmado no texto; "para quem não é" (família e sucessões); perguntas frequentes informativas; um botão repetido e sempre igual; imagem própria, sem banco de imagem; identificação no rodapé.
