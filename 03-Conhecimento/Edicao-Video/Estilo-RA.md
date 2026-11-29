---
tags: [edicao-video, reels, estilo]
criado: 2026-11-29
---
# Estilo RA de edição de Reels

Preset visual aprovado para os Reels do Ricardo. Inspirado no vídeo de referência do corretor (azul-marinho, dourado, títulos premium).
Roda **por cima** do pacote "Fábrica de Conteúdo · modo celular" (Ninja Academy, `celular.zip`). O pacote é de uso pessoal e **não** vai para este repositório: anexe o zip na sessão.

## Identidade
- Cores: azul-marinho `#06184A` · dourado `#EBC77E` · branco.
- Fontes: Montserrat ExtraBold (títulos, legenda, etiquetas) + Cormorant Garamond Italic (linha pequena acima do título). Baixar do repositório `google/fonts` no GitHub.
- Logo: monograma RA pequeno no topo (y 80, 120 px de altura) + cartão final de 3 s com a logo no fundo azul e transição suave (**sem confete**).

## Peças (`estilo_ra.py`)
| tipo | uso | posição |
|---|---|---|
| `titulo` | `kicker` em serifa itálica dourada + `titulo` em caixa alta branca e fio dourado | topo, y 240 (acima da cabeça) |
| `pilulas` | etiquetas brancas com borda dourada e ícone (`icones`: `check`, `x`, `!`), até 3 itens, entram com `tempos` | y 1100 (abaixo do queixo) |
| `nome` | tarja azul-marinho: nome dourado + cargo | y 1110, entra pela esquerda |
| legenda | caixa alta branca com sombra; palavra falada numa caixa dourada com texto azul; até 3 palavras | y 1300 |

## Regras de rosto (pedido do Ricardo)
- Rodar `ferramentas.py rosto` e manter **todo** texto e ícone fora da faixa `topo`–`base` do rosto (+30 px com zoom).
- Títulos acima da cabeça, etiquetas e legenda abaixo do queixo. Decorações do pacote (rabiscos, setas, mira) ficam no meio da tela: **não usar** quando cobrem o rosto.
- Quando a etiqueta ocupa a faixa da legenda, esconder a legenda nesse trecho (`esconde`).

## Estrutura do vídeo
1. Gancho (título com a frase de abertura) → 2. tarja com o nome → 3. um título por ideia ("primeiro erro", "segundo erro"…) + etiquetas com os pontos → 4. frase de fechamento → 5. cartão com a logo.

## Acabamento
- Filtro: `eq=contrast=1.07:saturation=1.15:gamma=0.97`, `colorbalance` levemente quente, `vignette=PI/5`.
- Degradê escuro no topo (alfa 150 → 0 em 720 px) para os títulos lerem bem.
- "Outro ângulo": zoom de 1,12x centrado no rosto, alternando por frase (`overlay` com `enable=between(...)`).
- Sons: whoosh/swish nos títulos, pop nas etiquetas, click na tarja, ding no final. Volume final -14 LUFS.
- Trabalhar numa cópia 1080x1920 h264 (o 4K HEVC do iPhone estoura a memória no corte).

## Como rodar
```
python estilo_ra.py <pasta_do_celular_zip> <pasta_fontes> compor plano.json
```
Exemplo completo de plano: [[plano-exemplo-ra.json]].

## Áudio (v2, aprovado pelo Ricardo)
1. **Limpar a voz** antes de cortar: `denoise.py` (DeepFilterNet3; modelo em `raw.githubusercontent.com/Rikorose/DeepFilterNet/main/models/DeepFilterNet3.zip`, descompactar em `~/.cache/DeepFilterNet`).
   Instalar `torch torchaudio deepfilternet` pelo PyPI (o `download.pytorch.org` é bloqueado na nuvem).
2. **Tratar**: `highpass=80, EQ -2,5 dB em 250 Hz, +2,5 dB em 3,5 kHz, -1,5 dB em 7,5 kHz, acompressor 3:1`.
3. **Cortar pela energia da voz** com `recorte.py` (não pelo fim de palavra do Whisper): o Whisper marca o fim da palavra
   até 0,4 s antes do real ("resultado", "valor") e às vezes cola uma palavra na seguinte ("coisa"). O corte mantém toda voz
   que cai nas palavras e tira pausa > 0,22 s.
4. **Trilha**: instrumental lo-fi/corporate 95 BPM (vidIQ `generate_music`, 25 créditos; Magnific grátis não gera música).
   Mixar a -20 dB com `sidechaincompress` (ducking pela voz), subir no cartão final, fade-out 1,6 s, depois `loudnorm` -14 LUFS.

## Referências estudadas (Remotion, corretores de imóveis)
- Legenda com a palavra falada em caixa colorida e as outras em branco.
- Etiquetas com ícone circular + título + subtítulo pequeno, ao lado da pessoa na altura do peito.
- Linha pequena em serifa itálica + título grande em caixa alta com fio colorido embaixo.
- Cartão de localização com pino, selo inclinado ("LOTES ESGOTADOS"), número grande ("APENAS 25%"), B-roll entre as falas.
- Cartão final limpo com logo e contato. (Os .mp4 não trazem JSON; só a marca "Made with Remotion".)

## Vídeo com vários clipes (vd01, 29/11)
- **Estrutura**: abertura falada → tela de serviços (B-roll em câmera lenta com véu azul, título no topo e etiquetas com ✓ entrando no ritmo, música mais alta) → explicação falada → cartão final com a chamada.
- **Transições**: `xfade` slideup/slideleft (0,4 s) entre partes, com whoosh/swish; corte seco entre clipes falados; fade no cartão. Estender o último quadro do clipe (`tpad clone 0,4 s`) para a transição não comer a fala.
- **"Outro ângulo"**: clipe inteiro com zoom 1,12x, ou zoom a partir de uma frase (`overlay enable=gte(t,X)`).
- **B-roll "em ação"**: os segundos antes de começar a falar (ele no notebook) desaceleram bem (`setpts*3,5` + `minterpolate`).
- **Rosto alto no quadro** (de pé): títulos e etiquetas vão para baixo do queixo (y 880–1260) com `fundo: true` (placa azul translúcida) e a legenda fica em y 1300.
- Rodar a detecção de rosto **por segundo**, não só o resumo: a pessoa senta e levanta e o rosto muda de altura.
- `recorte.py`: o limiar mínimo de -45 dB evita que o áudio limpo demais faça respiração contar como voz.
- Conferir se os clipes seguem o roteiro antes de editar (no vd01 só um seguia) e perguntar ao Ricardo.

## Locução coberta com IA (vd01 IA, 29/11)
- Trecho em que o Ricardo lê o celular = locução: cobrir com **imagens geradas no Magnific** (plano grátis: 20 imagens/dia, 9:16, prompts "navy blue + gold, no faces, no text") e com B-roll dele em ação.
- Cada imagem com **Ken Burns** (`zoompan` 1,0→1,14 ou inverso + pan leve), uma imagem por ideia da frase, trocando com `xfade` de 0,25 s (smoothleft, slideup, zoomin, smoothup, circleopen) e swish baixinho.
- Transição para a locução com `fadewhite` + som "impact".
- O download das imagens precisa do host `pikaso.cdnpk.net` liberado na rede da nuvem (já liberado no ambiente "Default 01").
- Música por vídeo, combinando com o tema: tecnologia/IA → synth arpeggio, 110 BPM (vidIQ, 25 créditos).
- Etiqueta única em destaque (`pilulas` com 1 item) para cada benefício falado; letra no máximo 36 px para frases de até 28 caracteres.
