# Ferramentas generativas para criativo de anúncio

Guia para gerar imagem, vídeo e voz de anúncio com IA e vídeo por código. Conteúdo do pacote original
(preços em dólar, referência out/2026 — conferir antes de usar) mapeado para o que a Agência RA já tem conectado.

## O que a RA já tem (usar primeiro)

| Necessidade | Ferramenta conectada | Observação |
|---|---|---|
| Imagem de anúncio, variações, remover/trocar fundo, upscale | **Magnific** (`images_generate`, `images_variations`, `images_replace_background`, `images_upscale`) · **morphix** · **Canva** (`generate-image`) · **Adobe** (Firefly, remover fundo) | Magnific: `simulate_cost` antes; morphix: conferir créditos |
| Arte com texto/marca, carrossel, adaptação de formato | **Canva** (kit de marca, `resize-design`) · skill `criativos-ads-ra` | |
| Vídeo curto gerado (Veo, Seedance, MiniMax, Kling…) | **vidIQ** `vidiq_generate_video` (cotar com `quoteOnly`) · **Magnific** `video_generate` · **morphix** `generate_video` | sempre cotar antes |
| Locução / voz | **Magnific** `audio_tts`, `audio_voice_clone` · **vidIQ** `vidiq_voiceover_generate` · ElevenLabs (Scribe já usado para transcrição) | |
| Música / efeitos | Magnific `audio_music_generate`, `audio_sfx_generate` · vidIQ `vidiq_generate_music` · Acervo RA (`edicao-video-ra`) | |
| Edição, legenda, padrão visual RA | **Fábrica de Conteúdo** + `edicao-video-ra` (FFmpeg) · `edit-videos` (Remotion) | |
| Referência de concorrente | `extrator-anuncios-concorrentes` · Motion `get_inspo_creatives` | |

---

## Quando usar cada categoria

| Necessidade | Categoria | Melhor opção |
|---|---|---|
| Imagem estática (banner, social) | geração de imagem | Nano Banana Pro, Flux, Ideogram, ChatGPT Images |
| Imagem com texto sobreposto | imagem com texto | Ideogram, Nano Banana Pro |
| Vídeo curto (6–30 s) | geração de vídeo | Veo, Kling, Runway, Sora, Seedance |
| Vídeo com locução | vídeo + voz | Veo/Sora (áudio nativo) ou Runway + ElevenLabs |
| Locução | voz | ElevenLabs, OpenAI TTS, Cartesia |
| Versões em vários idiomas | voz | ElevenLabs, PlayHT |
| Clonar voz da marca | voz | ElevenLabs, Resemble AI |
| Produto em vários contextos | imagem com referência | Flux (multi-referência) |
| Vídeo em escala a partir de template | vídeo por código | Remotion |
| Vídeo personalizado (nome, dado) | vídeo por código | Remotion |

---

## Imagem

**Nano Banana Pro (Gemini)** — alta qualidade, bom texto na imagem, edita imagem existente por prompt.
~US$ 0,04/imagem (2.5 Flash Image), ~US$ 0,24/imagem 4K (Pro). Usos: imagem social a partir de descrição, mockup de produto,
trocar fundo/cor, imagem já com título.

**Flux (Black Forest Labs)** — fotorrealismo, consistência de marca, até 8 imagens de referência (mesmo produto/pessoa em vários contextos).
Variantes: 2 Pro (~6 s, qualidade máxima, US$ 0,015/MP) · 2 Flex (~22 s, edição, US$ 0,06/MP) · 2 Dev (~2,5 s, protótipo, US$ 0,012/MP) · 2 Klein (lote barato).

**Ideogram** — o melhor em tipografia (~90% de acerto de texto vs. ~30% da maioria). ~US$ 0,06/imagem na API.
Até 3 imagens de referência de estilo. Usos: banner com título, gráfico social com texto da marca.

Outras: DALL·E 3 (API oficial, bom texto) · Midjourney (estética alta, sem API pública oficial) · Stable Diffusion (auto-hospedado).

---

## Vídeo

| Ferramenta | Duração máx. | Áudio | Resolução | Melhor para |
|---|---|---|---|---|
| **Veo 3.1** | 60 s | nativo | 1080p/4K | vídeo social vertical 9:16 (~US$ 0,15/s Fast, ~0,40/s Standard) |
| **Kling 2.6** | 3 min | nativo | 1080p | cinematográfico mais longo (~US$ 0,09/s) |
| **Runway Gen-4** | 10 s | não | 1080p | consistência de personagem/cena, transferência de estilo |
| **Sora 2** | 60 s | nativo | 1080p | diálogo, depoimento estilo "cabeça falante" |
| **Seedance 2.0** | 20 s | nativo | 2K | alto volume barato, até 12 referências |
| **Higgsfield** | varia | sim | 1080p | 50+ movimentos de câmera, social mobile-first |

---

## Voz

| Ferramenta | Qualidade | Clonagem | Idiomas | Preço aprox. |
|---|---|---|---|---|
| **ElevenLabs** | a melhor | sim | 29+ | US$ 0,12–0,30 / mil caracteres |
| **OpenAI TTS** | boa | não | 13+ | US$ 0,015–0,030 / mil |
| **Cartesia Sonic** | muito boa | não | 15+ | ~US$ 0,03/min (40 ms de latência) |
| **PlayHT** | muito boa | sim | 140+ | ~US$ 0,10–0,20 / mil |
| **Fish Audio** | boa | sim | 13+ | ~50–70% mais barato que ElevenLabs |
| **WellSaid** | muito boa | vozes de atores | inglês | sob consulta (licença comercial segura) |
| **Voicebox** | boa | sim (local) | 2+ | grátis (MIT, roda na máquina) |

Usar voz separada quando: vídeo mudo (Runway/Remotion), consistência de voz da marca, várias línguas, trocar locução sem regravar, controle fino de ritmo.

Fluxo voz + vídeo:
1. Roteiro (esta skill) → 2. Locução → 3. Vídeo (mudo + voz, ou modelo com áudio nativo) →
4. Juntar: `ffmpeg -i video.mp4 -i locucao.mp3 -c:v copy -c:a aac saida.mp4` → 5. Variações (roteiro, voz, idioma).

---

## Vídeo por código: Remotion

Para variações em escala a partir de template e dados: React renderiza vídeo determinístico, pixel a pixel na marca.
Grátis para indivíduos/times pequenos; licença comercial a partir de 4 funcionários. Skill: `edit-videos`.

| Gerador de IA | Remotion |
|---|---|
| saída diferente a cada vez | determinístico |
| prompt, pouco controle | controle total de cada quadro |
| difícil bater a marca | cores, fontes e espaçamento exatos |
| um por vez | lote de centenas a partir de dados |
| sem dado dinâmico | personaliza com nome, preço, número |

Usos: anúncio por produto a partir de JSON · A/B de título/CTA/cor no mesmo template · vídeo personalizado de prospecção ·
mesmo conteúdo em 1:1, 9:16, 16:9.

```bash
npx create-video@latest
npx remotion render src/index.ts MinhaComposicao out/video.mp4
npx remotion render src/index.ts MinhaComposicao --props='{"data": [...]}'
```

---

## Árvore de decisão

```
Vídeo?
├── mesmo formato, dados diferentes → Remotion / Fábrica
├── criativo único por prompt
│   ├── com fala/locução → Sora 2, Veo 3.1, Kling, Seedance
│   ├── consistência entre cenas → Runway Gen-4
│   ├── vertical social → Veo 3.1
│   ├── volume barato → Seedance 2.0
│   └── câmera cinematográfica → Higgsfield, Kling
└── os dois → IA para o herói, template para as variações

Imagem?
├── texto na imagem → Ideogram
├── mesmo produto em várias variações → Flux multi-referência
├── iterar em imagem existente → Nano Banana Pro
├── qualidade máxima → Flux Pro, Midjourney
└── volume barato → Flux Klein, Nano Banana
```

## Custo de 100 variações (referência)

| Abordagem | Ferramenta | Custo aprox. |
|---|---|---|
| 100 imagens | Nano Banana Pro | US$ 4–24 |
| 100 imagens | Flux Dev | US$ 1–2 |
| 100 imagens | Ideogram API | US$ 6 |
| 100 vídeos de 15 s | Veo 3.1 Fast | US$ 225 |
| 100 vídeos de 15 s | Remotion (template) | ~US$ 0 (render local) |
| 10 heróis + 90 template | Veo + Remotion | ~US$ 22 + render |

## Tamanhos por posicionamento

| Plataforma | Posicionamento | Proporção | Tamanho |
|---|---|---|---|
| Meta | Feed | 4:5 (padrão RA) ou 1:1 | 1080×1350 / 1080×1080 |
| Meta | Stories/Reels | 9:16 | 1080×1920 |
| Meta | Carrossel | 1:1 ou 4:5 | 1080×1080 / 1080×1350 |
| Google Display | paisagem / quadrado | 1,91:1 / 1:1 | 1200×628 / 1200×1200 |
| LinkedIn | Feed | 1,91:1 / 1:1 | 1200×627 / 1200×1200 |
| TikTok | Feed | 9:16 | 1080×1920 |
| X | Feed / card | 16:9 / 1,91:1 | 1200×675 / 800×418 |

Colocar o tamanho no prompt para não precisar cortar depois.
