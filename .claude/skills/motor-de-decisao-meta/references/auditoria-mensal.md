# Auditoria mensal — Meta Ads

Checklist reduzido para o relatório de fim de mês. Inspirado na matriz Meta M01–M32 de `AgriciDaniel/claude-ads` (MIT),
ajustado para captação de leads (formulário instantâneo ou WhatsApp).

**Status:** `ok` · `falha` · `sem-prova` · `n/a`.
**`sem-prova` quando falta evidência**, nunca `ok` por dedução. Não derruba a nota, mas é escrito com o que falta para fechar.
`n/a` só com o motivo (ex.: "só formulário instantâneo, sem site").

Prova = saída de comando/conector (status, números, `leads.csv`) ou print do Ricardo, com data. Cita-se ao lado do status.

---

## Rastreamento

| # | Checagem | ok se | prova |
|---|---|---|---|
| T1 | Pixel/dataset | instalado no domínio e recebendo `Lead` nos últimos 7 d · `n/a` se só formulário | Gerenciador de Eventos (print) |
| T2 | API de Conversões | ativa, deduplica `event_id` com o pixel · `n/a` como T1 | Gerenciador de Eventos |
| T3 | Domínio verificado | o domínio do link está verificado na BM | Segurança da marca (print) |
| T4 | Conversão definida | "lead qualificado" escrito na nota do cliente + TCPL numérico | nota do cliente |

## Conta

| # | Checagem | ok se | prova |
|---|---|---|---|
| A1 | Conta saudável | ATIVA, forma de pagamento, limite definido, IG conectado | status |
| A2 | Gasto dentro do plano | gasto ≤ verba do mês, nenhum dia acima de `ADS_MAX_DAILY` × 1,75 | números por campanha + `api-log.md` |
| A3 | Toda ação com "sim" | todo POST no `api-log.md` tem "sim" correspondente no histórico | os dois logs |
| A4 | Anúncios reprovados | 0 `DISAPPROVED` / `WITH_ISSUES` em aberto | ad-status |

## Criativos

| # | Checagem | ok se | prova |
|---|---|---|---|
| C1 | Variedade de formato | pelo menos 2 formatos ativos no mês, pelo menos 1 vídeo 9:16 | status + TOML |
| C2 | Variedade de ângulo | pelo menos 3 ângulos testados no mês | TOML / matriz de ângulos |
| C3 | Fadiga | nenhum anúncio ativo com freq > 2,5 (frio) ou CTR −20% do pico sem substituto pronto | números 7 d vs 30 d |
| C4 | Gancho | todo vídeo ativo com hook% ≥ 15 | números |
| C5 | Concentração | nenhum anúncio > 80% dos leads **sem** variação na fila (no caso: A3 com 86%, nenhuma variação produzida) | números + fila |
| C6 | Substitutos | 1–2 criativos prontos, pausados | status |
| C7 | Regras de conteúdo | promessas comprováveis, aviso de IA, sem preço se proibido | `auditor-de-politicas-meta` |

## Formulário e leads

| # | Checagem | ok se | prova |
|---|---|---|---|
| L1 | Formulário | Maior intenção + URL de privacidade acessível + ≥ 1 pergunta de qualificação | TOML + abrir a URL |
| L2 | Sinal do formulário | nenhuma opção escolhida por > 80% (no caso: "As duas" 88/101 → falha) | `leads.csv` |
| L3 | Leads sem contato | 0 em open-leads | open-leads |
| L4 | Tempo de resposta | mediana `contatado_em − recebido` ≤ 1 h | `leads.csv` |
| L5 | Canal certo | quem pediu WhatsApp/ligação foi contatado por esse canal ≥ 80% | `leads.csv` |
| L6 | Desfechos registrados | ≥ 80% dos leads contatados há > 3 d têm desfecho | `leads.csv` |
| L7 | Qualidade | `ligacao`+`serio`+`visita` ≥ 5% dos leads · `sem-prova` se L6 falha | `leads.csv` |

---

## Formato no relatório

```
Auditoria AAAA-MM · 18 checagens · ok 11 · falha 3 · sem-prova 2 · n/a 2
FALHA L2 formulário sem sinal (88% "As duas") → incluir pergunta pronto/na planta
FALHA L5 WhatsApp pedido 24, contatado por WhatsApp 1 → regra de resposta
SEM-PROVA L7 qualidade: faltam desfechos em 64 leads → registrar a partir de agora
```

`falha` primeiro, cada uma com **uma** ação. Depois os `sem-prova` com o que falta. Os `ok` só como contagem.
