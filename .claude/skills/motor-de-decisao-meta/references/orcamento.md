# Orçamento — do mensal do cliente ao diário

## Mínimo

Abaixo de ~**R$ 1.500/mês** de mídia (fora o fee da agência) os números não saem da amostra para um serviço mensal
de captação: no caso de referência, €350/mês → €11,50/dia → no máximo 3 anúncios, primeira decisão só no dia 14.
Serve para teste, não para gestão mensal. Para negócio local com WhatsApp e CPL baixo o mínimo pode cair — validar
com o histórico do cliente (`gestao-trafego-ra`).

## Do mensal ao diário

```
diário = (mensal ÷ dias do mês) ÷ (1 + impostos/taxas que a Meta soma por cima)
```

- No Brasil a Meta cobra impostos **por cima** da verba (ISS/PIS/COFINS ~ 12–14%, conforme o modo de pagamento e a NF).
  Se o cliente tem um valor fechado de "gasto total", descontar antes. Conferir na primeira fatura.
  (No caso europeu era a taxa DST: IT/FR/ES +3%, UK +2%, AT/TR +5%.)
- Arredondar **para baixo** até o real inteiro.
- Exemplo: R$ 3.000/mês com ~13% de imposto → 3000 ÷ 30 ÷ 1,13 ≈ 88,50 → **R$ 88/dia**.

## Tetos (cinto e suspensório)

| Teto | Onde | Valor |
|---|---|---|
| Limite de gastos da conta | Meta, o Ricardo define | verba mensal + ~2% |
| `ADS_MAX_DAILY` | `.env` do cliente, aplicado pelo ads.py | diário planejado × 1,5, arredondado |
| Gatilho de "sim" | nota do cliente | acima do diário planejado precisa de "sim" escrito |

A Meta pode gastar até **+75%** da verba diária num dia (semana ≤ 7×).
O limite da conta é o único freio que a Meta respeita ao centavo.

## Divisão teste / escala

| Diário | Estrutura |
|---|---|
| < R$ 60/dia | **1 campanha, 1 conjunto, 3 anúncios.** Sem divisão: dividir abaixo de ~R$ 20/conjunto fragmenta o aprendizado |
| R$ 60–150/dia | 1 conjunto de prospecção + remarketing opcional a ~R$ 20/dia (públicos criados no Gerenciador) |
| > R$ 150/dia | **80% escala** (anúncios provados) / **20% teste** (conceitos novos), conjuntos separados |

Remarketing só quando o público quente é grande o bastante para gastar. Campanha de marca/seguidores só se a verba
aguenta **por cima** do mínimo de captação (no caso: criada, nunca ligada). Para funil completo 70/20/10, ver `matheus-zappiello`
e `estrutura-campanha-funil`.

## As 4 semanas

| Semana | O quê | Ações permitidas |
|---|---|---|
| **1** (d1–7) | 3 anúncios, 3 ângulos, pelo menos 1 Reels. **Ninguém mexe** | só pausar reprovado ou hook < 15% após gasto mínimo |
| **2** (d8–14) | d7: checagem de fair-share. d14: **primeira decisão real**. Entram 1–2 criativos da semana 2 no lugar dos desligados | desligar / rotacionar |
| **3** (d15–21) | Só o que funcionou. Escalar se todas as condições do motor forem verdadeiras | +20%, depois 5 dias sem mexer |
| **4** (d22–fim) | Ritmo até o limite. Preparar a revisão e o conteúdo do próximo mês | manter / rotacionar |

Ritmo de gasto: no fim de cada semana, gasto ≈ 25/50/75/100% da verba mensal.
Se estiver correndo mais rápido, avisar *antes* de bater o limite.

## Regra dos +20%

- Um aumento de verba por conjunto: **máx. +20%**, depois **5 dias** sem mexer. O `ads.py budget` recusa acima de +20% e acima de `ADS_MAX_DAILY`.
- Nunca +30% de uma vez. Subir o teto do motor exige "sim" escrito + edição do `.env`.
- Volta atrás: se depois de escalar o CPL qualificado passa de 1,5× TCPL → −20/30% na hora, 2 semanas estáveis, depois tentar de novo com +10%.
- Redução não reinicia o aprendizado como um aumento grande, mas continua sendo mexer em dinheiro: "sim" escrito.

## Gatilhos de parada

O cliente pode querer gatilhos intermediários (no caso: €200, depois €250). Ficam na nota do cliente em dois níveis:
- 🟡 **aviso prévio** em gatilho − ~1 dia de verba;
- 🔴 **gatilho**: alerta claro para o Ricardo; a campanha **não** é desligada pelo agente — espera o "sim" de quem aprova.
