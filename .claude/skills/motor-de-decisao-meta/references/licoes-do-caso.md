# Lições do caso de referência — Meta Ads, set–out/2026

Primeiro cliente operado com o `ads.py` (cliente real, anonimizado, do autor original do pacote). Só fatos dos relatórios,
logs, TOMLs e do `leads.csv` da campanha. Valores em euro, como no original.

Produto: duas casas na planta (alvará aprovado, ainda a construir) no exterior.
Público: norte da Europa + França. Um responsável do lado do cliente.

---

## 1 · Resultados

**Em 12/10 (dia 19):** €221,53 · 90 leads · **CPL €2,46** · 14.964 impressões · 13.211 alcance · 729 cliques ·
**CTR de link 4,87%** · **CPM €14,80**.

**Fechamento 14/10 (dia 21):** €242,43 · 101 leads · **CPL €2,40** · CPM €14,49 · 16.735 impressões ·
frequência média 1,79 · €11,54/dia em média. Todos os 101 leads contatados.

Estimativa antes do lançamento (benchmark do setor): CPL €15–60, CPM €8–20.
Resultado: **CPL ~10× abaixo** do benchmark, CPM dentro da faixa.

### Por criativo (101 leads)
| Anúncio | Leads | Observação |
|---|---|---|
| **A3 Reels 9:16 "a ilha e as casas"** (39 s) | 86 | **86% dos leads no dia 13**, ~85% no fechamento. Hook 93–95%, CTR 7–9%, freq 1,2–1,4 a campanha inteira: nunca queimou |
| A8 Reels tour (24,5 s) | 10 | entrou em 03/10, CPL €2,5–4,5 |
| A1 carrossel 6 cards | 4 | CPL €3,22, parou de entregar, desligado 03/10 |
| A4 carrossel de desenhos | 1 | €1,82 / 165 impr em 7 d: a Meta não entregava. Pausado 08/10 |
| A2 post vertical (carrossel 2 cards) | 0 | €5 gastos, CTR 2,5%, desligado 28/09 |
| A5 A6 A7 | — | nunca ligados |

**Lição:** o Reels ganha sozinho. Carrossel para público frio, com 3 anúncios a €11,50/dia, morre de fome diante do anúncio que a Meta prefere.

### Por país (fechamento)
| País | Gasto | Leads | CPL |
|---|---|---|---|
| FR | €94,46 | 42 | €2,25 |
| IT (fora desde 28/09) | €24,61 | 17 | **€1,45** |
| DE | €39,30 | 15 | €2,62 |
| SE | €30,08 | 14 | €2,15 (CTR 12% no d13) |
| NL | €31,57 | 7 | €4,51 |
| CH | €22,42 | 6 | €3,74 |

**Itália cortada em 28/09** (para jogar peso no norte): CPM de ~€13 para €16–18 (**+40%**), leads/dia de 8–12 para 1–7.
Decisão tomada sem dado de qualidade por país: não se sabia se os italianos eram piores.

### Plataforma
Instagram 65 leads · Facebook 36. No d13: CPL IG €2,34, FB €2,53.

### Seguidores (efeito colateral, sem campanha de marca)
IG 366 → 408 (+42, ~+11%). FB ~0.

### Qualidade — o ponto cego
- Desfechos registrados só **a partir de 06/10** (as colunas foram criadas nesse dia).
- No fechamento: 36 `respondeu`, 1 `sem-interesse`, 64 sem desfecho. **0 de 101 classificados como sério/ligação/visita.**
- A única qualificação por telefone: procuravam casa **pronta**, não projeto na planta.
- Formulário: "Qual casa?" → `As duas` 88 de 101 (a resposta padrão, sinal zero).
- Contato preferido: e-mail 76 · WhatsApp 24 · ligação 1. Mas os retornos foram **99 por e-mail**: quem pediu WhatsApp (o grupo mais quente) recebeu e-mail.
- Tempo de resposta: meta de 1 h, perdida várias vezes (leads esperando 10–43 h).

**Lição:** CPL muito baixo ≠ campanha de sucesso. A partir do dia 7 o gargalo estava depois do lead (resposta,
qualificação), não no volume. O relatório diário disse isso por uma semana e propôs *manter, não escalar*: correto.

---

## 2 · Categoria especial (HOUSING) — restrições

- Obrigatória para imóvel à venda/aluguel com público na UE, **inclusive** campanha de marca. (No Brasil, verificar a exigência vigente no Gerenciador para imóveis.)
- Bloqueados: **idade, gênero, lookalike**. O ads.py recusa `age_min/age_max/gender` com HOUSING.
- Interesses: só **Villa · Casa de férias · Investimento imobiliário · Busca de imóveis** passaram (testado). País de destino, luxo e viagem foram rejeitados.
- Públicos personalizados (engajamento de página/IG) permitidos, mas **só criados pelo Gerenciador**: via API a regra é rejeitada. O remarketing nunca começou por isso.
- `special_ad_category_country` = **países do público**, não do imóvel.
- Anúncios de imóvel ficam na Biblioteca de Anúncios: visíveis aos concorrentes.

---

## 3 · Erros de API e correções (já dentro do ads.py)

| Problema | Correção |
|---|---|
| Lead ad rejeitado sem link externo | `link` no topo do TOML (site/LP do cliente) |
| DSA (UE): beneficiário e pagador obrigatórios | `beneficiary` + `payer`; o validador bloqueia se faltar e o público for da UE |
| Criação de campanha rejeitada sem o flag de compartilhamento de verba | `is_adset_budget_sharing_enabled=false` sempre |
| Criativo reprovado com app em desenvolvimento | app em **modo Live** (precisa URL de privacidade) |
| Formulário não pode ser criado | a **página precisa aceitar os termos de lead ads** |
| Leads não podem ser lidos | permissão `leads_retrieval` adicionada depois, token regerado |
| Público de engajamento via API rejeitado | criar no Gerenciador, colar os IDs no TOML |
| Limite de requisições (17 / 613 / 80004) em conta nova | nova tentativa esperando 90 s × tentativa, 1,2 s entre escritas |
| PAGE_ID sumiu do `.env` (editor reescreveu) | o ads.py acha de novo via `me/accounts` se houver só uma página |
| `promoted_object` imutável em conjunto existente | `launch` atualiza só a segmentação |
| Reels subiram sem som | música editada (loudnorm −16 LUFS), anúncios recriados com áudio |
| Relançar em conjunto ativo | os anúncios voltam para revisão: só se necessário |
| Marcação "conteúdo com IA" | não exposta na API: à mão no Gerenciador, em cada anúncio |
| Fechamento agendado por cron de sessão | o cron morre com a sessão: precisa tarefa persistente ou fechamento manual |

---

## 4 · O formulário, v1 → v3

Tipo **Maior intenção** (`is_optimized_for_quality`), em inglês, com política de privacidade do cliente.

- **v1**: primeiro formulário, criado com o lançamento pausado.
- **v2**: texto final do cliente ("aprovado, pronto para construir"); nome, e-mail, telefone + casa, **orçamento, prazo**, contato preferido. Foi o que entrou no ar.
- **v3** (escolha do dono da agência): **orçamento e prazo removidos**, ficam casa + contato preferido. Os 7 anúncios recriados no v3 (aprendizado do anúncio reiniciou; o do conjunto, não).

Efeito: mais volume, sinal zero. No v2 os 2 leads do primeiro dia tinham orçamento e prazo preenchidos; no v3 toda a
qualificação foi para o primeiro contato, e o primeiro contato (e-mail) não qualificou.

---

## 5 · Verba e governança

- Limite da conta **€350** → **€11,50/dia** (350 ÷ 30) em vez dos €20/dia do plano.
- Campanha de marca (engajamento, €5/dia) criada pausada e **nunca ligada**: com essa verba, tirava dinheiro dos leads.
- Gatilhos de parada decididos pelo cliente no caminho: €200 → €250, com aviso prévio em €240. Regra: no gatilho **avisa, não desliga sozinho**.
- Fechamento com "sim" explícito do responsável do cliente.
- Delegação fina: duração/rotação de criativos pelo agente **dentro** do plano e da verba; países e verba acima do gatilho sempre com "sim".

---

## 6 · O que faríamos diferente

1. **Desfechos desde o dia 1.** Coluna de desfecho no `leads.csv` antes do "go", e quem responde marca na hora. Sem isso nenhuma decisão de região ou verba se sustenta.
2. **Responder no canal pedido.** WhatsApp → WhatsApp em até 1 h. Quem responde é decidido antes de ligar.
3. **Uma pergunta de qualificação no formulário**, não zero: menos volume, sinal real.
4. **Mensagem explícita sobre a condição real do produto** nos anúncios (ex.: "na planta"), para não atrair quem procura outra coisa.
5. **3 anúncios por vez, Reels primeiro.** Carrossel frio só como teste, não como base.
6. **Não cortar região sem desfecho por região.** A Itália custava 40% menos.
7. **Remarketing com públicos criados no Gerenciador no dia do setup**, não "depois".
8. **Reler o status antes de toda proposta**: desligar A4 foi proposto por dias depois de já estar pausado.
9. **Fechamentos e gatilhos em tarefa persistente**, não cron de sessão.
10. **Relatório final com a mesma estrutura desde o dia 1.**
