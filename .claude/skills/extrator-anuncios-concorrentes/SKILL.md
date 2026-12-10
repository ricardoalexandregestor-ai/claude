---
name: extrator-anuncios-concorrentes
description: Extrai e analisa os anúncios dos concorrentes nas bibliotecas de anúncios (Meta Ad Library, LinkedIn, TikTok) para entender quais mensagens, dores, ofertas e formatos estão funcionando, e transforma isso em ângulos para os anúncios do cliente. Use quando pedirem "o que meus concorrentes estão anunciando", "puxa a Biblioteca de Anúncios de X", "analisa os anúncios da concorrência", "referências de criativo do nicho", ou antes de planejar campanha/criativos de cliente novo.
metadata:
  origem: pacote "Skills Meta Ads" (util-competitive-ads-extractor), traduzido e adaptado para a Agência RA
---

# Extrator de Anúncios de Concorrentes

Extrai os anúncios dos concorrentes das bibliotecas de anúncios e analisa o que funciona — as dores que destacam,
os casos de uso, as ofertas e o copy/criativo que está pegando.

Combina com: agente `pesquisador`, `estrategista-de-criativos-meta` (vira matriz de ângulos), `criativo-de-anuncio`,
`copy-de-anuncio-meta`, comando `/pesquisa`.

## Quando usar

- Pesquisar estratégia de anúncio da concorrência · buscar inspiração · entender posicionamento do mercado
- Achar padrões de anúncio de sucesso e mensagens que funcionam · descobrir dores e casos de uso novos
- Planejar campanha com conceitos já provados (etapa 1 do roteiro de cliente novo: `motor-de-decisao-meta`)

## Como extrair (ferramentas da RA)

1. **Apify** (preferido, dados estruturados): `search-actors` com "facebook ads library" → `fetch-actor-details` (schema) →
   `call-actor` com a página/termo, país `BR`, status ativo → `get-dataset-items`. Guardar: texto, título, CTA, formato,
   data de início (anúncio rodando há muito tempo = provável vencedor), plataformas, link de destino, mídia.
2. **Motion** (`get_inspo_creatives`, `search_brands`, `get_inspo_brand_context`) quando a marca estiver na base de inspiração.
3. **Navegador** (Claude in Chrome / navegador interno): `facebook.com/ads/library/?country=BR&q=<termo>` para conferir e tirar prints.
4. **Supermetrics / Adspirer** (`competitor_ads_research`) como alternativa.

Proxy de desempenho (a biblioteca não mostra resultado): **tempo no ar**, **quantidade de variações do mesmo conceito** e
**repetição do ângulo** ao longo do tempo. Deixar claro no relatório que é inferência.

## O que a skill faz

1. **Extrai** os anúncios ativos (e, se possível, históricos).
2. **Salva** prints/links como referência (no Drive do cliente, nunca no vault — o repo é público).
3. **Analisa a mensagem**: dores, casos de uso, proposta de valor, oferta, prova.
4. **Categoriza** por tema, público ou formato.
5. **Acha padrões** de abordagem que se repetem.
6. **Explica** por que certos anúncios provavelmente performam.

## Pedidos típicos

```
Puxa todos os anúncios ativos de [concorrente] na Biblioteca de Anúncios
Analisa os anúncios de [empresa] focando em [dor]. Que dores eles destacam?
Extrai os anúncios destes 5 concorrentes: [lista]. Compara e diz o que funciona
Compara os anúncios de [concorrente] do trimestre passado com os de agora
```

## Formato de saída

```
# Análise de anúncios — [Concorrente]

## Visão geral
- Total: [n] ativos · rodando há mais tempo: [n dias]
- Temas principais: [tema] (x%), …
- Formatos: estático (x%), vídeo/Reels (y%), carrossel (z%)
- Padrões de CTA: "Chamar no WhatsApp", "Saiba mais", …

## Dores destacadas
1. **[Dor]** ([n] anúncios)
   Copy: "…"
   Por que funciona: …

## Padrões de criativo
### Padrão 1: [ex.: antes/depois]
- Como é · em quantos anúncios · por que é claro

## Copy que está funcionando
Melhores títulos:
1. "…" → por quê
Padrões de texto: frases curtas, resultado > recurso, números específicos…

## Pistas de público
- [segmento]: [ângulo usado]

## Recomendações para o cliente
1. **Testar [ângulo]** → evidência
2. **[formato]** → evidência
3. **Lacuna**: o que ninguém está dizendo (oportunidade de diferenciação)

## Fontes
- links da biblioteca, data da coleta
```

Depois: levar os ângulos para `estrategista-de-criativos-meta` (matriz) e registrar o resumo (sem prints) em
`01-Clientes/<cliente>.md` → seção de concorrência.

## O que se aprende

- **Mensagem:** que problemas enfatizam, como se posicionam, propostas de valor, segmentos de público.
- **Criativo:** estilos visuais, vídeo vs. estático, cores e marca, layouts.
- **Copy:** estrutura de título, padrões de CTA, tamanho e tom, gatilhos emocionais.
- **Estratégia:** campanhas sazonais, lançamentos, ofertas, remarketing.

## Boas práticas

**Legal e ético:** ✓ só pesquisa e inspiração · ✓ não copiar anúncio · ✓ respeitar propriedade intelectual ·
✓ usar os insights para criativo original · ✗ não plagiar copy nem roubar design.

**Análise:** procurar padrões que se repetem · acompanhar ao longo do tempo (salvar mensalmente) · testar hipóteses adaptadas
à marca · segmentar por público · comparar plataformas (Meta ≠ LinkedIn) · olhar concorrentes adjacentes também.

## Fluxos comuns

- **Planejar campanha:** extrair → padrões → lacunas → ângulos únicos → rascunhos de variação.
- **Posicionamento:** 5 concorrentes → mapa de posicionamento → ângulos pouco explorados → mensagem diferenciada.
- **Inspiração criativa:** extrair por tema → padrões visuais → tendências de cor/layout → adaptar → variações originais.
