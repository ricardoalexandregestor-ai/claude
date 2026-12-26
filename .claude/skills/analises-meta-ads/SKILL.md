---
name: analises-meta-ads
description: Auditoria completa e análises numéricas de contas Meta Ads (Agência RA), só leitura — saúde da conta com nota 0–10 e plano priorizado por ICE, fadiga de criativo, sobreposição de público, diagnóstico de CPA/CPL (o que puxou o custo), anomalias, ritmo de gasto (pacing), verba desperdiçada, frequência ideal e resumo semanal. Use quando pedirem "audita a conta", "por que o CPL subiu", "esse criativo cansou?", "tem público brigando?", "vai estourar a verba do mês?", "onde estou queimando dinheiro", "frequência ideal", "resumo da semana", ou colarem um relatório do Gerenciador. Recomenda; nunca executa.
---

# Análises e Auditoria · Meta Ads (Agência RA)

Somente leitura. A skill **diagnostica e recomenda**; qualquer mudança (pausar, verba, público) vai para o
`motor-de-decisao-meta` como proposta e só acontece com **"sim" escrito** do Ricardo.

Fontes: síntese PT-BR dos pacotes públicos `marketing-skills` (irinabuht12-oss, MIT), `metaflow-marketing-skills`
(MIT) e `claude-ads` (MIT), apresentados na página "Skill Ads" (@ralph.ecom). Sem conector de terceiros (Ryze etc.).

## De onde vêm os dados (nesta ordem)
1. **Relatório colado/exportado** do Gerenciador (CSV/print) — o jeito mais seguro, e o ponto de partida recomendado.
2. Conector **FACEBOOK META ADS** (oficial) → Pipeboard (se o limite semanal renovou) → Supermetrics (`data_query`, FA) → Motion (criativos).
3. `motor-de-decisao-meta/scripts/ads.py insights` (API direta, no notebook).
Antes de qualquer análise: conferir a nota do cliente em `01-Clientes/<cliente>.md` (meta de CPL/TCPL, verba do mês, regras).

## Regras de leitura (valem para todas as análises)
- **Moeda**: R$. Os limiares em dólar das fontes foram convertidos para "múltiplos da meta" ou valores em R$ proporcionais à carteira (contas locais de R$ 20–150/dia).
- **Portão de amostra**: não julgar anúncio com < 1.000 impressões ou gasto < 2× TCPL (regra do motor). Abaixo disso: "dados insuficientes".
- **Janelas**: usar dias completos; o dia de hoje e os últimos dias com atraso de conversão ficam fora.
- **Aprendizado**: conjunto com < 7 dias ou editado há pouco → anotar e **adiar o veredito**.
- **Separar mercado de conta**: antes de culpar o criativo, ver se a conta inteira mudou igual (CPM subiu para todos = leilão, não fadiga).
- **Mostrar a conta**: todo número com período, fonte e fórmula. Estimativa é marcada como estimativa.
- Conferir os números no Gerenciador antes de levar ao cliente.

## Cardápio de análises

| Pergunta | Análise | Detalhe |
|---|---|---|
| "Como está a conta?" (mensal/onboarding) | **Auditoria completa** (7 blocos, nota 0–10, ICE) | `references/auditoria-conta.md` |
| "Esse criativo cansou?" | **Fadiga** (melhor janela de 7 d vs últimos 7 d) | `references/analises.md` §1 |
| "Meus conjuntos brigam entre si?" | **Sobreposição de público** | §2 |
| "Por que o CPL/CPA subiu?" | **Diagnóstico de CPA** (CPM × CTR × conversão) | §3 |
| "Aconteceu algo estranho?" | **Anomalias** (z-score 14 d + quebras duras) | §4 |
| "Vou estourar / sobrar verba?" | **Pacing** do mês | §5 |
| "Onde estou queimando dinheiro?" | **Verba desperdiçada** (60 d) | §6 |
| "Qual a frequência ideal?" | **Faixas de frequência** | §7 |
| "Resumo da semana" | **Resumo semanal** (máx. 5 problemas, 3 vitórias) | §8 |
| Prompts prontos para colar | Auditoria, campanha-rascunho, relatório | `references/prompts-prontos.md` |

## Árvore rápida de diagnóstico (sintoma → por onde começar)

| Sintoma | Causa mais provável | Começar por |
|---|---|---|
| CPL subindo há 2–4 semanas | fadiga de criativo | §1 Fadiga |
| CPL subindo, frequência normal | leilão mais caro (CPM) ou concorrência | §3 Diagnóstico de CPA |
| Conjuntos em "aprendizado limitado" | muitos conjuntos pequenos ou sinal fraco | Auditoria bloco 5 (consolidar) |
| Entrega caiu de repente | reprovação, pagamento, categoria especial | Alertas do motor + status da conta |
| Cliques estáveis, conversões caíram | **rastreamento** (Pixel/CAPI/WhatsApp) | Auditoria bloco 1 |
| CPL ótimo mas não escala | público saturado ou degraus grandes de verba | §7 Frequência + regra dos 20% |
| Remarketing pior que topo | público < 1.000 ou queimado | Auditoria bloco 3 |

## Saída padrão
1. **Veredito em 1 linha** (ex.: "2 criativos para trocar, conta saudável no resto").
2. Tabela com os números que sustentam o veredito.
3. **Até 3 ações**, cada uma com: o quê, onde (ID + nome), impacto esperado, risco. Ordenar por ICE (Impacto × Confiança × Facilidade, 1–10 cada).
4. O que **não** dá para concluir com os dados atuais e o que pedir.
5. Se houver ação de dinheiro/campanha: "Proposta para o motor — aguardando sim".

Registrar o resultado na nota do cliente (`## Histórico`) e no diário do dia.
