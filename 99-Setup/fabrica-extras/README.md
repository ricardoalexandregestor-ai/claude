# Extras da Fábrica — padrão de edição da Agência RA

Ferramentas criadas em 29/11/2026 por cima da Fábrica de Conteúdo, para não refazer nada a cada sessão.
Rodam com o Python da Fábrica: `~/fabrica-de-conteudo/.venv/bin/python` (Windows: `.venv/Scripts/python`).

## Instalar (uma vez por máquina)
```bash
F=~/fabrica-de-conteudo
cp -R marca/. "$F/marca/"                         # tema azul-marinho e dourado (estilo luxo)
for f in PlayfairDisplay-Variable.ttf PlayfairDisplay-Italic-Variable.ttf Jost-Variable.ttf; do cp "$F/tools/video-use/assets/fontes/$f" "$F/marca/fontes/"; done
mkdir -p "$F/marca/logo"
# coloque a logo (Drive: RA Estrategista Digital > Meus Videos extras > LOGO RA.jpeg) em $F/marca/logo/logo.jpeg e gere:
ffmpeg -y -i "$F/marca/logo/logo.jpeg" -vf "crop=840:840:240:220,scale=180:180,format=rgba,geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':a='if(lte(hypot(X-90,Y-90),88),255,0)'" "$F/marca/logo/selo.png"
ffmpeg -y -f lavfi -i "color=c=0x051747:s=1080x1920:r=30:d=2.6" -loop 1 -t 2.6 -i "$F/marca/logo/logo.jpeg" -filter_complex "[1]crop=1290:1260:15:15,scale=1000:-1,format=rgba,fade=t=in:st=0:d=0.5:alpha=1[l];[0][l]overlay=(W-w)/2:(H-h)/2-40:shortest=1,format=yuv420p" -c:v libx264 -crf 16 "$F/marca/logo/fim.mp4"
```

## O fluxo (econômico em tokens)
1. **Escolher as falas** no transcript (`transcript.py frases`) e escrever um `spec.json` (trechos de fala + coberturas de b-roll/fotos).
2. `python build.py spec.json` → `bruto.mp4` com áudio limpo, cortes secos dentro da cena, transições entre cenas e coberturas.
3. `python legenda.py bruto.mp4.tempos.json <pasta_transcripts> transcript.json tráfico=tráfego` → legenda certa (não retranscreve).
4. `reel.json` da Fábrica com `"estilo":"ricardo-celular"`, `"janelas":[[0,DUR]]`, `"transcript":"transcript.json"`, `"trilha":{"faixa":"nenhuma"}` e as `pecas`.
5. `fabrica.py reel.json --storyboard` → `python injeta.py reel.json <slug> DUR` → `--storyboard` de novo → render.
   (O `injeta.py` existe porque o storyboard ignora as `pecas` do plano quando a legenda já criou a chave `pecas`.)
6. `bash acabamento.sh videos/reels/<slug>.mp4 FINAL.mp4 <logo_ini> <logo_fim> <trilha.m4a> <inicio_trilha>` → selo da logo no nome,
   cartão final com a logo sozinha, trilha alta que abaixa na fala.
7. Revisar com uma folha de quadros (um quadro a cada 3 s) antes de entregar.

## Cenas com outras pessoas ou marca de terceiros
`recorta.py fonte ini fim cropx cropy cropw corte_x fundo.png saida.mp4 zoom` recorta só o Ricardo (rembg `u2net_human_seg`,
maior componente) e põe sobre um fundo animado da marca (`fundos.py` gera 4 fundos). Use o `saida.mp4` como `"video"` do trecho no spec.

## Lições (não repetir)
- `e_carimbo` com texto longo sai gigante e cortado: use até 2 palavras curtas, senão `k_palavra_gigante`.
- `t_headline`: no máximo ~22 caracteres, senão encosta na borda.
- Em close, título no topo pode cair no rosto: abra o enquadramento (crop maior) ou desloque a peça.
- Troca de fundo da Fábrica (`palavras_atras` + `fundo`) falhou no recorte em vários pontos: preferir `recorta.py`.
- Selo da logo não pode coincidir com `t_headline`/`k_palavra_gigante` (ambos no topo).
- Whisper erra "tráfego" → "tráfico": sempre passar a troca no `legenda.py`.

## Referência a alcançar
Ver `03-Conhecimento/Referencia-edicao-corretor.md`: título em duas vozes com filete dourado, crachá nome+função,
pílulas (listas e chamada link + WhatsApp verde), mapa de satélite com contorno e pinos, drone, ritmo calmo-médio.
Peças que ainda não existem na Fábrica e precisam ser criadas: título duas vozes, crachá vertical, pílulas, mapa.
