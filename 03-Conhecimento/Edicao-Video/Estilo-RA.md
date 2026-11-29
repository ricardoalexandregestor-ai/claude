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
- Logo: monograma RA pequeno no topo (y 80, 120 px de altura) + cartão final de 3 s com a logo no fundo azul, transição suave e confete.

## Peças (`estilo_ra.py`)
| tipo | uso | posição |
|---|---|---|
| `titulo` | `kicker` em serifa itálica dourada + `titulo` em caixa alta branca e fio dourado | topo, y 240 (acima da cabeça) |
| `pilulas` | etiquetas brancas com borda dourada, até 3 itens, entram com `tempos` | y 1100 (abaixo do queixo) |
| `nome` | tarja azul-marinho: nome dourado + cargo | y 1110, entra pela esquerda |
| legenda | caixa alta branca com sombra; palavra falada em dourado; até 3 palavras | y 1300 |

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
