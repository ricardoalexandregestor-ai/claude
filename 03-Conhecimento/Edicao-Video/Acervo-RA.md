---
tags: [edicao-video, acervo]
atualizado: 2026-12-08
---
# Acervo RA — sons, luzes, texturas e LUTs

Biblioteca fixa de elementos usada em todas as edições. Arquivos no Drive:
**Agência RA – Vídeos prontos / Acervo RA** (`1du8kMzOV5Us5IKJFXAd7_Yfzoi0VRuf-`).
LUTs e gerador versionados aqui: `lut/*.cube` e `scripts/acervo_ra.py`.

> Decisão (08/12): **não** comprar o pack Elevate Pro (R$ 17/27) — sem licença comercial declarada,
> origem dos arquivos não verificável, "músicas sem copyright" sem fonte. Acervo montado só com
> fontes licenciadas (vidIQ, Freepik/Magnific) e material gerado por nós.

## Conteúdo
| Pasta | Itens | Origem / licença |
|---|---|---|
| Sons 1 | boom cinematográfico, boom revelação, impacto pesado, impacto seco, sub drop, riser 4 s, whoosh (compacto, grave, curto, elástico, cinematográfico grave) | vidIQ (biblioteca do plano) + sintetizados por nós |
| Sons 2 | clique suave/switch, ding confirmação/mensagem, cha-ching, glitch (digitação, laser), pop, batida de coração, máquina de escrever, transição pluck, brilho/shimmer | vidIQ + sintetizado (shimmer) |
| Luz | 4 light leaks dourados, bokeh dourado (nossos); partículas de ouro, partículas estrelas, flare de lente, starburst (Freepik, licença do plano) | ver coluna |
| Textura | grão de filme + poeira/riscos (nosso) | próprio |
| LUT | RA_Luxo, RA_Dourado_Quente, RA_Navy_Cinema, RA_Matte_Elegante | próprio |

Os "light leaks" grátis do Freepik vieram com pessoas no quadro (demonstração) — descartados.
Arquivos de terceiros **não** vão para este repositório público; só LUTs e o gerador.

## Como aplicar (FFmpeg)
- LUT: `-vf lut3d=lut/RA_Luxo.cube` (Luxo = retrospectiva; Navy Cinema = institucional; Dourado Quente = bastidores; Matte = depoimento).
- Luz/partículas (fundo preto): `blend=all_mode=screen:all_opacity=0.6–0.9` sobre o vídeo, nas viradas de compasso. Nunca sobre o rosto na fala.
- Grão: `blend=all_mode=overlay:all_opacity=0.25–0.35` no vídeo inteiro.
- Sons: whoosh 1 frame antes do corte; boom/sub drop no drop do refrão; riser nos 4 s antes; shimmer na logo final; ding/cha-ching só em vídeo de resultado. Volume −18 a −12 dB sob a música.
- Regerar a parte própria: `python3 -I scripts/acervo_ra.py <saida>`.
