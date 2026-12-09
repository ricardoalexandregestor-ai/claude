---
tags: [edicao-video, reels, estilos]
criado: 2026-11-29
---
# Acervo de estilos de edição (Reels do Ricardo)

Três identidades prontas. Todas mantêm: rosto livre, logo durante o vídeo, cartão final com a logo, -14 LUFS.

| Estilo | Quando usar | Visual | Legenda | Transições | Trilha | Arquivos |
|---|---|---|---|---|---|---|
| **RA Premium** | autoridade, conteúdo educativo | azul-marinho + dourado, títulos serifa itálica + caixa alta, etiquetas com ícone | caixa dourada na palavra falada | slideleft, zoomin, fadewhite, Ken Burns em imagens de IA | lo-fi / tech | `estilo_ra.py`, [[Estilo-RA]], `plano-exemplo-vd01.json` |
| **Editorial Papel** | institucional, lista de serviços | fundo de papel creme, vídeo num cartão com borda preta e sombra dura, tarjas tortas, polaroids | marcador amarelo (pacote Fábrica) | coverleft / revealup / coverup ("virar página") | lo-fi | `estilo_papel.py` + `receitas.py` do pacote, `plano-exemplo-papel.json` |
| **Executivo Cinematográfico** (preferido para institucional) | serviços, apresentação da agência, público empresarial | preto/grafite + dourado, cenas em ação em câmera lenta com cor escura, degradê embaixo, tipografia fina (nº 01/06 + fio dourado), vazamento de luz quente nas viradas, brilho passando na logo | discreta: branca, palavra falada em dourado, sem caixa | cortes no tempo da música + luz | cinematográfica corporativa (piano + cordas, 100 BPM) | `estilo_executivo.py`, `plano-exemplo-executivo.json` |
| **Cinema + WhatsApp** | anúncio direto com CTA de WhatsApp | cor de cinema (sombras azuladas, luz quente), granulado, vinheta, glitch RGB | Anton gigante, palavra falada em verde #25D366 | slide rápido + glitch, fadeblack no cartão | trap/pop 125 BPM | `estilo_cinema.py`, `plano-exemplo-cinema.json` |

## Peças por estilo
- **RA**: `titulo` (kicker + título + fio dourado, `fundo` opcional), `pilulas` (ícone check/x/!), `nome` (tarja).
- **Papel**: pacote (`gancho`, `destaque`, `impacto`, `carimbo`, `lista`) + `item` (etiqueta numerada que empilha).
- **Cinema**: `kin` (título que bate na tela com tremida), `whats` (conversa de WhatsApp com "digitando..."), `botao` (botão verde pulsando).

## Lições técnicas (29/11)
- Imagem em loop (`-loop 1`) **sempre** com `-t` e `shortest=1`, senão o ffmpeg não termina.
- Grafo grande com vídeo + áudio num comando só pode travar: montar em etapas (vídeo → overlay → mux do áudio).
- A transição `hblur` do xfade trava neste ffmpeg; usar `slideleft` + glitch (`rgbashift`).
- Glitch: `rgbashift=rh=14:bh=-14:enable='lt(t,0.3)'` no gancho e nas viradas.
- Cor de cinema: `eq=contrast=1.14:saturation=0.92, colorbalance (sombras +azul, luz +laranja), curves=medium_contrast, noise=alls=7:allf=t, vignette=PI/4.2`.

## Próximas variações para testar
- Tela dividida (split-screen) com palavra-chave em tipografia gigante na metade de baixo.
- Estilo "Documentário": barras pretas finas, legenda pequena em caixa baixa, transições em corte seco.
- Estilo "Neon tech": fundo escuro, contornos neon, ícones de dados animados.

## Regras do Ricardo (29/11)
- **Não misturar vídeos**: cada pasta = um vídeo, só com as falas do roteiro dela. Se faltar fala, cobrir com cenas dele em ação (sem som) e tipografia, nunca com fala de outro assunto.
- **Tom profissional**: nada de adesivo, rabisco, confete ou som "de desenho". Preferir o Executivo Cinematográfico ou o RA Premium para trabalho.
- **Capa**: fazer a capa de todo Reels (frame dele com cor tratada, monograma + "RICARDO ALEXANDRE · ESTRATEGISTA DIGITAL" no topo, frase em serifa itálica, título branco e a palavra-chave numa faixa dourada com texto azul-marinho).

## Executivo com fala (vd01 serviços, 30/11) — formato aprovado como base
- **Ele fala do começo ao fim**: escolher o melhor take de cada trecho do roteiro (vários takes curtos), cortar pela energia da voz e juntar.
- "Troca de câmera" com takes de enquadramento igual: zoom 1,0 / 1,18 (médio) / 1,35 (close) centrado no rosto, trocando por frase.
- **Cenas de apoio por cima da voz** (cutaway com fade de 0,15 s) só quando ele cita algo visual: redes sociais, vídeo, criativo, tráfego (imagens de IA no Magnific, Ken Burns).
- **Legenda animada**: as palavras entram uma a uma (sobem e acendem), a falada em dourado.
- Degradê escuro no topo e embaixo para os textos lerem sobre a janela clara.
- Título com espaçamento entre letras: calcular a largura com o espaçamento (senão corta nas laterais ou fica pequeno demais).
- Antes de editar uma pasta, **listar de novo no Drive**: o Ricardo atualiza o conteúdo (no vd01 os clipes trocaram).

## Recursos novos (30/11)
- **Print real dentro do celular**: transformação de perspectiva (4 cantos da tela) + máscara de pele só na borda da tela para os dedos ficarem por cima (`social_insta.png` no vd01).
- **Emblemas dourados das plataformas** (Meta, Google, Instagram, Facebook, WhatsApp): ícones do pacote `simple-icons` (npm) renderizados com `cairosvg`, anel dourado com degradê e miolo azul-marinho; entram um a um com pop.
- Peças novas no `estilo_executivo.py`: `chat` (conversa azul e dourado), `botao_ouro` (botão com ícone), `emblema`.
- **Capa padrão**: `capa.py src saida 'kicker' 'LINHA 1' 'DESTAQUE' x_rosto y_rosto [corFaixa] [corTexto]`.
- **Drive**: pasta "Agência RA – Vídeos prontos". O conector só envia até ~3 MB por arquivo: vídeos vão em HEVC 720p, 2 passadas (`-x265-params pass=1|2:stats=<arquivo próprio>`, nunca dois encodes com o mesmo stats), alvo 2,9 MB, áudio AAC 72k mono. Qualidade quase igual à original.

## Retrospectiva emocional (02/12) — "Minha evolução no marketing"
- Estrutura em 4 atos (46 s): **começo** (cor envelhecida + granulado + fusões, frases em serifa) → **bastidores** (cortes de 1,2 s no tempo da música, uma palavra dourada por corte: GRAVAR, ERRAR, GRAVAR DE NOVO…) → **fala dele** (com cenas de apoio) → **evolução** (ANTES/HOJE em tela dividida, perfil do Instagram, vídeos de hoje) → logo + "vamos crescer juntos?".
- Material de bastidor do Drive: pastas "Bastidor RA-VD-FT" (VD Bastidores, Bastidor Orlamare, Vídeo extra "feito no barco", VD-Reuniões, Fotos bastidores) e "Meus Videos extras" (falas dele para câmera). Evitar os dois .MOV de ~3 GB.
- **Nunca usar** as pastas pessoais/jurídicas do Drive (documentos pessoais, conversas, gravações de ligação).
- Trilha: piano + cordas crescendo (vidIQ, 25 créditos), alta onde não há fala e abaixada durante a fala.

## Corte na batida (retrospectiva v2, 04/12)
- Música famosa (ex.: tema de série) não entra: direitos autorais derrubam/silenciam no Instagram. Gerar trilha original "no clima" (vidIQ) com BPM fixo no prompt.
- Medir o BPM e o tempo forte com fluxo espectral (numpy); ajustar com `atempo` para BPM exato (99,5 → 100 = `atempo=1.005`) e `adelay` para o tempo forte cair nos cortes.
- Grade de 100 BPM: compasso 2,4 s (cenas narrativas), 1,2 s (montagem com palavras), 0,6 s (rajadas finais com glitch RGB).
- Conferir: desvio mediano entre corte e batida mais próxima (ficou −7 ms).

## Retrospectiva v3 "Mosaico" (04/12) — só imagem e música
- Telas divididas em 3 (painéis entrando um por batida) e em 2 (fio dourado no meio, palavra em cima da emenda), mosaico 2×2 com os vídeos de hoje, rajadas de 0,6 s com glitch, etiqueta de lugar com pino (`tag`), contador animado (`contador`).
- Versão SEM música para o Ricardo pôr música licenciada pela biblioteca do Instagram (música de série/artista não entra no arquivo: direitos autorais).
- Drive: pastas de clientes não compartilhadas por link não baixam direto (volta tela de login). Usar só o que baixa ou pedir para compartilhar a pasta.

## Retrospectiva v4 "P&B Cinema" (04/12)
- Preto e branco de alto contraste com leve tom quente + granulado + faixas pretas (64 px), palavras em Anton com destaque âmbar (#F2A541), logo circular ("LOGO RA") como marca d'água e cartão final com brilho âmbar.
- Transições: soco de zoom nos últimos 5 quadros de cada corte, flash branco de 2 quadros nas viradas de compasso, queimado de filme (luz laranja), glitch nas rajadas.
- Regras do Ricardo: **sem data e sem número de clientes** nos textos; **nenhuma cena repetida**.

## Retrospectiva v5 "Starburster" (04/12) — música enviada pelo Ricardo
- Cor natural e nítida (contraste leve, saturação +12 %, unsharp), sem P&B. Formatos por compasso: tela cheia com movimento (zoom-out de soco / pan para os lados), tela dividida, faixa de cinema 2.39 sobre o mesmo vídeo desfocado, janela (PiP) com borda branca sobre fundo desfocado, três colunas, rajadas de 1 tempo.
- Estrutura na música (98 BPM): subida 4 compassos (cortes de 2 tempos) → explosão (8 cortes de 1 tempo) → miolo de 7 compassos com formatos variados → respiro com ele em cena → logo HQ (gerada do PNG original de 5000 px) com brilho.
- **Sincronismo**: aparar cada trecho no quadro exato da grade (somar a grade e arredondar o acumulado, não cada trecho). Depois buscar o **início da música** que maximiza o fluxo espectral nos tempos de corte reais (achou 10,88 s: mediana −4 ms, 22/29 cortes < 40 ms).
- `compor` falha se o áudio da base for totalmente mudo (loudnorm −inf): pôr pelo menos um som discreto.

## Referências e materiais estudados (consolidado em 09/12)
- **Kit "Fábrica de Conteúdo – modo celular"** (`celular.zip` = `celular_2/3.zip`, idênticos): `receitas.py`, `ferramentas.py`,
  10 sons, 9 peças animadas (.mov), fontes Anton/Space Grotesk/IBM Plex. Uso pessoal → fica fora do Git (`kit-edicao/`).
- **Guia de pedidos**: ajuste sempre no formato *"no segundo <t>, <o que está errado> — refaz só o que mudou"*;
  roteiro com gancho no 1º quadro e chamada só no fim.
- **Fábrica de capas**: título em 2 linhas (`linha1|linha2`), destaque numa faixa; foto do peito pra cima, cabeça inteira
  com folga, camisa escura e lisa; ícones laterais opcionais. No padrão RA a faixa é dourada (não vermelha).
- **Biblioteca de motion e som**: quando ele falar um número, preço, lista ou passos, entra uma peça na tela no tempo da fala
  (contador, lista, passos, print com grifo, depoimento), já com o som dela. No padrão RA: só peças sóbrias (sem rabisco/confete).
- **Vídeos de referência** (corretor de imóveis, Armorial, Sunville, VD JEF/Lisi): legenda com caixa, etiquetas com ícone
  abaixo do queixo, títulos acima da cabeça, zoom alternado por frase, B-roll em câmera lenta, cartão final com logo.
- **Retrospectiva Starburster (v1–v6)**: cortes no grid de batidas por quadro exato; refrão no "drop" da montagem;
  cronologia (evolução) + layouts dourados (split, faixa, PIP, tripla); LUT de luxo; logo exposta e cartão final HQ.
