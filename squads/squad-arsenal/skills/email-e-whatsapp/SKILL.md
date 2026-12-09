---
description: "E-mail, WhatsApp e Direct — canal certo, sequências de e-mail (boas-vindas, nutrição, lançamento, carrinho, diário), assunto e entregabilidade; regras do WhatsApp Business (cobrança por mensagem, janela de 24 h, modelos, opt-in, qualidade), clique para WhatsApp, venda por conversa (X1) com roteiro e follow-up, grupos e canais de lançamento, automação de Direct e lembretes contra falta"
---

# Skill: E-mail, WhatsApp e Direct — Mensagens que Vendem

```yaml
skill:
  id: email-e-whatsapp
  version: "6.0.0"
  updated: "2026-12-09"
  category: copy-e-conversao
  agents: ["copywriter", "funnel-architect", "content-strategist", "metrics-analyst", "revisor"]
```

No Brasil, boa parte das vendas de serviço, consulta e ticket médio fecha numa conversa de WhatsApp, não na página. A mensagem é peça de conversão como qualquer outra: tem perfil, nível de consciência, uma ação e passa pelo `revisor`.

---

## 1. Canal certo

| Canal | Serve melhor para | Cuidado |
|---|---|---|
| **E-mail** | Lista própria, conteúdo mais longo, nutrição, lançamento, recuperação | Entregabilidade; aberturas medidas com imprecisão |
| **WhatsApp** | Conversa, atendimento, agendamento, lembrete, carrinho, venda consultiva | Custo por mensagem, opt-in, bloqueios derrubam o número |
| **Direct do Instagram** | Entrada vinda do conteúdo (comentário com palavra-chave, resposta a Stories) | Automação dentro das regras da Meta; levar para WhatsApp ou agenda |
| **Grupo, comunidade ou canal** | Aquecimento de lançamento e evento, presença | Desgaste rápido; LGPD; denúncias |

Regra: mensagem que pode esperar 24 horas vai por e-mail; mensagem que pede resposta ou ação imediata vai por WhatsApp.

---

## 2. E-mail

### 2.1 Princípios
- **Um e-mail, uma tarefa:** entregar, contar uma história, derrubar uma objeção, pedir a compra. Uma.
- **Valor antes do pedido**, mas o pedido existe: e-mail que nunca vende ensina a lista a não comprar.
- **Texto simples parece pessoa.** Layout de newsletter parece empresa. Para venda direta, prefira texto com poucos elementos.
- **Remetente com nome de gente** quando a marca é personal (o especialista).

### 2.2 Assunto e pré-cabeçalho
- O assunto tem uma tarefa: fazer abrir sem enganar. Promessa que o corpo não cumpre queima a lista.
- Formas que funcionam: curiosidade específica ("o detalhe da receita que quase ninguém lê"), benefício direto, notícia, a pergunta literal do público, o nome de uma pessoa da história, continuação ("sobre ontem").
- O pré-cabeçalho completa o assunto (não repete, não deixa "Ver no navegador").
- Sem caixa alta, sem excesso de pontuação, sem travessão (`texto-humano`).

### 2.3 Sequências
**Boas-vindas e entrega da isca (3 a 5 e-mails, 5 a 7 dias):** entrega imediata do que foi prometido → a história de por que isso existe → a primeira vitória (um passo que ele faz hoje) → o erro comum e o mecanismo → convite ao próximo passo (oferta de entrada, agenda, aula).

**Nutrição por crença (novela):** um e-mail para cada crença-ponte da peça principal (`copywriting-resposta-direta`, 3.2), contada por uma história real. Termina na oferta.

**Lançamento:** aquecimento (o problema, a descoberta, a prova) → abertura do carrinho → objeção 1 → prova → objeção 2 → últimas 24 horas → últimas horas. Prazo verdadeiro.

**Carrinho abandonado:** 1 h depois (lembrete simples e o link), 24 h (a objeção mais comum respondida), 48 h (prova ou garantia). Desconto, se houver, só no último, e nunca como hábito.

**E-mail diário (estilo cotidiano):** um fato do dia → a lição ligada ao problema do leitor → a oferta numa linha. Funciona com especialista que tem histórias; sem histórias reais, não funciona.

**Reengajamento:** 3 e-mails para quem não abre há 60 a 90 dias; quem não reage sai da lista (melhora a entrega para o resto).

### 2.4 Entregabilidade
- **FATO:** desde fevereiro de 2024, Gmail e Yahoo exigem de quem envia em volume (no Gmail, 5.000 ou mais mensagens por dia) autenticação SPF, DKIM e DMARC, descadastro com um clique e taxa de denúncia de spam baixa ([Google, diretrizes para remetentes](https://support.google.com/a/answer/81126)). Confira com o cliente se o domínio está configurado antes de qualquer sequência.
- Lista limpa vale mais que lista grande.
- Abertura medida ficou imprecisa por causa da proteção de privacidade dos aplicativos de e-mail: julgue a sequência por clique e venda.

---

## 3. WhatsApp: regras da plataforma

**FATO** (página oficial de preços da plataforma do WhatsApp Business, atualizada em 02/12/2026, lida em 09/12/2026: [Meta](https://developers.facebook.com/docs/whatsapp/pricing)):
- Desde **1º de julho de 2025**, a cobrança é **por mensagem entregue**, conforme a **categoria** e o país do destinatário. Mensagem do cliente para a empresa não é cobrada.
- **Categorias de modelo:** marketing (promocional), utilidade (informativa ou de transação, como confirmação e lembrete) e autenticação (código). Há ainda mensagens de serviço (respostas livres) e as do agente de IA da Meta.
- **Janela de 24 horas:** abre a cada mensagem do cliente. Dentro dela, a empresa responde com mensagem livre. Fora dela, só com **modelo aprovado**.
- **Mensagens gratuitas:** dentro da janela gratuita de ponto de entrada (quando o cliente chega por anúncio de clique para o WhatsApp ou botão da página) e numa cota mensal de mensagens de serviço. Prazos e cotas mudaram em 1º de outubro de 2026: confira a página antes de orçar.
- Os valores por mensagem estão na tabela da Meta; os provedores somam a taxa deles.

**PISTA** (referência da biblioteca `marketingskills`, outubro de 2026, citando a documentação da Meta):
- Modelo que mistura utilidade e promoção é classificado como marketing; a Meta reclassifica modelos aprovados.
- O número tem nota de qualidade pelos últimos 7 dias (bloqueios e denúncias). Nota baixa reduz o limite de envio.
- Limite de contatos únicos por 24 h começa baixo (250) e sobe com verificação da empresa e boa qualidade.

**Aplicativo × plataforma:** o WhatsApp Business (aplicativo) serve a um atendimento manual pequeno. Automação, modelos, envio em volume e integração com CRM pedem a plataforma (API), direto ou por um provedor.

**Opt-in e saída:** consentimento claro, nomeando a empresa e o WhatsApp, antes de mandar marketing (LGPD). Todo modelo de marketing tem saída fácil (botão "Parar promoções"). Se a única saída for bloquear, a pessoa bloqueia, e o número perde qualidade.

---

## 4. Como escrever no WhatsApp

- Uma a três frases por balão. Mensagem longa vira "depois eu leio".
- No modelo, a marca na primeira linha (muita gente não salvou o número).
- Botões no lugar de link solto; lista para escolher horário ou opção.
- Áudio do especialista, quando ele aceita gravar, aproxima (prática comum no mercado brasileiro; meça se aumenta resposta).
- Personalização real (o nome, o que a pessoa disse) e não de fachada ("Oi, {{nome}}, tudo bem? 😊").
- Horário comercial e o horário de atendimento dito na primeira resposta.
- Valem as regras da `texto-humano`: sem "Ótima pergunta!", sem fecho redondo, sem exclamação de empolgação.

---

## 5. Clique para o WhatsApp (anúncio que abre conversa)

1. **Anúncio com motivo para conversar:** tirar uma dúvida, ver horários, receber o valor, fazer uma pergunta curta.
2. **Primeira mensagem do cliente pré-preenchida** ("Quero saber os horários da consulta online").
3. **Resposta em minutos**, com botões de qualificação.
4. **Converter ou passar para uma pessoa** enquanto a janela gratuita está aberta.
5. **Pedir o opt-in de marketing** na própria conversa, para poder voltar a falar depois.

Métrica que manda: **custo por conversa qualificada** e **conversa → agendamento ou venda** (`metricas-de-funil`), não custo por conversa iniciada.

---

## 6. Venda por conversa (X1)

O roteiro organiza a conversa; não é texto para colar igual em todos. Sete etapas:

1. **Abrir rápido.** O tempo da primeira resposta é a métrica que mais pesa no fechamento (referência de mercado: minutos, não horas; meça a sua). Cumprimente, diga quem é e pergunte o que a pessoa procura.
2. **Entender antes de oferecer.** De três a cinco perguntas abertas: a situação de hoje, o que já tentou, o que quer resolver, para quando, quem decide. Uma por vez.
3. **Devolver com as palavras dela.** "Pelo que você contou, [resumo com as palavras dela]. É isso?" A pessoa que se sente entendida baixa a guarda.
4. **Apresentar o próximo passo certo**, não o catálogo. Para quem não está pronto para comprar, o próximo passo é menor (aula, avaliação, material).
5. **Preço com contexto:** o que inclui, o que fica de fora, como paga. Preço escondido ("depois eu te passo") gera desconfiança.
6. **Objeção:** ouvir → reconhecer → perguntar o que está por trás → responder com fato e prova. Nunca discutir.
7. **Fechar com uma ação concreta:** link de pagamento, horário escolhido, documento enviado.

**Acompanhamento de quem não respondeu:** D+1, D+3 e D+7, cada mensagem com um motivo novo (uma resposta à dúvida que ela teve, um caso, uma vaga que abriu de verdade). Nunca "E aí, pensou?". Depois da terceira sem resposta, pare e passe para a lista de conteúdo.

**Ética (e conversão):** nada de pressão, de pacote empurrado nem de preço que muda no meio da conversa. As reclamações públicas mais comuns contra clínicas e infoprodutos são exatamente essas (veja a pesquisa de cada projeto). Clareza fecha mais e gera menos reembolso.

**Saúde:** quem atende não diagnostica, não indica tratamento nem remédio, e não pede detalhe clínico por escrito sem necessidade. Agenda com o profissional. Dado de saúde fica no prontuário, não na conversa de vendas (`conformidade`).

**Entrega do roteiro** (`06-copy/roteiro-atendimento.md`): mensagem de abertura; perguntas de qualificação com opções; respostas às 5 objeções mais comuns, com a prova de cada uma; mensagem de preço; mensagens de fechamento; sequência de acompanhamento; o que a equipe **não** responde e para quem passa.

---

## 7. Grupos, comunidades e canais (lançamento e evento)

- Grupo de aquecimento com mensagens só do administrador; avisos curtos, com data e motivo.
- Cadência: aviso de entrada, conteúdo de aquecimento, lembretes do evento, abertura do carrinho, últimas horas, encerramento.
- Desgaste é rápido: grupo vivo demais vira ruído; morto demais é silenciado. Meça quem continua no grupo e quem clica.
- Entrada com consentimento; dados de quem entra não vão para outros fins sem base legal.

---

## 8. Direct do Instagram

- **"Comente [PALAVRA] que eu te mando":** a automação manda o material no Direct, faz uma pergunta de qualificação e oferece o próximo passo (WhatsApp, agenda, página). Use ferramenta autorizada pela Meta.
- A palavra é curta e ligada ao conteúdo; o material entregue cumpre a promessa do post.
- Respostas a Stories e caixinhas são entrada de conversa: responda como pessoa.
- Lista de Close Friends e canal de transmissão servem para aquecimento e ofertas a quem já segue.

---

## 9. Lembretes que reduzem falta (consulta, reunião, evento)

Modelo de utilidade (não de marketing): confirmação imediata com data, hora, link ou endereço e como remarcar → lembrete na véspera → lembrete 1 a 2 horas antes. Remarcação fácil reduz falta; falta sem remarcação vira cliente perdido. Meça a taxa de comparecimento.

---

## 10. Checklist

- [ ] Canal escolhido pelo tipo de mensagem
- [ ] Cada mensagem com uma tarefa e uma ação
- [ ] Assunto e pré-cabeçalho que se completam e cumprem o que prometem
- [ ] Domínio de e-mail autenticado (SPF, DKIM, DMARC) conferido com o cliente
- [ ] WhatsApp: opt-in, categoria do modelo, saída fácil, janela de 24 h respeitada
- [ ] Roteiro de conversa com perguntas, objeções com prova, preço claro e acompanhamento com motivo
- [ ] Saúde: atendimento não diagnostica nem indica tratamento
- [ ] Lembretes contra falta definidos
- [ ] Texto humano conferido; aberturas variadas em lote
