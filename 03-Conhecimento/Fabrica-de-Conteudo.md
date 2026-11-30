---
tipo: manual
tags: [video, fabrica, reels]
instalado: 2026-11-29
versao: 2026.11.26
---
# Fábrica de Conteúdo com IA — manual de uso

> [!info] Onde fica
> - Fábrica: `C:\Users\Usuario\fabrica-de-conteudo` (fora do vault e fora do OneDrive)
> - Skill global: `C:\Users\Usuario\.claude\skills\editar-video\SKILL.md`. Dispara sozinha em qualquer conversa do Claude Code quando o pedido é de vídeo.
> - Drive (ponte com o celular): `Meu Drive\Fabrica\Entrada\<cliente>\` e `Meu Drive\Fabrica\Prontos\<cliente>\`

> [!warning] Regra de ouro
> Vídeo, áudio e dado de cliente **nunca** entram neste vault: ele é público no GitHub e o Obsidian Git sobe tudo sozinho. Na nota do cliente vai só a linha em `## Vídeos (Fábrica)` (data, tema, estilo, nome do arquivo).

## Como pedir pelo notebook
- Dois cliques em **Fabrica de Conteudo.cmd** na Área de Trabalho: o Claude abre já dentro da Fábrica.
- Ou qualquer conversa do Claude Code, em qualquer pasta (o vault, por exemplo). É só pedir em linguagem normal: "edita o vídeo X da maria-sarto, reel com legenda". Não precisa citar a skill.
- Antes de renderizar, o Claude mostra o `--seco` (passos e tempo) e espera o seu **ok**.

## Como pedir pelo celular
1. O notebook precisa estar **ligado**, com o app **Claude** aberto e o Remote Control ativo nesta pasta (`Documents\claude`).
2. Suba o bruto pelo app do **Google Drive** em `Fabrica/Entrada/<cliente>/`.
3. No app Claude → **Code** → escolha o notebook e peça, por exemplo: "edita o vídeo novo da maria-sarto que subi no Drive, reel com legenda".
4. O Claude copia o bruto para a Fábrica, edita e devolve o final em `Fabrica/Prontos/<cliente>/`. Abra no app do Drive e poste.

## Onde subir os brutos
| Jeito | Para onde vai |
|---|---|
| App do Drive (celular) | `Meu Drive\Fabrica\Entrada\<cliente>\` → copiado para `fabrica-de-conteudo\videos\entrada\<cliente>\` |
| Link do Drive na conversa | baixado para `videos\entrada\<cliente>\` (se for privado, mova para a pasta Entrada) |
| Anexo na conversa | salvo em `videos\entrada\<cliente>\` |
| Direto no notebook | `C:\Users\Usuario\fabrica-de-conteudo\videos\entrada\<cliente>\` |

`<cliente>` = slug em minúsculas com hífen: `agencia-ra` (meus vídeos), `maria-sarto` e assim por diante.

## Onde pegar os prontos
- Celular: `Meu Drive\Fabrica\Prontos\<cliente>\` (MP4 final + capa).
- Notebook: `fabrica-de-conteudo\videos\reels\` ou `videos\topo\`, conforme o estilo. O plano e o `_trabalho` ficam em `videos\<cliente>-<AAAA-MM-DD>-<tema>\`.

## Marca por cliente
A Fábrica usa uma marca ativa só (`marca\`). A marca de cada cliente fica guardada em `fabrica-de-conteudo\marcas\<cliente>\` (é criada quando você pedir "cria a marca da <cliente>"). O Claude troca a marca ativa sozinho antes de editar. Cliente sem marca guardada usa um estilo do kit, anotado na nota dele.

## 5 pedidos de exemplo (do GUIA-DE-PEDIDOS.md)
1. `corta o vídeo que eu gravei no celular em videos/entrada/maria-sarto/<arquivo> e põe legenda`
2. `corta o silêncio do vídeo <caminho> e tira as frases que eu errei ou repeti`
3. `edita o meu igual a esta referência: <link do reel>. O meu vídeo é <caminho>`
4. `põe legenda com a palavra <PALAVRA> em destaque`
5. `faz só uma capa, sem vídeo, com a minha foto <caminho>: título "<linha 1>|<linha 2>" e "<trecho>" em destaque`

Ajuste depois do render: `no segundo <t>, <o que está errado>. Ajusta e refaz só o que mudou`.

## Atualizar
Sai versão nova toda semana. Baixe o ZIP novo na aula da Fábrica (Downloads), abra o Claude na Fábrica (atalho) e digite **/atualizar**. A marca, as chaves e os vídeos não são tocados. A cópia do que mudou fica em `.fabrica\copia\`.

## Primeira configuração
**/onboarding** (dentro da Fábrica): uma página no navegador para escolher estilo, cores, letras, logo e legenda, uns 10 minutos. No fim, diga "terminei o onboarding". O `biblioteca.html`, na raiz da Fábrica, mostra todas as animações (dois cliques).

## Custos
Tudo roda de graça no notebook, inclusive a transcrição (modelo local). Só gasta se houver chave da ElevenLabs no `.env.local` ou nos módulos pagos. A Fábrica sempre para e pergunta antes de um passo pago.
