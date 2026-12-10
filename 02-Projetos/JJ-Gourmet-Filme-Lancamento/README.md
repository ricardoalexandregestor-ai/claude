---
tipo: projeto
cliente: JJ Gourmet
status: aguardando-aprovacao
criado: 2026-12-10
---
# JJ Gourmet — Filme de lançamento (60 s · 9:16)

Pacote de produção montado a partir dos dois storyboards do Ricardo (10 s cada, 720×1280, 24 fps).
- Storyboard **A** (6 planos de ~1,7 s) = cenas 01–06 · Storyboard **B** (12 planos de ~0,8 s) = cenas 07–12.

## Status
- [x] Animatic de 60 s (tempo, legendas, trilha provisória e efeitos sonoros) para aprovar o corte.
- [ ] Gerar as 12 cenas em vídeo real (IA): **bloqueado por falta de crédito** (ver Limitações).
- [ ] Locução feminina pt-BR (TTS ou locutora).
- [ ] Trilha definitiva (licenciada ou gerada).
- [ ] Logo original em PNG/SVG com fundo transparente (**pedir ao cliente**).
- [ ] Fotos reais do ponto (fachada e salão) — se existirem, entram no lugar das cenas 05 e 10.

## Limitações encontradas (10/12)
| Ferramenta | Situação |
|---|---|
| vidIQ (Seedance 2, 1080p, 12 cenas + narração) | orçamento **254 créditos**; conta tem **75** |
| Magnific | plano grátis, sem crédito de vídeo |
| Morphix | plano grátis, 3 créditos |
| TTS grátis (edge-tts) | rede bloqueada na nuvem |
| 4K | nenhum gerador disponível entrega 4K nativo; render em 1080p e upscale (vidIQ `media_upscale` / Magnific `video_upscale`) |

## Regras de produção
- **Logo nunca gerada por IA.** Nas cenas 06 e 12 o fundo é gerado sem logo e a logo original entra por cima na edição
  (FFmpeg/After Effects: fade + leve escala 0,96→1,0 + brilho dourado passando). Nos planos com avental, caixa e copo,
  gerar **sem marca** e aplicar a logo depois (rastreamento) — senão a IA deforma a marca.
- Sem endereço, preço ou data de inauguração em nenhum quadro.
- Prompts sem texto na tela; nada de pessoas olhando para a câmera com cara de banco de imagem.

## Sequência de edição (EDL)
| # | Tempo | Plano(s) | Câmera | Ref. storyboard | Narração | Som |
|---|---|---|---|---|---|---|
| 01 | 00–05 | caderno de planejamento, mão escrevendo, esboço da fachada | macro + dolly-in lento | A1 | “Todo grande sonho tem um começo.” | lápis no papel, página virando; trilha só piano |
| 02 | 05–10 | café caindo na xícara (2,5 s) → mão batendo chocolate (2,5 s) | slow motion · close | A2, B2 | “O nosso nasceu da vontade de transformar pequenos momentos em grandes lembranças.” | líquido, fouet na tigela |
| 03 | 10–15 | mesa com açaí, brownie, sanduíche (3 s) → sanduíche close (2 s) | travelling lateral / órbita | A3, B4 | “Com carinho em cada detalhe e sabor em cada escolha.” | ambiente leve de cafeteria |
| 04 | 15–20 | fechando a caixa kraft (2,5 s) → laço dourado (2,5 s) | close, mãos | A4, B5 | “Um sonho construído com dedicação e amor.” | papel kraft, fita |
| 05 | 20–25 | fachada ao entardecer, luz acendendo | push-in lento | A5 | “E que agora começa a ganhar vida.” | riser suave (21 s) |
| 06 | 25–30 | fundo bokeh dourado + **logo original** | luz varrendo | A6 | “Nasce a JJ Gourmet.” | brilho (25 s); trilha continua |
| ↳ | 30 s | transição: clarão dourado da logo → cena 07 (match no brilho), sem cortar a trilha | | | | |
| 07 | 30–35 | açaí sendo finalizado: morango, banana, granola caindo | macro top-down, slow | B7 | “Sabores que refrescam.” | granola caindo; entra pulso grave |
| 08 | 35–40 | faca cortando brownie (2,5 s) → calda escorrendo no pudim (2,5 s) | macro, slow motion | B8, B3 | “Sabores que despertam boas lembranças.” | faca, calda |
| 09 | 40–45 | café servido, vapor (2,5 s) → montagem do sanduíche (2,5 s) | close + travelling | B9, B1 | “E que tornam o seu dia ainda mais especial.” | café, alface crocante |
| 10 | 45–50 | salão aconchegante (2,5 s) → fachada (2,5 s) | gimbal lento | B10, B6 | “Mais que um novo empreendimento, um espaço pensado para você.” | ambiente, xícaras |
| 11 | 50–55 | amigos sorrindo, dividindo sanduíche e açaí | handheld suave, rack focus | B11 | “Uma nova experiência está chegando.” | risos baixos; riser |
| 12 | 55–60 | bokeh dourado + **logo original** + “O sabor dos bons momentos” + “Em breve, esperamos por você!” | luz dourada, glow | B12 | “JJ Gourmet. O sabor dos bons momentos. Em breve, esperamos por você!” | impacto suave + brilho (55 s), trilha no auge e fade final |

Transições: corte seco dentro da cena, fusão de 0,4 s entre cenas, clarão dourado só nas duas revelações (25 s e 55 s).
Cor: LUT `RA_Dourado_Quente` a ~55% + grão 12% (cenas de logo sem LUT, para não alterar as cores da marca).
Legendas: Cormorant Garamond Italic, creme `#FFF8EB` com sombra, faixa inferior (y ≈ 1560 de 1920), entram 0,3 s após a cena — arquivo `legendas_60s.srt`.
Áudio: locução na frente, trilha com ducking −8 dB sob a voz, loudnorm 2 passadas a −14 LUFS.

## Prompts de geração (inglês, 9:16, 5 s cada)
Sufixo comum em todos: `ultra-realistic commercial food cinematography, shot on ARRI Alexa, 50mm/100mm macro, natural warm window light, shallow depth of field, rich textures, warm elegant color grade, no text, no logos, no watermark, 30fps`.
Use o quadro do storyboard correspondente como **imagem de referência / primeiro quadro**.

1. Slow dolly-in, macro: a woman's hands writing in a spiral notebook on a white marble café table, handwritten checklist and a pencil sketch of a small café storefront, pencil scratching, morning light.
2. A) Slow motion: hot coffee poured from a glass carafe into a white ceramic cup, steam rising, a caramel flan beside it on marble, bokeh café background. B) Close-up: hands whisking glossy melted chocolate in a glass bowl, plain burgundy apron.
3. A) Slow orbit over a wooden table: açaí bowl with strawberries, banana and granola, nutty chocolate brownie, fresh natural sandwich, golden hour. B) Macro push-in on a wholegrain sandwich with lettuce and tomato on a wooden board.
4. A) Hands in a plain burgundy apron closing a plain kraft takeaway box on a marble counter. B) Hands tying a thin golden ribbon on a kraft gift box, close-up.
5. Slow push-in at dusk on a small cozy café facade with a burgundy awning and a blank beige sign panel, warm interior lights turning on, potted plants, clean sidewalk.
6. Soft golden bokeh drifting on a warm beige background, slow diagonal light sweep, empty center for a logo, premium and calm.
7. Macro top-down: an açaí bowl being finished, a hand placing sliced strawberries and banana, granola falling in slow motion.
8. A) Macro: knife slicing a fudgy brownie topped with nuts, crumbs falling. B) Golden caramel sauce flowing in slow motion over a flan on a white plate.
9. A) Steaming black coffee served in a plain white cup on a saucer, coffee beans on wood. B) Hands assembling a natural sandwich: lettuce, tomato, wholegrain bread, fresh ingredients.
10. A) Slow gimbal travelling through a cozy café interior, wooden tables, warm wall sconces, indoor olive tree, no people. B) Slow pull-back from the café facade at blue hour.
11. Two young Brazilian friends laughing and sharing a sandwich and an açaí cup at a café table, natural candid moment, warm sconces, rack focus.
12. Golden bokeh background, soft gold light sweep and gentle lens glow, centered empty space for logo and tagline.

### Narração (locução feminina pt-BR, natural, acolhedora, ~130 palavras/min)
Ver tabela acima; total ≈ 75 palavras em 60 s — cabe com pausas de respiro entre as cenas.
Voz sugerida: ElevenLabs (Scribe já é usado) ou vidIQ/Magnific TTS, voz feminina brasileira, estabilidade média.

## Quando liberar crédito (ordem)
1. Logo original do cliente → `logo.png` transparente.
2. Gerar a cena 01 como **amostra** (≈ 20 créditos) e aprovar o visual.
3. Gerar as outras 11 + narração (vidIQ: 254 créditos no total com Seedance 2 1080p).
4. Montar com a EDL acima (mesmo motor do animatic), aplicar logo, legendas, mix −14 LUFS, upscale 4K.
