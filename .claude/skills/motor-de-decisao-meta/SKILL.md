---
name: motor-de-decisao-meta
description: Operação mensal de Meta Ads de um cliente da Agência RA, do orçamento ao relatório de fim de mês, com motor de decisão numérico (TCPL, teto de anúncios ativos, fair-share do dia 7, regras de DESLIGAR/ROTACIONAR/ESCALAR/MANTER), leitura diária com UMA proposta, alertas e auditoria mensal. Use SEMPRE que o assunto for a rotina de uma conta (leitura do dia, "o que faço hoje com a conta X", desligar/escalar criativo, leads sem resposta, verba e teto, setup de cliente novo no Meta, fechamento e auditoria do mês). Trabalha com os conectores (FACEBOOK META ADS oficial, Pipeboard, Supermetrics) ou com o script scripts/ads.py (API direta, sem MCP).
---

# Motor de Decisão · Meta Ads (Agência RA)

Um cliente = uma pasta de operação. O agente **lê, calcula e propõe**. O Ricardo aperta o botão.
Origem: pacote "Skills Meta Ads" (skill `ads-meta`), adaptado para R$, Brasil e a rotina da Agência RA.
Caso de referência (cliente real anonimizado, imóveis na Europa): 21 dias, €242, 101 leads, CPL €2,40 e
**0 leads qualificados**. Tudo o que se aprendeu: [`references/licoes-do-caso.md`](references/licoes-do-caso.md).

Combina com: `gestao-trafego-ra` (método e histórico da carteira), `diagnostico-de-campanha-meta`,
`calculadora-de-metas-meta`, `relatorio-para-cliente-meta`, `criativo-de-anuncio`, `extrator-anuncios-concorrentes`.

---

## Regra de ouro

**Nenhum real se move sem "sim" escrito do Ricardo** (ou de quem ele nomear para aquele cliente, anotado na nota do cliente).

- Sozinho: ler status, números, leads, prévias, status de revisão, `launch --dry-run`, escrever nos logs.
- Só com "sim" escrito: criar/ativar, pausar, mudar verba, apagar, criar público. **Pausar também é mexer em dinheiro**: muda para onde a verba vai.
- O "sim" vale **para aquela ação, naquele dia**. Não generaliza.
- Todo "sim" e toda ação → `## Histórico` da nota do cliente (`01-Clientes/<cliente>.md`) + diário `05-Diario/AAAA-MM-DD.md`.
- Cinto e suspensório: **limite de gastos da conta** (o Ricardo define no Gerenciador; a API não passa dele) + teto diário do motor (`ADS_MAX_DAILY` no `.env` do `ads.py`, ou anotado na nota do cliente quando operar pelos conectores).
- Campanha nova é criada sempre **PAUSADA**.

## De onde vêm os números

1. **Conector oficial "FACEBOOK META ADS"** (ler) · **Pipeboard** quando o limite semanal renovar · **Supermetrics** (`data_query`, fonte `FA`) para relatórios. Antes de operar, conferir qual está vivo (CLAUDE.md → Conectores).
2. **`scripts/ads.py`** (API direta, stdlib Python 3.11+): roda no notebook, sem depender de conector. Precisa de token de usuário do sistema no `.env` da pasta do cliente. Guia: [`references/setup-meta-cliente-novo.md`](references/setup-meta-cliente-novo.md).

**Nunca** inventar número. Número estimado no log é pior que log vazio.

### Comandos do `ads.py`

A pasta de operação do cliente fica **fora do vault** (o repositório é público e `leads.csv` tem dado pessoal):
`C:\Users\Usuario\agencia-ads\<cliente>\06-ads\` (com `.env`, `leads.csv`, `api-log.md`, `launch-XX.toml`).

```bash
A="python3 .claude/skills/motor-de-decisao-meta/scripts/ads.py --client C:/Users/Usuario/agencia-ads/<cliente>/06-ads"
$A status                              # conta, pagamento, limite, IG, campanhas→conjuntos→anúncios
$A numbers --days 7 --level ad         # gasto impr freq CTR CPM hook% leads CPL
$A numbers --days 14 --by country|platform|placement
$A sync-leads                          # leads novos do formulário → leads.csv
$A open-leads                          # quem está esperando resposta, há quantas horas
$A mark-lead <email> --by Ricardo --channel whatsapp --outcome serio --note "..."
$A ad-status                           # revisão / reprovações
$A launch launch-01.toml --dry-run     # valida, não cria nada
# --- só com "sim" escrito ---
$A launch launch-01.toml               # cria TUDO PAUSADO, idempotente (reaproveita pelo nome)
$A go launch-01.toml --week 1          # liga campanha+conjunto+anúncios da semana
$A pause <id> | activate <id>
$A budget <adset_id> <R$/dia>          # recusa > +20% e > ADS_MAX_DAILY
```

Desfechos aceitos em `leads.csv`: `respondeu` · `ligacao` · `serio` · `visita` · `sem-interesse` · `sem-resposta` · `falso`.

---

## As 5 fases

| # | Fase | O que sai | Referência |
|---|---|---|---|
| 1 | **Orçamento** | mensal, diário, limite da conta, gatilhos de parada | [`orcamento.md`](references/orcamento.md) |
| 2 | **Setup** | BM, app em modo Live, usuário do sistema, token, `.env`, formulário, privacidade | [`setup-meta-cliente-novo.md`](references/setup-meta-cliente-novo.md) |
| 3 | **Lançamento** | plano → `launch-01.toml` → `--dry-run` → `launch` (pausado) → prévias → "sim" → `go` | abaixo |
| 4 | **Gestão diária** | leitura, UMA proposta, alertas, log | abaixo |
| 5 | **Fechamento do mês** | auditoria, o que fica/sai, conteúdo novo, relatório | [`auditoria-mensal.md`](references/auditoria-mensal.md) · [`revisao-mensal.md`](references/revisao-mensal.md) |

Roteiro de cliente novo (análise → input do Ricardo → plano → revisão por 2º agente → orçamento → setup → produção → lançamento):
modelos em `templates/cliente-ads/` (copiar para a pasta de operação do cliente; resumo vai na nota do cliente).

### Lançamento — checklist
- [ ] Nota do cliente com: quem aprova, **TCPL**, limite da conta, gatilhos de parada.
- [ ] Categoria especial certa: **imóveis/crédito/emprego/política** → `special_category` (no Brasil, imóvel para venda/aluguel = `HOUSING` quando a Meta exigir; sem idade/gênero/lookalike). Nos demais, `[]` escrito explicitamente.
- [ ] Textos revisados com `auditor-de-politicas-meta` e regras do cliente (promessa comprovável, sem preço se proibido, aviso de IA quando houver).
- [ ] Semana 1 = **no máximo 3 anúncios** (3 ângulos diferentes, pelo menos 1 Reels 9:16). O resto pausado com `week = 2`.
- [ ] `--dry-run` limpo → `launch` → prévias → mandar para o Ricardo.
- [ ] Quem responde os leads **em até 1 h**, por qual canal (WhatsApp na maioria dos clientes RA). Decidido ANTES de ligar.
- [ ] "Sim" escrito → `go --week 1` → log.
- [ ] Depois, **7 dias sem mexer**. Primeira leitura no dia 7, primeira decisão no dia 14.

---

## Como ler os números

**Portão antes de julgar** (abaixo dele = "dados insuficientes", e é exatamente isso que se diz):
- anúncio com **< 1.000 impressões** ou **gasto < 2× TCPL** não é julgado;
- "4 leads" não é resultado, é amostra;
- o 1º e o último dia são parciais: usar janela de 7 dias.

**O que saber da Meta:**
- **Aprendizado**: a Meta quer ~50 eventos/semana por conjunto. Com verba baixa nunca chega: é *aprendizado limitado* por desenho, não defeito. Não correr atrás editando: toda edição relevante reinicia.
- **Relançar em conjunto ativo reabre a revisão** dos anúncios. Só quando necessário.
- A Meta pode gastar até **+75% da verba diária** num dia; a semana não passa de 7× o diário. Um dia de R$ 70 numa verba de R$ 40 não é alarme.
- **Unidades**: `daily_budget`, `amount_spent`, `spend_cap` vêm em **centavos**; `spend` dos insights vem em **reais**. O `ads.py` converte; à mão, conferir duas vezes. (Mesma armadilha nos conectores — Adspirer e Pipeboard usam centavos.)
- Antes de toda ação: **ID + nome** batem com o status atual. Nunca ID de memória.

**Leitura de sinais (captação, público frio):**

| Sinal | Diagnóstico | Ação |
|---|---|---|
| hook% < 15 depois de 1× CPL alvo gasto (mín. R$ 30) | os 2 primeiros segundos não param ninguém | desligar, gancho novo |
| CTR baixo, hook alto | o vídeo segura, a promessa não | trocar texto/CTA |
| CTR alto, poucos leads | o formulário/página é o freio | refazer formulário ou LP |
| muitos leads, zero desfecho sério | **problema depois do lead** ou público errado | não escalar; qualificação e mensagem |
| freq > 2,5 (frio) | criativo queimado, não o público | entrar nova execução do mesmo conceito |
| CPM +30% em 2 semanas | leilão mais caro ou fadiga | olhar `--by placement/region` antes de mexer |
| CTR −20% do pico em 7 d | fadiga chegando | preparar o substituto |

Benchmarks de mercado servem só como ordem de grandeza. A referência real é o histórico do próprio cliente
(e o da carteira, em `gestao-trafego-ra`).

---

## Motor de decisão

**TCPL** = custo-alvo por lead **qualificado** (desfecho `ligacao`/`serio`/`visita`). Fica escrito na nota do cliente.
1º mês sem histórico: TCPL = 10× o CPL alvo do formulário (no caso, 10–25% dos leads seriam qualificados).
A partir do 2º mês: CPL qualificado real dos últimos 30 d × 0,8. **Sem TCPL escrito: parar e perguntar.**

**Teto de anúncios ativos** = verba diária × 14 / (2 × TCPL), arredondado para baixo; máx. 4 em verba baixa.
Todo anúncio precisa conseguir gastar 2× TCPL em 14 dias, senão nunca sai da amostra.
(No caso: 11,50 × 14 / (2 × ~24) = 3 → rodaram 3, o quarto morreu de fome.)

**Fair-share no dia 7** = (verba diária ÷ anúncios ativos) × 7 × 0,5.
Anúncio que gastou menos que isso em 7 d = a Meta descartou → desligar e substituir.

| Decisão | Quando (todas verdadeiras / qualquer uma) |
|---|---|
| **DESLIGAR** | hook% < 15 depois do gasto mínimo · ou 0 lead depois de 3× CPL alvo · ou abaixo do fair-share no d7 · ou CPL > 1,5× alvo por 3 dias seguidos |
| **ROTACIONAR** | freq > 2,5 · ou CTR −20% do pico em 7 d · ou CPL +40% em 2 semanas com segmentação igual → entra variação do mesmo conceito (gancho novo), não conceito aleatório |
| **ESCALAR** (+20%, depois 5 dias sem mexer) | CPL ≤ alvo por 2 semanas · freq < 2,5 · pelo menos **1 desfecho sério/ligação** no período · 1–2 substitutos prontos · limite da conta aguenta o novo ritmo até o fim do mês |
| **MANTER** | todo o resto. Manter é decisão, não ausência de decisão |

Divisão de verba acima de ~R$ 100/dia: **80% escala** (anúncios provados) / **20% teste** (conceitos novos) em conjuntos separados,
para os provados não matarem os testes de fome. Promoção teste → escala: ≥ 14 d, ≥ 3 leads qualificados, CPL qualificado ≤ TCPL.

**Refinamentos (pacote Skill Ads, dez/2026)** — análises detalhadas na skill `analises-meta-ads`:
- **Fadiga com régua justa**: comparar a **melhor janela de 7 d** do anúncio com os últimos 7 d (CPR +25%, CTR/hook −20%, CPM +30%),
  **descontando a variação da conta inteira**. Frequência alta só reforça. Só julga com ≥ 10 dias e ≥ 20 resultados.
- **Antes de ESCALAR ou DESLIGAR por CPL**, decompor: CPL = CPM ÷ (1000 × CTR × conversão). Se quem subiu foi o CPM da conta toda, é leilão, não o anúncio.
- **Escalar campanha**: CPR 20%+ melhor que a média, com volume, degraus de +20% a cada 3+ dias (o motor mantém os 5 dias de folga em verba baixa).
- **Rastreamento primeiro**: cliques estáveis e conversões caindo = Pixel/CAPI/WhatsApp, não criativo. EMQ ≥ 7; servidor ≥ 75% do navegador;
  Meta vs planilha de leads > 110% (contagem dupla) ou < 60% (sinal perdido).
- **Pacing**: projeção = gasto do mês + ritmo de 7 d × dias restantes; > 115% ou < 85% da verba → alerta.
- **Regras automáticas** (no Gerenciador, se usar): começar só com **notificação**, com volume mínimo (100+ cliques, 10+ conversões) e fora do aprendizado.

Regras do caso para não esquecer:
- 3 leads "sérios" valem mais que 30 leads baratos: **qualidade decide a escala, não o CPL.**
- Nunca desligar sem substituto pronto (exceção: hook < 15%).
- Não cortar região/país sem desfecho por região (a Itália tinha o menor CPL e foi cortada sem dado de qualidade; o CPM subiu 40%).

---

## Alertas proativos (na hora, não no relatório)

Avisar o Ricardo assim que:
- um criativo dispara regra de **DESLIGAR** ou **ROTACIONAR** → mensagem com proposta;
- um anúncio fica `DISAPPROVED` / `WITH_ISSUES`;
- um lead espera **> 1 h** sem resposta;
- o gasto da conta bate um gatilho da nota do cliente (aviso prévio + gatilho: **não desligar sozinho**);
- o status mostra sem forma de pagamento, limite não definido, conta não ATIVA.

Proposta sem resposta: **repetir uma vez, depois pedir sim/não direto.**
Antes de repropor, reler o status: no caso, o agente passou dias propondo desligar um anúncio que já estava pausado.

---

## Um dia típico (15 minutos)

1. status → números 7 d e 1 d → leads novos → leads sem resposta.
2. Reler a última entrada do histórico: o que foi decidido, foi feito?
3. Aplicar o motor. **Uma** proposta, a mais importante.
4. Escrever a entrada no histórico da nota do cliente (no topo) e no diário.

### Formato da proposta diária

```
## AAAA-MM-DD — leitura da manhã, nenhum real movido
Gasto: R$ X / limite R$ Y (Z%) · +R$ N em 24 h · dia D/30
Anúncios (7d): A3 · gasto · impr · freq · CTR · hook · leads · CPL — uma linha por anúncio
Leads: total · novos em 24 h · sem resposta (> 1 h) · desfechos sério/ligação/visita do total

**Proposta:** [ação precisa, com ID e número — ex.: "pausar A4 (1202…0332)"]
**Por quê:** [o número que justifica, contra o limite]
**Se eu estiver errado:** [o que se perde, em quantos dias aparece, como voltar]
```

Se nenhuma regra dispara: **Proposta: manter.** Escreve mesmo assim, com o porquê.

---

## Dados do cliente

Na pasta de operação (fora do vault): `.env` · `launch-XX.toml` + `.ids.json` · `leads.csv` · `api-log.md` (todo POST, escrito pelo ads.py).
No vault: só a nota do cliente (setup, quem aprova, TCPL, gatilhos, histórico de decisões) e relatórios **sem dado pessoal**.
Dado de lead fica em `leads.csv`. Nunca em relatório além das contagens, nunca na memória, nunca no vault.

---

Inspiração original (MIT, ideias reescritas): `coreyhaines31/marketingskills` (TCPL, teto de anúncios, 80/20, fair-share d7,
faixas de fadiga) · `AgriciDaniel/claude-ads` (checklist Meta, status `unknown` sem prova) · `mugurc/meta-ads-skill` (regras seguras de leitura e escrita).
