---
tags: [edicao-video, reels, estilo, sarto]
criado: 2026-12-23
cliente: "[[Maria Sarto]]"
---
# Estilo Sarto: "Carta Náutica"

Identidade de edição e de posts da **Sarto Oficial** (inglês técnico para marítimos e offshore). É diferente das outras contas:
AJ = dourado/navy luxo · JR = navy/azul-gelo · **Sarto = azul royal + laranja de macacão + areia, cortes diagonais e rosa dos ventos**.
Tom da marca (manual): Sábio 60% + Cuidador 40%; direto, firme, humano, orgulhoso da profissão marítima. Nunca infantil.

## Marca (Manual da Marca, Drive `1- Marca`)
| Item | Valor |
|---|---|
| Azul Sarto | `#164194` (C100 M80) · fundo escuro derivado `#0B2457` |
| Laranja | `#EC6608` (M70 Y100), a cor do macacão |
| Areia | `#EBE1BF` (C10 M10 Y30) |
| Títulos | **Lora Bold** caixa alta (`fontes/Lora[wght].ttf`, itálico `Lora-Italic[wght].ttf`) |
| Apoio | **Montserrat SemiBold** caixa alta, espaçada (`fontes/Montserrat.ttf`) |
| Logo | bolha de fala + rosa dos ventos · "SARTO OFICIAL" · slogan "Seu inglês no rumo certo" |
| Assinatura gráfica | faixas diagonais (capa do manual), linhas de rumo finas (carta náutica) |

**Logos com alfa**: zip `1.1- Logo/PNG-…zip` (20 PNGs já transparentes). Recortar com `im.crop(im.getbbox())`. Arquivos do kit:
`logo_v_cor`, `logo_v_areia` (com slogan, para fundo azul), `logo_h_branco`, `logo_h_cor`, `simbolo_branco` (bolha branca com a rosa vazada,
recortada do horizontal branco até a 1ª coluna vazia). **Não versionar** os PNGs: regerar do zip.

## Vídeo: `estilo_sarto.py`
Motor independente: só ffmpeg + Pillow + numpy, sem o kit da Fábrica.
```
python estilo_sarto.py <kit> <fontes> compor plano.json saida.mp4
python estilo_sarto.py <kit> <fontes> capa frame.png capa.jpg 'kicker' 'LINHA 1' 'destaque' [zoom] [cx] [cy]
```
Plano completo: [[plano-exemplo-sarto.json]].

| Peça | Visual | Posição |
|---|---|---|
| `titulo` | kicker Montserrat espaçado areia + título Lora branco caixa alta + fio laranja diagonal | topo (y 190), acima da cabeça |
| `termo` | cartão areia com corte diagonal, aba laranja "TERMO", termo em inglês em Lora azul + tradução com a rosa | y 330 (ou abaixo do queixo) |
| `nome` | lower-third: placa azul diagonal entrando pela esquerda, fio laranja, nome Lora areia + cargo | y 1130 |
| legenda | Montserrat ExtraBold branca com contorno; **palavra falada numa pílula laranja**; palavra em inglês (`en: true`) em **Lora itálico areia** | y 1390 |
| `traducao` | linha pequena areia sob a legenda (legenda dupla, para áudio em inglês) | sob a legenda |
| marca | símbolo branco 55%, 112 px, topo direito | fixo |
| `final` | fundo azul com linhas de rumo, faixas laranja e areia sobem, logo com slogan, CTA numa faixa laranja | 2,4–2,6 s, entra em `xfade diagtr` + whoosh |

Termos em inglês: sempre **termo + tradução curta** (ex.: *Mayday* → pedido de socorro; *500 m zone* → zona de segurança de 500 m).
Áudio: highpass 120, compressor 3:1, `loudnorm` −14 LUFS. Cor: contraste +8%, levemente quente, vinheta. Entrega em 1080×1920 H.264 CRF 16.

## Quadros da Sarto (o que ela já aprova)
Os editados no Drive (Repeat, Tie x Secure, Vídeo 1, 576×1024) usam chroma key sobre fundo marítimo (rádio VHF, costado de navio,
tripulantes), o título da série no topo ("RADIO COMMUNICATION"), legenda branca simples e o cartão final "MATRÍCULAS ABERTAS" com a logo.
Séries fixas: **"Fale melhor no rádio VHF"**, **"Como você acha que falamos a bordo × como realmente falamos"** ("o inglês da prática").
Proposta nova: **"Rádio real: você entenderia?"**, com o tráfego VHF real gravado a bordo e legenda dupla EN/PT (amostra de 23/12).
Ao subir o nível: manter o chroma key e o título da série (ela gosta), trocar a legenda simples pela legenda Sarto e o cartão final pelo `final`.

## Posts: `posts_sarto.py`
HTML renderizado com Playwright (fontes locais, imagens em base64).
```
python posts_sarto.py <kit> <fontes> conteudo.json <saida_dir>
```
Formatos: `carrossel` e `estatico` (1080×1350), `story` (1080×1920; foto em cima, texto embaixo).
Slides: `capa` (foto com corte diagonal e borda laranja + título + faixa de destaque), `texto` (fundo areia), `termo` (cartão do termo, nº grande,
"quando usar", "no rádio"), `cta` (logo + botão laranja). Exemplos em `01-Clientes/Sarto-Kit/*.json`.
Fotos: usar as de **macacão** (`2- Fotos/2.1`, ~1 MB, o conector baixa). As "preferidas" têm 15–20 MB e passam do limite do conector.

## Regras
- Rosto livre de texto; termos e títulos acima da cabeça ou abaixo do queixo.
- CTA alinhado à estratégia do mês: em dez/2026 é **"Turmas 2027"**, não "matrículas abertas".
- SMCP correto: *say again* (pedir repetição), *repeat* (ênfase), *stand by* (aguarde), *mistake… correction* (corrigir).
- Sem confete, sem P&B, sem avatar cartoon na capa. Música com direitos: avisar.
- Limitações da nuvem: o conector do Drive só baixa até 10 MB, e o `huggingface.co` é bloqueado (o Whisper não baixa o modelo).
  Na nuvem, a legenda sai com tempo estimado pela energia da voz. Para precisão, rodar no notebook (ElevenLabs Scribe) ou liberar o host.
