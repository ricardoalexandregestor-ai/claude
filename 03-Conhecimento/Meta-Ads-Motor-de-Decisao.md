---
tags: [conhecimento, meta-ads, metodo]
fonte: pacote "Skills Meta Ads" (Drive compartilhado, pasta meta-ads) — extraído em 2026-12-10
---

# Meta Ads — Motor de Decisão (resumo do pacote "Skills Meta Ads")

Pacote de 3 skills + script Python recebido em 10/12/2026. Instalado e adaptado para a Agência RA (R$, Brasil, WhatsApp):

| Skill | Para quê |
|---|---|
| `motor-de-decisao-meta` | rotina mensal de uma conta: orçamento → setup → lançamento → leitura diária com 1 proposta → fechamento e auditoria |
| `criativo-de-anuncio` | títulos/textos/variações em escala, do zero ou iterando com dados; guia de IA de imagem/vídeo/voz |
| `extrator-anuncios-concorrentes` | Biblioteca de Anúncios dos concorrentes → padrões → ângulos |

Script: `.claude/skills/motor-de-decisao-meta/scripts/ads.py` (API direta da Meta, sem MCP; cria tudo pausado; recusa
verba > +20% e acima do teto). Pasta de operação do cliente **fora do vault**: `C:\Users\Usuario\agencia-ads\<cliente>\06-ads\`.

## As regras que valem ouro

- **Portão:** não julgar anúncio com < 1.000 impressões ou gasto < 2× TCPL. Usar janela de 7 dias.
- **TCPL** = custo por lead **qualificado**. 1º mês: 10× o CPL alvo. Depois: CPL qualificado real × 0,8. Sem TCPL escrito, não decide.
- **Teto de anúncios ativos** = verba diária × 14 ÷ (2 × TCPL). Mais anúncios que isso = alguns morrem de fome.
- **Fair-share no dia 7** = (verba ÷ anúncios) × 7 × 0,5. Gastou menos = a Meta descartou → trocar.
- **DESLIGAR**: hook < 15% · 0 lead após 3× CPL alvo · abaixo do fair-share no d7 · CPL > 1,5× alvo 3 dias seguidos.
- **ROTACIONAR**: freq > 2,5 · CTR −20% do pico em 7 d · CPL +40% em 2 semanas → variação do mesmo conceito (gancho novo).
- **ESCALAR** (+20%, depois 5 dias parado): CPL ≤ alvo 2 semanas · freq < 2,5 · ≥ 1 lead sério · substitutos prontos · limite aguenta.
- **MANTER** é decisão. Escreve o porquê mesmo assim.
- Acima de ~R$ 150/dia: 80% escala / 20% teste em conjuntos separados.
- Semana 1: no máx. 3 anúncios, 1 Reels, **ninguém mexe 7 dias**. Primeira decisão real no dia 14.
- A Meta pode gastar +75% da diária num dia. Verba em centavos na API, gasto em reais nos insights.

## A lição principal do caso

Cliente europeu: €242, 101 leads, CPL €2,40 (10× abaixo do benchmark)… e **0 lead qualificado**.
Respostas por e-mail para quem pediu WhatsApp, leads esperando 10–43 h, formulário sem pergunta que qualifique (88% marcaram "as duas").
**CPL baixo ≠ campanha boa. A pergunta é sempre: o gargalo está antes ou depois do lead?**
Para a RA: registrar desfecho de cada lead desde o dia 1, responder no WhatsApp em até 1 h, 1 pergunta de qualificação.

Também: o Reels fez 86% dos leads (carrossel frio morreu de fome) e cortar a Itália sem dado de qualidade subiu o CPM 40%.

Detalhes: skill `motor-de-decisao-meta` → `references/licoes-do-caso.md`.

## Ligações
- [[CLAUDE]] · [[99-Setup/03-Skills-e-Conectores]] · [[Meta-Contas-Status]]
