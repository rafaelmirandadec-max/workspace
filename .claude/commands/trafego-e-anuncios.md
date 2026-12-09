---
description: "Tráfego e anúncios — Meta Ads na era Andromeda (criativo como segmentação, estrutura consolidada, campanha de escala e de teste, teto de anúncios, corte e escala por múltiplos do CPA-alvo, fadiga), sinal de conversão (API de Conversões, evento qualificado, restrição de dados em saúde), formulário instantâneo, clique para WhatsApp, anúncios de parceria, Google Ads (AI Max, Performance Max, Demand Gen, busca local), leitura de métricas e conformidade"
---

# Skill: Tráfego e Anúncios — Meta Ads e Google Ads

```yaml
skill:
  id: trafego-e-anuncios
  version: "6.0.0"
  updated: "2026-12-09"
  category: midia-paga
  agents: ["traffic-strategist", "metrics-analyst", "copywriter"]
```

O texto dos criativos e a matriz de ângulos estão em `ganchos-e-criativos`. Metas e volumes em `metricas-de-funil`.

---

## 1. Princípios de 2026

1. **O criativo é a segmentação.** Na Meta, quem vê o anúncio é decidido em grande parte pelo próprio anúncio (PISTA: ver `ganchos-e-criativos`, seção 1). Interesse fino em conta pequena mais atrapalha que ajuda.
2. **Consolidar.** Menos campanhas e conjuntos, mais criativos realmente diferentes. Verba espalhada nunca sai do aprendizado.
3. **Sinal de qualidade.** A plataforma otimiza para o evento que você manda. Se manda "lead" e metade é lixo, ela traz mais lixo. Mande de volta o que importa: lead qualificado, agendamento, comparecimento, compra.
4. **Meta antes de verba.** Sem CPA-alvo (ou custo por lead qualificado alvo), não há otimização, há opinião.
5. **Deixe aprender.** Editar anúncio em veiculação reinicia o aprendizado; pausar não reinicia.
6. **Escalar o que provou**, nunca o que talvez funcione.

---

## 2. Meta: estrutura de conta

### 2.1 Conta com verba para testar (PISTA: padrão de praticantes, biblioteca `marketingskills`, 2026)
```
CAMPANHA DE ESCALA (~80% da verba) — Advantage+ ou CBO, público amplo
   └── só anúncios que se formaram no teste
CAMPANHA DE TESTE (~20% da verba, protegida) — mesmo público amplo
   └── conceitos novos e iterações
```
Por quê: dentro de uma campanha só, os anúncios provados sempre comem a verba dos novos, e o teste nunca recebe gasto suficiente para ser julgado. A separação protege o orçamento de teste; não é segmentação.

### 2.2 Conta pequena
Uma campanha, um conjunto amplo, de 3 a 6 anúncios de **conceitos diferentes**. Otimize para o evento mais alto do funil que ainda alcança volume: a Meta orienta cerca de 50 eventos de otimização em 7 dias para sair do aprendizado (referência da Central de Ajuda da Meta; confirme). Se compra não chega a isso, otimize para lead ou para conversa e meça a venda no CRM.

### 2.3 Interesses e semelhantes
Funcionam como sugestão para o sistema, não como cerca. Remarketing separado só quando há volume que justifique; em conta pequena, o público amplo já alcança quem visitou.

### 2.4 Teto de anúncios ativos
**Teto = (verba diária × 14) ÷ (2 × CPA-alvo).** Em 14 dias, cada anúncio precisa de pelo menos 2 vezes o CPA-alvo de gasto para ser julgado (PISTA: fórmula de praticantes). Exemplo: R$ 300 por dia e CPA-alvo de R$ 150 → teto de 14 anúncios; rode de 6 a 10 (vencedores e 2 ou 3 vagas de teste). No teto, para entrar um teste, algum anúncio sai.

---

## 3. Meta: corte, formatura e escala

Regras de praticantes (PISTA), expressas em múltiplos do CPA-alvo. Ajuste à conta e escreva-as **antes** de subir.

**Entrega (dia 7):** anúncio que não recebeu nem metade da sua parte justa de gasto (verba da campanha ÷ anúncios ativos × 7 × 0,5) foi rebaixado pela própria Meta → corte. Ao iterar sobre ele, mude a abertura, a imagem ou o formato (o público nem chegou a ler o resto).

**Qualidade (semanal, últimos 14 dias):**
1. Gasto abaixo de 3× o CPA-alvo → espere.
2. Zero conversão com 3× o CPA-alvo gasto → troque e abandone o conceito.
3. Conversão sem qualidade (lead que não responde, não agenda, não compra) → mantenha o formato, troque o ângulo e acrescente texto que filtre o perfil.
4. Custo até 1× o alvo → candidato a vencedor; de 1× a 1,5× → observe; acima de 1,5× → troque.

**Formatura (do teste para a escala):** pelo menos 5 conversões qualificadas, custo dentro do alvo, 14 dias rodando e conversão nos últimos 7 dias.

**Escala:** +20% de verba a cada 3 a 5 dias, com custo estável e substitutos prontos. Nunca dobrar de uma vez. Se o custo passar de 1,5× o alvo depois de um aumento, volte 20% a 30% e estabilize.

**Fadiga** (bandas de praticantes para público frio): frequência de 1 a 2,5 segura, de 2,5 a 4 atenção, acima de 4 crítica. Outros sinais: CTR caindo 20% em 7 dias, CPM subindo 30% em 2 semanas. **Nunca pause sem substituto**: tenha 2 ou 3 iterações prontas. Conceito esgotado (CTR 30% abaixo do pico) se aposenta; conceito cansado ganha execução nova.

**Produção:** taxa de acerto de referência de praticantes, cerca de 1 vencedor a cada 6 testes (iteração de vencedor acerta mais que conceito novo). Não dá para escalar verba antes de ter criativo para sustentá-la.

---

## 4. Meta: formatos de campanha que mais importam

- **Conversão no site:** padrão para página de vendas e captura com Pixel e API de Conversões.
- **Formulário instantâneo:** lead barato e, muitas vezes, fraco. Use a versão de **maior intenção** (com etapa de revisão), inclua uma ou duas perguntas que filtrem e mande de volta quem se qualificou.
- **Clique para o WhatsApp:** padrão para serviço local, clínica e venda por conversa. Conversa iniciada pelo anúncio abre janela gratuita de mensagens (FATO, página de preços do WhatsApp; ver `email-e-whatsapp`). Otimize por conversa e meça conversa → agendamento.
- **Anúncios de parceria (com criadores):** o anúncio sai pelo perfil do criador e alcança gente nova; formato apontado por praticantes como o melhor para abrir público quando o alcance cai (PISTA).
- **Advantage+ (vendas, leads, criativo):** automação de público, posicionamento e variações. Bom com criativos diversos e sinal limpo; ruim quando o evento otimizado é lixo.

---

## 5. Sinal e mensuração

- **Pixel + API de Conversões** (servidor). Sem a API, parte das conversões some.
- **Evento de qualidade:** mande de volta lead qualificado, agendamento, comparecimento e venda (pelo CRM ou importação offline). É assim que a plataforma aprende a trazer gente parecida com quem compra.
- **Saúde e bem-estar** (PISTA: blogs de agências e marketing médico, a partir de janeiro de 2025): a Meta aplica restrição a anunciantes de saúde e outras categorias sensíveis. Parâmetros de URL e dados personalizados podem ser cortados no Pixel e na API de Conversões, e eventos do fundo do funil podem ficar indisponíveis para otimização. **Consequência para clínicas:** não mande dado de saúde em evento ou URL; otimize por lead, conversa ou agendamento; meça a venda no CRM; prefira clique para WhatsApp e formulário. Confira a categoria da fonte de dados no Gerenciador de Eventos.
- **UTM em tudo** e a pergunta "como nos conheceu?" no atendimento: a plataforma atribui a venda a si mesma; o CRM e a pergunta direta corrigem.

---

## 6. Briefing de criativo

```markdown
Conceito e ângulo: [da matriz, com a evidência]
Perfil e motivação: [frase literal e fonte]
Formato: [especialista à câmera | depoimento | demonstração | estático | carrossel | VSL de anúncio | parceria]
Gancho: imagem (0–3 s) | fala | legenda na tela (as três, sem repetir)
Rampa (3–15 s): [continua a premissa do gancho]
Desenvolvimento e prova: [o que mostrar, em que ordem]
Chamada: [ação única, texto aprovado]
Texto do anúncio: [dentro dos limites; abertura nos primeiros 125 caracteres]
Legenda queimada: sim
Hipótese: [métrica, comparação, direção]
Nível de produção: [baixo custo para hipótese | produção para ângulo validado]
Conformidade e autorizações: [o que precisa]
```

---

## 7. Google Ads

**Quando:** existe demanda ativa, gente buscando o problema ou a solução. Meta cria demanda; Google colhe a que existe.

- **Pesquisa:** campanha por intenção → grupo por tema → anúncios responsivos. Palavras negativas desde o primeiro dia (grátis, download, curso grátis, vagas, salário, concurso, e as do nicho). A página repete o termo buscado.
- **AI Max para Pesquisa** (PISTA: saiu do beta e ganhou relatórios de termos e páginas): amplia termos e textos a partir da página e dos anúncios. Use com exclusões de marca, de termos e de páginas, e leia o relatório de termos toda semana.
- **Performance Max:** multicanal, automação alta; ganhou relatório de termos de pesquisa em 2025 (PISTA, citação de página oficial do Google). Bom com sinal de conversão limpo e catálogo ou várias ofertas.
- **Demand Gen:** YouTube, Discover, Gmail e parte do Display numa campanha (PISTA: absorveu as antigas campanhas Discovery e de ação em vídeo). Para gerar demanda com vídeo e imagem.
- **Negócio local** (clínica, consultório, serviço): Perfil da Empresa no Google completo, com avaliações reais respondidas; anúncio de pesquisa com local e chamada; página por serviço. Ver `conteudo-organico`, seção 10.
- **Conversões otimizadas** e **importação de conversões offline** do CRM, para o Google aprender com venda e não com clique.

---

## 8. Leitura de métricas

| Sinal | Leitura provável | Ação |
|---|---|---|
| Taxa de gancho baixa | Abertura não para o polegar | Nova abertura visual, resto igual |
| Taxa de gancho boa e retenção baixa | Rampa quebra a premissa | Reescrever segundos 3 a 15 |
| CTR de link baixo com boa retenção | Promessa, prova ou chamada pouco clara | Ajustar promessa e chamada com o copywriter |
| CPM muito acima do histórico | Público saturado, criativo pouco relevante ou sazonalidade | Criativo novo; checar calendário |
| CTR bom e conversão baixa | A página não continua o anúncio, ou a oferta | Alinhar com copywriter e offer-architect |
| Frequência alta no frio | Saturação | Conceito novo ou formato de abertura (parceria, especialista) |
| CPL bom e venda baixa | Lead desqualificado | Filtro no anúncio e no formulário; evento qualificado de volta |
| Muitas conversas e poucos agendamentos | Atendimento | Tempo de resposta e roteiro (`email-e-whatsapp`) |
| Custo sobe depois de dias estáveis | Fadiga ou leilão | Iteração do vencedor; checar sazonalidade |

Referências de mercado (Brasil, ponto de partida, não promessa): CTR de link de 1% a 2,5%; CPM de R$ 15 a R$ 60; opt-in de captura de 25% a 45%; conversão de página fria de 1% a 5%. Dado do próprio projeto substitui a referência.

---

## 9. Conformidade

Em nicho regulado ou com atributo pessoal (saúde, sexualidade, finanças), `conformidade` manda. Mínimo para qualquer nicho:
- Não afirmar nem insinuar atributo pessoal de quem vê ("Você tem...?", "Seu problema de...").
- Não prometer resultado garantido nem renda sem prova e ressalva.
- Antes e depois e imagem de corpo só dentro das regras da plataforma e do conselho.
- Contador e escassez verdadeiros.
- Depoimento e imagem de pessoa real com autorização; conteúdo de IA que pareça real identificado.

Reprovação repetida prejudica a conta inteira e custa mais que o ângulo agressivo rende.

---

## 10. Anti-patterns

1. Culpar a segmentação por criativo ruim
2. Vinte anúncios com a mesma ideia em cores diferentes
3. Conta pequena fatiada em conjuntos de interesse que nunca saem do aprendizado
4. Editar anúncio em veiculação
5. Escalar com dois dias bons, ou dobrar a verba de uma vez
6. Pausar o vencedor cansado sem substituto pronto
7. Otimizar para clique ou para lead barato e medir sucesso só no Gerenciador
8. Mandar dado de saúde em evento ou URL

## 11. Checklist

- [ ] CPA-alvo (ou custo por lead qualificado alvo) definido antes de subir
- [ ] Estrutura consolidada; teste com verba protegida quando há verba
- [ ] Teto de anúncios respeitado
- [ ] Criativos realmente diferentes, cada um com hipótese (`ganchos-e-criativos`)
- [ ] Pixel e API de Conversões; evento de qualidade mandado de volta
- [ ] Saúde: categoria da fonte de dados conferida; nenhum dado sensível em evento
- [ ] Regras de corte, formatura e escala escritas antes do primeiro real
- [ ] Clique para WhatsApp só com atendimento e roteiro prontos
- [ ] Política da plataforma e conformidade conferidas
