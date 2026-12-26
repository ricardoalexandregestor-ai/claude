---
name: edicao-video-ra
description: Edita vídeos da Agência RA (Reels, retrospectiva, institucional, depoimento, anúncio em vídeo) no padrão RA, com FFmpeg + Python. Use sempre que o Ricardo pedir para editar, cortar, legendar, sincronizar com música, fazer capa ou retrospectiva de vídeo, mesmo sem dizer "skill".
---
# Edição de vídeo — padrão RA

Tudo o que foi aprendido está em `03-Conhecimento/Edicao-Video/`. Leia antes de começar (inclui tudo o que foi estudado — kit, guias, capas, motion, vídeos de referência):
`Estilo-RA.md` (identidade), `Acervo-de-Estilos.md` (estilos + regras do Ricardo), `Acervo-RA.md` (sons, luzes, LUTs).

## 1. Preparar o ambiente
- Precisa de: `ffmpeg`, Python com `Pillow numpy`; para legenda `faster-whisper`; para limpar voz `deepfilternet`.
  Se faltar: `pip install Pillow numpy faster-whisper deepfilternet`.
- **Motor base (kit comprado, uso pessoal — nunca versionar):** `receitas.py`, `ferramentas.py`, `fontes/`, `pecas/`, `sons/`.
  - No notebook: fica em `Documents\claude\kit-edicao\` (ignorado pelo Git).
  - Na nuvem: se não existir `kit-edicao/`, peça ao Ricardo para anexar o `celular.zip` e descompacte em `kit-edicao/`.
- Fontes extras (livres): `03-Conhecimento/Edicao-Video/fontes/`.
- Acervo (sons, luzes, grão): Drive "Agência RA – Vídeos prontos / Acervo RA". A parte própria se regera com
  `python3 -I 03-Conhecimento/Edicao-Video/scripts/acervo_ra.py <saida>`; LUTs já estão em `lut/`.

## 2. Fluxo (sempre nesta ordem)
1. Material do Drive (pasta compartilhada por link) → cópia de trabalho 1080p.
2. Mostrar o **corte** para aprovar → **amostra de 10 s** → **vídeo inteiro**.
3. Corte por energia (`recorte.py`), voz limpa (`denoise.py`), legenda animada com palavra falada em dourado.
4. Estilo: `estilo_executivo.py` (padrão), `estilo_cinema.py`, `estilo_papel.py`, `estilo_ra.py`;
   montagem/retrospectiva: `retro6_seg.py` (cortes no grid de batidas, layouts dourados). Planos de exemplo: `plano-exemplo-*.json`.
5. Música: sincronizar cortes com as batidas (fluxo espectral) e o refrão no ponto alto; loudnorm 2 passadas a −14 LUFS.
6. Capa sempre (`capa.py`), logo durante o vídeo e no final.
7. Entregar no chat + versão leve HEVC 720p (< 3 MB) na pasta do Drive "Agência RA – Vídeos prontos"; registrar no diário.

## 3. Checklist de nível alto (conferir antes de entregar)
- Gancho forte no 1º segundo (frase ou imagem mais forte primeiro); corte a cada 1–3 s, nunca tela parada.
- Cortes e peças no tempo da batida/fala; refrão ou "drop" no momento de virada do vídeo.
- Camadas de som: trilha com ducking sob a voz + whoosh nos cortes + impacto nas viradas + brilho na logo (Acervo RA).
- Cor: LUT RA do estilo (Luxo, Navy Cinema, Dourado Quente, Matte) + grão leve; clarões dourados só nas viradas.
- Movimento: zoom alternado por frase, B-roll em câmera lenta, transições sóbrias (sem hblur).
- Número/preço/lista falado → peça na tela no tempo da fala (biblioteca de motion), sempre fora do rosto.
- Legenda dentro da área segura (sem cobrir rosto nem a interface do Instagram); voz limpa; −14 LUFS.
- Conferir uma tira de quadros e os pontos de corte antes de mandar; pedidos de ajuste no formato "no segundo t, ...".
- Texto sempre legível no celular: legenda em peso ExtraBold com contorno escuro fino + sombra; subtítulo nunca fino/claro sobre céu (usar véu escuro ou dourado); etiquetas com fundo escuro ≥ 70%.
- Marca do cliente: monograma como marca d'água translúcida (~55%) no topo direito, fora da área das legendas; logo completa só no fechamento.
- Assinatura final: conferir a logo inteira (CRECI, slogan, rodapé) — extrair do original com "color-to-alpha", nunca recortar no olho.
- Entrega: 1080p H.264 CRF 16 (~19 Mbps) no chat é a versão final; a leve de 3 MB do Drive é só prévia.
- Kit por cliente: script, logo, trilha e transcrição ficam numa pasta "Edição de vídeo – Kit Claude" no Drive do cliente (link na nota do cliente).

## 4. Regras do Ricardo (inegociáveis)
- Rosto sempre livre de texto e ícones. Profissional e elegante, nunca infantil (sem confete, sem P&B).
- Não misturar vídeos de assuntos diferentes. Não repetir cena. Sem datas e sem números de clientes.
- Ele aparecendo em ação/falando > imagem genérica.
- Música com direitos autorais: avisar que o Instagram pode silenciar.
- Economia de tokens: renderizar em etapas, conferir com uma tira de quadros, não reler arquivos grandes.
