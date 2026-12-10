# Auditoria completa da conta (7 blocos, nota 0–10)

Base: framework de 75+ pontos (metaflow `meta-ads-account-audit`, inspirado em Sam Tomlinson) + checagens da
`meta-ads-audit` (irinabuht12-oss), adaptado para contas locais da Agência RA. Complementa a auditoria mensal
operacional do motor (`motor-de-decisao-meta/references/auditoria-mensal.md`).

Pedir/coletar: export de 90 dias do Gerenciador, Gerenciador de Eventos (Pixel, CAPI, EMQ), desempenho por criativo,
frequência por criativo, status de aprendizado por conjunto. Marcar cada item **🔴 Crítico · 🟡 Otimizar · 🟢 OK · ⚪ sem prova**.

## Bloco 1 · Sinal / rastreamento (peso 25%)
| Item | Sinalizar se |
|---|---|
| Pixel ativo em todas as páginas | ausente/intermitente |
| **API de Conversões (CAPI)** | não configurada → sempre 🔴 |
| Deduplicação (`event_id` igual no Pixel e CAPI) | ausente ou contagem dupla |
| **EMQ** (qualidade de correspondência) | < 6,0 🔴 · 6–7 🟡 · meta **≥ 7**, ideal 8+ |
| Chaves enviadas (e-mail, telefone, fbc, fbp, IP, user agent) | falta e-mail/telefone/fbc |
| Eventos de servidor vs navegador | servidor < **75%** do navegador |
| Meta × sistema do cliente (CRM/planilha) | **> 110%** = contagem dupla · **< 60%** = sinal perdido |
| Evento otimizado | otimizando micro-evento (PageView) em vez de Lead/Compra/Conversa |
| Volume por conjunto | < 25 eventos/semana (instável); flag **< 50 em 7 d** |
| Conversões offline | ainda na API Offline (descontinuada mai/2025) → CAPI com `action_source` |
| Janela de atribuição | fora de 7 d clique / 1 d visualização sem motivo; `7d_view`/`28d_view` saíram da API (out/2025) |
| WhatsApp sem página de obrigado | sem rastreio do clique → skill `rastreamento-whatsapp-meta` |

## Bloco 2 · Estrutura (10%)
Objetivo bate com o negócio (não usar Tráfego quando a meta é lead) · poucas campanhas bem financiadas (cada conjunto precisa de volume) ·
separação topo / remarketing / teste · nomenclatura padrão · **categoria especial** (crédito, emprego, moradia) quando exigido.

## Bloco 3 · Públicos (15%)
Topo ≥ 200 mil pessoas · remarketing ≥ 1.000 · sobreposição (ver §2) · **exclusões** de quem já converteu por lista (exclusão por interesse acabou em mar/2025) ·
públicos personalizados (site, CRM — correspondência 40–70% é normal, engajamento: só capta da criação em diante) ·
semelhante a partir de boas sementes (compradores, leads qualificados), começar 1% · Advantage+ testado quando o sinal é forte.

## Bloco 4 · Criativos (20%)
Frequência **no criativo** > 4 · CTR −20% vs média de 7 d · CPC subindo junto com CTR caindo (fadiga confirmada) ·
**menos de 6 anúncios ativos** numa campanha com gasto relevante (respeitando o teto do motor em verba baixa) ou **um anúncio com > 60% do gasto** ·
variedade de formato (estático, vídeo, carrossel, Reels) · proporção 4:5 e 9:16 · gancho nos 3 primeiros segundos e legenda (85% assiste sem som) ·
texto principal > 125 caracteres corta · mesmo criativo > 30 dias no topo (renovar a cada 7–14 d com verba alta) · LP lenta (> 3 s) ou mensagem diferente do anúncio.

## Bloco 5 · Aprendizado (10%)
> 20% do gasto em fase de aprendizado · edições que reiniciam (verba > 20%, público, criativo trocado, lance) ·
5+ conjuntos em aprendizado limitado → consolidar em 2–3.
O que **não** reinicia: adicionar anúncio novo sem tirar o antigo, ajuste < 20%, pausar dentro do conjunto.

## Bloco 6 · Verba e lance (15%)
Distribuição 60/30/10 (vencedores / escala / testes) ou 80/20 do motor · "maior volume" sem trava quando há meta de CPA ·
verba insuficiente para o evento (subir verba ou otimizar evento mais alto) · um conjunto com 90%+ da verba · degraus > 20% ·
CPM subindo sem melhora (a Meta subiu ~9% o preço médio em 2025 — parte da alta é mercado).
**Escalar** campanha com CPR **20%+ melhor** que a média e volume (≥ 50 resultados ou ≥ 30× a meta gasta), em degraus de 20% a cada 3+ dias.
**Cortar** campanha **50%+ pior** que a média, com volume.

## Bloco 7 · Medição (5%)
Janela padrão documentada · Experiência Instantânea não conta mais como visualização de LP (jun/2025) · algum teste de incrementalidade/lift quando a verba permite.

## Nota de saúde
Nota de cada bloco 0–10 × peso → total. **8–10 saudável · 6–7,9 otimizar · 4–5,9 problemas sérios · < 4 crítico.**

## Formato de entrega
```
## Auditoria Meta Ads — <cliente> — <período>
### Nota: X,X/10 — <faixa>
### Crítico (corrigir já)
1. **<problema>** — <dado> — ICE: I×C×E = N
   - Ação: … · Impacto esperado: …
### Otimizar (2 semanas)
…
### Funciona (manter)
…
### Plano de 30 dias
| Prioridade | Ação | ICE | Prazo | Quem |
```
Toda ação de campanha vira proposta no `motor-de-decisao-meta` (sim escrito).
