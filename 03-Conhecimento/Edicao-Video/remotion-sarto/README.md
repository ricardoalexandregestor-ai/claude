# Remotion — Fim de ano Sarto (v2)

Vídeo de fim de ano da Sarto Oficial feito em Remotion (skill `edit-videos`): 45,7 s, 1080x1920, 30 fps.

- `prep_clips.py`: corta e trata os clipes (LUT RA Navy Cinema, grão, recorte acima das legendas antigas dos Reels) para `public/clips/`.
- `src/FimDeAno.tsx`: linha do tempo (13 cenas), janela com fundo desfocado, legenda com a palavra falada em laranja, títulos 2026/2027, logo com brilho.
- `src/words.json`: tempos palavra a palavra (faster-whisper small) dos trechos usados.
- Mídia (clipes, fontes, logos, sons) fica fora do Git: montar `public/` antes de renderizar.
- Render: `npx remotion render src/index.ts FimDeAno out/video.mp4 --codec=h264 --crf=16`
  (na nuvem, `remotion.config.ts` aponta para o Chromium headless local).
