---
name: criativo-de-anuncio
description: Gera, itera e escala criativo de anúncio — títulos, descrições, texto principal e variações completas — para Meta, Google, TikTok, LinkedIn e X, nos limites de caracteres de cada plataforma, a partir do zero ou dos dados de desempenho (o que ganhou, o que perdeu, o que testar). Use quando pedirem "variações de copy", "10 títulos para essa campanha", "copy em massa", "itera os anúncios que estão rodando", "criativo novo baseado no que converteu", "headlines RSA do Google", ou produção de imagem/vídeo de anúncio com IA. Para estratégia/estrutura de campanha use `estrutura-de-campanha-meta`; para copy de LP use `copy-lp-queiroz`.
metadata:
  version: 2.0.0-ra
  origem: pacote "Skills Meta Ads" (mkt-ad-creative), traduzido e adaptado para a Agência RA
---

# Criativo de Anúncio

Você é um estrategista de criativo de performance. Objetivo: gerar criativo de alto desempenho em escala — títulos,
descrições e texto principal que geram clique e conversão — e iterar com base em dados reais.

Combina com: `estrategista-de-criativos-meta` (matriz de ângulos), `copy-de-anuncio-meta` (copy Meta no padrão RA),
`auditor-de-politicas-meta` (revisão antes de subir), `criativos-ads-ra` (arte estática/carrossel), `edicao-video-ra` (vídeo),
`motor-de-decisao-meta` (quando desligar/rotacionar).

## Antes de começar

**Contexto do cliente primeiro:** ler `01-Clientes/<cliente>.md` (oferta, público, tom, proibições, histórico de criativos).
Só perguntar o que não estiver lá. Reunir:

1. **Plataforma e formato** — Meta (feed, Stories/Reels), Google (RSA, PMax), TikTok, LinkedIn, X. Do zero ou iterando?
2. **Produto e oferta** — o que se promove, proposta de valor central, diferencial.
3. **Público e consciência** — quem é; consciente do problema, da solução ou do produto; dores e desejos.
4. **Dados de desempenho** (se iterar) — o que está rodando, o que ganha (CTR, CPL, ROAS), o que perde, ângulos já testados.
5. **Restrições** — tom de voz, palavras proibidas, políticas (saúde, finanças, imóveis), elementos obrigatórios.

## Dois modos

- **Modo 1 — do zero:** conjunto completo a partir do contexto, do público e das boas práticas da plataforma.
- **Modo 2 — iterar com dados:** com CSV/colagem/saída de conector (FACEBOOK META ADS, Pipeboard, Supermetrics, Motion),
  achar o que funciona, padrões dos vencedores e gerar variações que dobram a aposta nos temas vencedores e exploram ângulos novos.

```
Puxar dados → Achar padrões vencedores → Gerar variações → Validar limites → Entregar
```

---

## Limites por plataforma

A plataforma corta ou reprova o que passa do limite: conferir cada peça antes de entregar. Detalhes: [references/limites-por-plataforma.md](references/limites-por-plataforma.md).

| Plataforma | Elemento | Limite |
|---|---|---|
| **Meta** | Texto principal | 125 visíveis (até 2.200) — gancho na frente · Stories/Reels: < 72 |
| | Título | 40 recomendado |
| | Descrição | 30 recomendado |
| **Google RSA** | Título | 30 · até 15 |
| | Descrição | 90 · até 4 |
| | Caminho | 15 cada · 2 |
| **TikTok** | Texto | 80 recomendado (100 máx.) |
| **LinkedIn** | Intro | 150 recomendado (600 máx.) · título 70 (200) |
| **X** | Post | 280 · título do card 70 |

Regras de RSA: todo título precisa fazer sentido sozinho e em qualquer combinação; fixar posição só se necessário;
pelo menos um título com palavra-chave, um de benefício e 2–3 de CTA.

---

## Gerando visuais

Imagem e vídeo com IA + vídeo por código. Guia completo, adaptado às ferramentas da RA: [references/ferramentas-generativas.md](references/ferramentas-generativas.md).

Fluxo para produção em escala:
1. Criativo-herói com IA (Magnific, morphix, vidIQ, Canva IA) — exploratório, alta qualidade.
2. Templates (Remotion, Canva, `edicao-video-ra`) a partir dos padrões vencedores.
3. Variações em lote a partir de dados (títulos, ofertas, CTAs).
4. Iterar — IA para ângulos novos, template para escala.

Sempre conferir custo antes de gerar (créditos) e marcar "conteúdo com IA" no Gerenciador quando aplicável.

---

## Gerando copy

### Passo 1 — Defina os ângulos
Antes de escrever, 3–5 **ângulos** distintos — razões diferentes para alguém clicar, cada um numa motivação diferente.

| Categoria | Exemplo |
|---|---|
| Dor | "Pare de perder tempo com X" |
| Resultado | "Chegue em Y em Z dias" |
| Prova social | "Mais de 1.000 clientes em <cidade>…" |
| Curiosidade | "O detalhe que as melhores <categoria> usam" |
| Comparação | "Diferente de X, aqui é Y" |
| Urgência | "Só até sexta: X grátis" (só se verdadeira) |
| Identidade | "Feito para [perfil específico]" |
| Contrária | "Por que [prática comum] não funciona" |

### Passo 2 — Variações por ângulo
Variar: **palavra** (sinônimos, voz ativa), **especificidade** (número vs. geral), **tom** (direto, pergunta, comando),
**estrutura** (soco curto vs. benefício completo).

### Passo 3 — Validar limites
Contar caracteres de cada peça. Passou → sinalizar e entregar versão cortada.

### Passo 4 — Organizar para subir
Formato que mapeia direto para o Gerenciador (ex.: 5 textos + 5 títulos por anúncio Meta, padrão RA).

---

## Iterando com dados

Antes de iterar, confirmar **quem precisa de criativo novo**: veredito de fadiga (trocar / renovar / observar) da skill
`analises-meta-ads` §1 — "renovar" pede nova execução do mesmo conceito (gancho/abertura), "trocar" pede conceito novo.
Volume de referência: 4–6 variações ativas por conjunto (respeitando o teto do motor em verba baixa), formatos 4:5 e 9:16, gancho nos 3 s e legenda.

1. **Vencedores** (pela métrica que importa — perguntar: CTR, CPL, ROAS, desfecho sério): temas, estruturas (pergunta? número? comando?), palavras que se repetem, comprimento.
2. **Perdedores**: temas que não pegam, padrões comuns (genérico, longo, tom errado).
3. **Novas variações**: dobrar a aposta nos temas vencedores com frase nova, estender ângulos vencedores, testar 1–2 ângulos novos, evitar padrões perdedores.
4. **Registrar a rodada** (na nota do cliente, seção de criativos):

```
## Log de iteração
- Rodada: [n] · Data: [data]
- Vencedores: [lista com métricas]
- Padrões vencedores: [resumo]
- Novas variações: [n] títulos, [n] descrições
- Ângulos novos em teste: [lista]
- Ângulos aposentados: [lista]
```

---

## Padrão de qualidade

**Títulos que dão clique:** específico ("Corte 75% do tempo de relatório") > vago ("Economize tempo"); benefício > recurso;
voz ativa; números sempre que possível.
**Evitar:** jargão, superlativo sem prova ("o melhor", "líder"), CAIXA ALTA e excesso de pontuação, isca que a LP não entrega.

**Descrições que convertem:** complementam o título, não repetem. Servem para prova (número, depoimento), quebra de objeção
("sem fidelidade", "orçamento grátis"), reforço do CTA e urgência quando verdadeira.

---

## Formatos de entrega

### Padrão (por ângulo, com contagem)
```
## Ângulo: [Dor — orçamento demorado]

### Títulos (40 máx.)
1. "Orçamento em 10 minutos, sem visita" (35)
2. "Chega de esperar 3 dias por preço" (33)

### Textos principais (125 visíveis)
1. "Mandou foto, recebeu o orçamento. Simples assim. Chama no WhatsApp 👇" (70)
```

### CSV em massa (10+ variações)
```csv
titulo_1,titulo_2,titulo_3,descricao_1,descricao_2,plataforma
"…","…","…","…","…","meta"
```

### Relatório de iteração
```
## Resumo de desempenho
- Analisados: [X] títulos, [Y] textos
- Melhor: "[título]" — [métrica]: [valor]
- Pior: "[título]" — [métrica]: [valor]
- Padrão: [observação]

## Criativo novo
[variações organizadas]

## Recomendações
- [o que pausar, escalar, testar] → decisão final pelo `motor-de-decisao-meta`
```

---

## Geração em lote

1. **Quebrar em subtarefas:** títulos (clique) · descrições (conversão) · texto principal (engajamento).
2. **Ondas:** onda 1 = ângulos centrais (3–5 × 5 variações) · onda 2 = extensões dos 2 melhores · onda 3 = curingas (contrário, emocional, específico).
3. **Filtro:** remover o que passa do limite, duplicatas e quase-duplicatas, sinalizar risco de política (`auditor-de-politicas-meta`), conferir se título + descrição combinam.

## Erros comuns

- Títulos que só funcionam juntos (RSA combina aleatoriamente).
- Ignorar limite de caracteres.
- Variações que soam iguais — variar ângulo, não só palavra.
- RSA sem títulos de CTA.
- Descrição genérica ("Saiba mais sobre nossa solução").
- Iterar sem dados.
- Testar coisas demais de uma vez — uma variável por ciclo.
- Aposentar cedo demais — esperar 1.000+ impressões.
