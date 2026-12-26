# 5 · Orçamento — {{CLIENTE}}

> Regras na skill `motor-de-decisao-meta` → `references/orcamento.md`.

- **Verba mensal do cliente:** R$ · paga por: (cartão/boleto do cliente na Meta)
- **Impostos por cima (~12–14%):** sim/não
- **Verba diária:** R$ = mensal ÷ 30,4 ÷ (1 + impostos)
- **Divisão:** teste % / escala %
- **Semanas:** sem 1 … · sem 2 … · sem 3–4 …
- **Teto de segurança** (`ADS_MAX_DAILY` no `.env`): R$
- **Limite de gastos da conta** na Meta: R$
- **Gatilhos:** 🟡 aviso em R$ · 🔴 parada em R$

## Aprovação
- [ ] "sim" do Ricardo em · [ ] cliente informado em
