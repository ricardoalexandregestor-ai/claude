# As 8 análises — método, limiares e saída

Convenções: CPR = custo por resultado (lead, conversa, compra). "Meta" = CPL/CPA alvo da nota do cliente.
Valores das fontes em US$ foram convertidos em múltiplos da meta para servir de R$ 20/dia a R$ 500/dia.

---

## §1 Fadiga de criativo

**Quem entra**: anúncio com **≥ 10 dias no ar**, **≥ 20 resultados** e gasto **≥ 10× a meta de CPL** (fonte: US$ 300+).
Abaixo disso: "cedo demais".

**Método** (diário por anúncio):
1. Achar a **melhor janela móvel de 7 dias** do anúncio (menor CPR) = linha de base.
2. Comparar com os **últimos 7 dias completos**.
3. Sinais de queda (contar quantos batem):
   - CPR **+25%** ou mais
   - CTR **−20%** ou mais
   - hook rate (3 s / impressões) **−20%** ou mais
   - CPM **+30%** ou mais
4. **Descontar o mercado**: calcular a mesma variação para a conta inteira e subtrair. Se a conta toda piorou igual, é leilão/sazonalidade, não fadiga.
5. **Frequência ≥ 2,5 e subindo** só **reforça** o veredito; sozinha não condena.

**Veredito**:
| Veredito | Quando |
|---|---|
| **Trocar** | CPR +25% (já descontado o mercado) **e** mais 1 sinal |
| **Renovar** (nova execução do mesmo conceito: gancho/abertura nova) | CTR ou hook caindo, CPR ainda dentro da meta |
| **Observar** | 1 sinal isolado |
| **Manter** | nada bate |
| **Cedo demais** | não passou o portão |

Regra do motor: nunca desligar sem substituto pronto. Saída: tabela anúncio · base 7 d · últimos 7 d · Δ CPR/CTR/hook/CPM · freq · veredito.

---

## §2 Sobreposição de público

Só para **conjuntos manuais** (público salvo/interesse/semelhante). Advantage+ fica fora (a Meta já distribui).

1. Gerenciador → Públicos → selecionar 2–5 públicos → **Mostrar sobreposição** (ou `get_campaign_audience_overlap` no Pipeboard).
2. Faixas: **< 15% limpo** · **15–30% monitorar** · **> 30% sobrepostos**.
3. Só conta como custo se o par sobreposto tem **CPM ≥ 15% mais alto** que a média da conta (estão disputando o mesmo leilão).

**Ação**: consolidar os conjuntos sobrepostos num só (mais eventos por conjunto = sai do aprendizado) ou excluir um público do outro.
Desde 2025 a exclusão por interesse detalhado não existe: excluir com **lista de clientes / quem já converteu / engajamento**.

---

## §3 Diagnóstico de CPA / CPL (o que puxou o custo)

Decomposição: **CPA = CPC ÷ taxa de conversão** e **CPC = CPM ÷ (1000 × CTR)**. Logo CPA = CPM ÷ (1000 × CTR × CVR).

1. Comparar período atual vs anterior (mesmo nº de dias).
2. Calcular a razão de cada fator: r_CPM = CPM_atual/CPM_ant; r_CTR = CTR_ant/CTR_atual; r_CVR = CVR_ant/CVR_atual.
3. **Participação de cada fator** (log-share): parte = ln(r_fator) ÷ ln(r_CPA). As partes somam 100%.
4. Leitura:
   - **CPM** puxou → leilão/sazonalidade/público pequeno → olhar `--by placement/region`, ampliar público.
   - **CTR** puxou → criativo/promessa → §1 Fadiga, novo gancho.
   - **Conversão** puxou → formulário, LP, WhatsApp, oferta, ou rastreamento quebrado.
5. **Mix vs taxa**: se mais de 30% da mudança veio da verba ter migrado para um conjunto/posicionamento pior (e não da piora dentro de cada um), é **mudança de mix** → a correção é de distribuição, não de criativo.
6. Detalhar o fator dominante pelos maiores contribuintes (campanha → conjunto → anúncio → posicionamento).

Saída: CPA ant → atual, tabela dos 3 fatores com Δ% e participação, contribuintes, 1–3 ações.

---

## §4 Anomalias

- Linha de base: **14 dias** anteriores por métrica (gasto, resultados, CPR, CTR, CPM).
- **z-score** = (hoje − média) ÷ desvio-padrão. **|z| > 2** = anomalia.
- **Quebras duras** (alertar sempre, sem estatística): gasto **R$ 0** num dia com campanha ativa; **0 conversões** com gasto normal; gasto **> 2× a verba diária** (lembrar: a Meta pode gastar até +75% num dia — 2× é anormal).
- Prioridade **"agir agora"** quando o impacto estimado ≥ **2 dias de verba do cliente** (fonte: US$ 250).
- Antes de alarmar: conferir reprovação, pagamento, edição recente, feriado.

---

## §5 Ritmo de gasto (pacing) do mês

- Ritmo = média dos **últimos 7 dias**.
- **Projeção** = gasto do mês até ontem + ritmo × dias restantes.
- Faixas: **> 115%** da verba do mês = vai estourar · **< 85%** = vai sobrar · entre = no ritmo.
- **Diário necessário** = (verba do mês − gasto até ontem) ÷ dias restantes.
- Anotar **"não absorve"** quando o conjunto está em aprendizado limitado ou com público pequeno: aumentar a verba ali não vira entrega.
- Lembrar: a verba de mídia não inclui os ~12–14% de impostos (ver `motor-de-decisao-meta/references/orcamento.md`).
- Correção de ritmo segue a regra dos **+20% por vez**; reduzir pode ser maior.

---

## §6 Verba desperdiçada

- Janela de **60 dias**, excluindo os últimos dias de atraso de conversão (~3 d para lead, 7 d para venda).
- Desperdício Meta:
  - conjunto/posicionamento com gasto **≥ 2× a meta de CPA e 0 resultado**;
  - conjunto/anúncio com **CPR > 2× a média** da campanha;
  - posicionamento com CPA **> 2× a média da conta por 30 dias** com volume (100+ cliques) → candidato a excluir (Audience Network costuma aparecer aqui).
- Somar o total desperdiçado e mostrar quanto seria realocado, para onde, e o resultado esperado com o CPR dos vencedores (marcado como estimativa).

---

## §7 Frequência ideal

- Limite de frequência só existe em campanhas de **Alcance/Reconhecimento**. Em conversão/leads, o controle é criativo novo + público.
- Agrupar os dados por faixas de frequência (1–1,5 · 1,5–2 · 2–2,5 · 2,5–3 · 3–4 · 4+), via breakdown de frequência ou por semanas.
- **Ponto de inflexão** = primeira faixa em que o CPR fica **+30%** acima da melhor faixa.
- Padrões quando não há dado: **topo/prospecção 2,5** · **remarketing 5**. Frequência **> 4 no criativo** = queda forte de conversão (pesquisa da Meta: −45% com 4 exposições).

---

## §8 Resumo semanal

- Comparar a **última semana** com a **média das 4 anteriores**.
- **Material** = variação **≥ 15%** **e** impacto ≥ **1 dia de verba** do cliente (fonte: US$ 200).
- No máximo **5 problemas** e **3 vitórias**, cada um com número e causa provável.
- Status da conta: **No caminho** · **Atenção** · **Agir**.
- Fechar com **3 ações** para a semana. Para o cliente, passar pela skill `relatorio-para-cliente-meta`.
