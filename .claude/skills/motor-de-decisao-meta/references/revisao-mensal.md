# Revisão de fim / início de mês

Uma hora, no último dia útil do mês (ou ao bater o limite). Saem: o relatório do cliente, o plano do próximo mês,
a fila de conteúdo. Nenhum real se move durante a revisão: as propostas saem em lista e o Ricardo aprova uma a uma.

---

## 1 · Reunir (agente, 10 min)

Pelo conector (FACEBOOK META ADS / Pipeboard / Supermetrics) ou:

```bash
A="python3 .claude/skills/motor-de-decisao-meta/scripts/ads.py --client <pasta>/06-ads"
$A status
$A numbers --days 30 --level ad
$A numbers --days 30 --by region      # ou country, se houver mais de um país
$A numbers --days 30 --by platform
$A sync-leads && $A open-leads
```

Mais `leads.csv` (contagens por anúncio, região, desfecho, canal), o histórico do mês na nota do cliente,
seguidores do IG no início/fim (base anotada na nota do cliente).

## 2 · Auditar (agente, 10 min)

`auditoria-mensal.md` → ok/falha/sem-prova, falhas primeiro.

## 3 · O que funcionou (juntos, 15 min)

Para cada criativo do mês, uma linha:

| Anúncio | Gasto | Leads | CPL | Desfechos sérios | Freq | Veredito |
|---|---|---|---|---|---|---|
| A3 reels | … | … | … | … | … | **manter** / **variar** / **cortar** |

- **Manter**: CPL ≤ alvo, freq < 2,5, traz desfecho sério.
- **Variar**: ganha, mas está acima de 80% dos leads ou a freq está subindo → 2 variações (gancho diferente nos 2 primeiros segundos, versão curta de 15–20 s).
- **Cortar**: regras de DESLIGAR do motor, ou 0 desfecho sério com ≥ 3× TCPL de gasto.

Depois por **região** e **plataforma**: CPL *e* desfechos. Região entra ou sai só com desfecho, não só por CPL (lição da Itália).

A pergunta que sempre se faz: **o gargalo está antes ou depois do lead?**
Se está depois (resposta lenta, canal errado, zero qualificação), no próximo mês não se compra mais volume: conserta-se o depois.

## 4 · O que adicionar (juntos, 10 min)

- 2–4 criativos novos para o próximo mês, a partir dos ângulos que funcionaram (variação do vencedor) + 1 conceito novo para testar.
  Cada peça: ID, ângulo, gancho, formato → matriz de ângulos (`estrategista-de-criativos-meta`). Produção: `criativo-de-anuncio`, `criativos-ads-ra`, `edicao-video-ra`.
- Formulário: trocar uma pergunta se L2 falhar.
- Verba: proposta para o próximo mês com o porquê (ver `orcamento.md`). Se mudar, novo limite da conta pelo Ricardo.
- TCPL atualizado: CPL qualificado real de 30 d × 0,8.

## 5 · Relatório do cliente (o agente escreve, o Ricardo envia)

Estrutura fixa (ver também `relatorio-para-cliente-meta`):

1. **Período** · dias com gasto.
2. **Uma linha que conta, uma que prova** (na voz da Agência RA).
3. Totais: gasto · impressões · alcance · cliques · leads · CPL · CPM · CTR.
4. Dia a dia (tabela).
5. Leads por região e por plataforma, com CPL.
6. **Desfechos** dos leads (contagem por desfecho). Se faltarem, dizer.
7. Criativos: o que rodou, o que ganhou, o que sai.
8. Seguidores (efeito colateral).
9. Próximo mês: 3 linhas, uma decisão pedida ao cliente.

Regras:
- Só números da Meta ou do `leads.csv`, com a fonte em nota.
- **Nenhum dado pessoal de lead** no relatório. A planilha de leads vai separada, só para o cliente dono dos dados, se pedir.
- Custo = gasto Meta pago pelo cliente; o fee da Agência RA é outra linha, em outro lugar.
- Aviso de IA nos criativos reafirmado.
- Uma única pergunta ao cliente no final.

## 6 · Início do mês (agente, 10 min)

- Nota do cliente: verba, TCPL, gatilhos do novo mês.
- Novo `launch-XX.toml` (ou atualização) para os criativos aprovados → `--dry-run` → `launch` (pausado) → "sim" → `go`.
- Histórico: entrada "início do mês" com o plano das 4 semanas.
- Lições novas que valem para todos os clientes → esta skill ou `gestao-trafego-ra`. O segundo cliente deve custar metade do primeiro.
