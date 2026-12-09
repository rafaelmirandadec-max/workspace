---
description: "Métricas de funil — KPIs por etapa (criativo, captura, venda, conversa no WhatsApp, agendamento e comparecimento), fórmulas (CPL qualificado, CPA, MER, LTV, payback), cascata para achar o gargalo, decisões por gasto e volume mínimo, atribuição e CRM, projeção e teste A/B"
---

# Skill: Métricas de Funil — KPIs, Diagnóstico e Projeção

```yaml
skill:
  id: metricas-de-funil
  version: "6.0.0"
  updated: "2026-12-09"
  category: performance-e-dados
  agents: ["metrics-analyst", "traffic-strategist", "funnel-architect"]
```

---

## 1. Princípios

1. **Sem número, sem opinião.** Na falta de dado, declarar que é estimativa.
2. **Um gargalo por vez.** Corrigir a maior perda antes de mexer no resto.
3. **Conversão é razão**, com numerador e denominador claros.
4. **Lead não é cliente.** Meça a qualidade: quanto do lead vira conversa, agendamento, comparecimento e venda.
5. **A plataforma se elogia.** O Gerenciador atribui vendas a si mesmo; o CRM e a receita total corrigem.
6. **LTV manda no CAC.**
7. **Amostra pequena é ruído.**

---

## 2. Painel por etapa

Referências do método, sem fonte de pesquisa: ponto de partida para diagnóstico, nunca resultado prometido. Dado do projeto ou do nicho com fonte substitui a referência.

| Etapa | Métrica | Cálculo | Referência (BR) |
|---|---|---|---|
| Criativo | Taxa de gancho | visualizações de 3 s ÷ impressões | medir; comparar entre anúncios da conta |
| Criativo | Retenção | ThruPlay (ou 15 s) ÷ visualizações de 3 s | medir |
| Anúncio | CTR de link | cliques ÷ impressões | 1% a 2,5% |
| Anúncio | CPM | custo ÷ mil impressões | R$ 15 a R$ 60 |
| Captura | Opt-in | leads ÷ visitantes | 25% a 45% |
| Captura | CPL e CPL qualificado | investimento ÷ leads (qualificados) | pela conta da seção 3 |
| Quiz | Conclusão | concluíram ÷ começaram | medir |
| WhatsApp | Tempo da primeira resposta | mediana, em minutos | minutos, não horas |
| WhatsApp | Conversa → agendamento ou venda | agendamentos ÷ conversas qualificadas | medir |
| Serviço | Comparecimento | compareceram ÷ agendados | medir; lembretes sobem |
| Serviço | Consulta → tratamento ou plano | planos ÷ consultas | medir |
| Vendas | Conversão de página | compras ÷ visitantes | 1% a 5% (frio) |
| VSL | Retenção até a oferta | assistiram até a oferta ÷ começaram | medir |
| Checkout | Aceite do bump | bumps ÷ compras | 20% a 40% |
| Checkout | Aceite do upsell | upsells ÷ compras | 10% a 30% |
| E-mail | Clique | cliques ÷ entregues | 2% a 6% |
| Evento | Presença | presentes ÷ inscritos | 40% a 75% (pago) |
| Geral | ROAS de plataforma | receita atribuída ÷ investimento | mínimo 2x no front |
| Geral | MER | receita total ÷ investimento total em mídia | acompanhar a tendência |
| Geral | CAC | investimento ÷ clientes novos | menos de 1/3 do LTV |

Abertura de e-mail ficou imprecisa por causa da proteção de privacidade dos aplicativos: use como tendência, não como verdade.

---

## 3. Fórmulas

```
CPL                          = investimento ÷ leads
CPL qualificado              = investimento ÷ leads qualificados
Custo por conversa           = investimento ÷ conversas iniciadas
Custo por agendamento        = investimento ÷ agendamentos
Custo por comparecimento     = investimento ÷ pessoas atendidas
CPA / CAC                    = investimento ÷ clientes
Ticket médio                 = receita ÷ pedidos
ROAS                         = receita atribuída ÷ investimento
MER                          = receita total ÷ investimento total
LTV                          = ticket médio × compras por cliente × tempo de retenção
Margem por venda             = ticket médio − custo do produto − taxas − CAC
CPL máximo                   = (ticket médio × margem %) × conversão de lead em cliente
CPA-alvo                     = ticket médio × margem % aceitável para aquisição
Ponto de equilíbrio (leads)  = custo fixo ÷ (margem por venda × conversão de lead em cliente)
Payback do CAC (meses)       = CAC ÷ margem mensal por cliente
```

**Exemplo de CPL máximo:** ticket R$ 500, margem 60%, 3% dos leads compram → (500 × 0,60) × 0,03 = **R$ 9,00**.

**Exemplo de clínica:** consulta R$ 197; 40% das consultas viram plano de R$ 1.200 com margem de 50%; 70% dos agendados comparecem. Valor esperado por agendamento = 0,70 × (197 + 0,40 × 1.200 × 0,50) = 0,70 × 437 = **R$ 305,90** (receita da consulta somada à margem esperada do plano; desconte o custo da consulta se houver). O custo por agendamento precisa ficar bem abaixo disso. (Números ilustrativos.)

---

## 4. Método da cascata

1. Escreva a cascata em números absolutos.
2. Calcule a taxa de passagem entre etapas.
3. Compare com a referência ou com o histórico.
4. O gargalo é a etapa com a maior distância negativa.
5. Corrija só essa etapa e meça de novo.

**Infoproduto:**
```
100.000 impressões
   → 1.200 cliques     (1,2%  · ref. 1–2,5%  · ok)
   → 180 leads         (15%   · ref. 25–45%  · GARGALO)
   → 5 vendas          (2,8%  · ref. 1–5%    · ok)
Diagnóstico: página de captura.
```

**Serviço com WhatsApp:**
```
80.000 impressões → 900 cliques → 300 conversas → 120 qualificadas
   → 30 agendamentos (25%) → 18 compareceram (60%) → 8 planos (44%)
Diagnóstico: conversa → agendamento. Olhar tempo de resposta e roteiro antes de mexer no anúncio.
```

**Para onde mandar cada gargalo:**

| Gargalo | Responsável |
|---|---|
| Taxa de gancho, retenção ou CTR baixos | `traffic-strategist` e `copywriter` (criativo) |
| Opt-in baixo | `copywriter` (promessa da captura) |
| Conversão de página baixa | `copywriter` e `offer-architect` |
| Conversa não vira agendamento | `copywriter` (roteiro) e `funnel-architect`; tempo de resposta é operação do cliente |
| Falta à consulta ou ao evento | `funnel-architect` (lembretes) |
| Ticket médio baixo | `funnel-architect` (maximizadores) |
| Retenção baixa | `funnel-architect` (recorrência e entrega) |
| Lead desqualificado | `avatar-strategist`, `funnel-architect` (isca) e `traffic-strategist` (evento de otimização) |

---

## 5. Quando decidir

**Por gasto** (anúncios): use múltiplos do CPA-alvo (`trafego-e-anuncios`, seção 3). Com 3× o CPA-alvo gasto e nenhuma conversão, a chance de ser azar é pequena; com 1×, é sorteio.

**Por volume** (referência do método):
| Decisão | Volume mínimo |
|---|---|
| Avaliar página de captura | 300 visitantes |
| Avaliar página de vendas | 1.000 visitantes ou 30 checkouts |
| Julgar roteiro de WhatsApp | 100 conversas qualificadas |
| Julgar sequência de e-mail | 500 entregas |
| Concluir teste A/B | ~100 conversões por variação e diferença acima do ruído |

Abaixo disso, diga que é ruído e o que medir.

---

## 6. Atribuição

- **Plataforma:** cada uma conta a venda para si; somadas, passam da receita real.
- **CRM:** a origem registrada (UTM, campanha, "como nos conheceu?") é a referência da venda.
- **MER:** receita total ÷ mídia total mostra se o conjunto está pagando, independente de quem levou o crédito.
- **Saúde com restrição de dados na Meta:** a venda quase sempre só aparece no CRM. Combine com o cliente como a origem é registrada antes de subir mídia.

---

## 7. Projeção por cenário

| Cenário | Premissa | Leads | Vendas | Receita |
|---|---|---|---|---|
| Conservador | Piores taxas dos últimos 90 dias | | | |
| Provável | Média histórica | | | |
| Otimista | Melhores taxas já registradas | | | |

Sem histórico: use as referências, marque a projeção como **não validada** e reveja depois dos primeiros 7 a 14 dias com dados reais. Toda projeção declara premissas, origem dos números e data.

---

## 8. Teste A/B

```markdown
Hipótese: se [mudança], então [métrica] melhora [quanto] porque [razão]
Métrica primária: [uma]
Variável alterada: [uma]
Volume mínimo: [seção 5]
Critério de decisão: [diferença mínima relevante]
Prazo máximo: [data]
```

Ordem de impacto: **oferta > promessa e headline > criativo > página > botão**. Testar cor de botão antes da oferta é desperdício de tráfego.

---

## 9. Anti-patterns

1. Painel com 30 métricas e nenhuma decisão
2. Otimizar CPL enquanto a venda está quebrada
3. Comparar canais e temperaturas diferentes
4. Cenário otimista apresentado como meta
5. Cortar criativo com gasto irrisório
6. Mudar três etapas ao mesmo tempo
7. Acreditar no ROAS da plataforma sem olhar CRM e MER

## 10. Checklist

- [ ] Cascata completa em números absolutos, incluindo conversa, agendamento e comparecimento quando houver
- [ ] Origem de cada número (medido, com período e fonte; ou referência)
- [ ] Gargalo único, justificado, com responsável
- [ ] CPA-alvo e CPL máximo com a conta mostrada
- [ ] Decisão só acima do gasto ou volume mínimo
- [ ] Atribuição: plataforma, CRM e MER conferidos
- [ ] Projeção em três cenários com premissas e data de revisão
