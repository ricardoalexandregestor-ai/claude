# CLAUDE.md — Cérebro do Ricardo

Este repositório é o **cérebro central** do Ricardo: um vault do Obsidian versionado no GitHub.
Toda sessão do Claude (Code no notebook, nuvem ou app) começa lendo este arquivo.

## Quem sou eu
- **Ricardo Alexandre Dos Santos Nascimento** — dono da **Agência RA**, gestor de tráfego pago.
- Portfólio de ~16 contas Meta Ads (2021–2026). Clientes locais e infoprodutos.
- Aluno do **Vibehub Academy** (Vibe Marketing / Vibe Business / Vibe Coding).
- Assinaturas: Claude, Canva, CapCut, Gemini.

## Como o Claude deve trabalhar comigo
- Responder **sempre em português do Brasil**, direto, sem enrolação.
- Antes de começar do zero, conferir: `03-Conhecimento/` (Vibehub em `03-Conhecimento/Vibehub/`), skills instaladas e o arsenal do Vibehub (MCP `vibehub`).
- Pedido sobre um cliente → ler primeiro `01-Clientes/<cliente>.md` (há nota para as 17 contas). Visão da carteira: `01-Clientes/00-Clientes.base`.
- Registrar decisões e entregas na nota do cliente em `01-Clientes/` e no diário `05-Diario/AAAA-MM-DD.md`.
- Nunca colocar senhas, tokens ou chaves de API neste repositório.
- **Repositório público** enquanto não virar privado: não subir dado sensível de cliente
  (CPF, telefone, contrato, transcrição de aula, valores negociados) até a visibilidade mudar.
- Ações que gastam dinheiro ou mudam campanha (ativar, pausar, verba) só com "sim" explícito.

## Decisões vigentes
- **Adelaide Viana / GPS**: cliente parou o tráfego (07/11). Campanha 23859542649940790 **pausada** (conferido em 09/11).
- **Post semanal automático**: cancelado (07/11).
- **Obsidian Git**: sincroniza sozinho a cada 10 min (pull + commit + push) **só com o Obsidian aberto** —
  ele abre com o Windows (atalho em Startup, desde 15/11). O Claude trabalha no branch da sessão
  e junta no `main` via PR quando o Ricardo pede.

## Modo Agência (agentes e comandos)
O Claude funciona como a equipe da Agência RA. Agentes em `.claude/agents/`, comandos em `.claude/commands/`.

| Agente | Quando usar |
|---|---|
| `estrategista` | posicionamento, oferta, funil, verba e metas |
| `gestor-trafego` | ler, diagnosticar e montar campanhas (cria sempre PAUSADA) |
| `analista-dados` | raio-x, alertas de meta, relatórios |
| `copywriter` | anúncios, LP, WhatsApp (revisa políticas da Meta) |
| `diretor-criativo` | ângulos, roteiros, artes e vídeos |
| `social-media` | calendário orgânico, roteiros, agendamento |
| `pesquisador` | concorrentes, Biblioteca de Anúncios, tendências com fonte |

Comandos: `/bom-dia` · `/raio-x [cliente|carteira]` · `/relatorio [cliente]` · `/campanha [cliente] [objetivo] [verba]` ·
`/criativos [cliente]` · `/novo-cliente [nome]` · `/pesquisa [tema]` · `/conteudo-semana [cliente]`.
Plano de conectores para o modo agência: `99-Setup/06-Modo-Agencia.md`.

## Economia de tokens
- **Vídeo (Fábrica)**: editar no notebook, lendo os vídeos direto do Google Drive para computador (G:), sem baixar nem
  compartilhar link. Ferramentas e padrão RA em `99-Setup/fabrica-extras/` (ler o README antes; não recriar scripts).
  Acervo do Ricardo: `03-Conhecimento/Acervo-RA.md`. Nunca abrir pasta do Drive como "qualquer pessoa com o link".
- Respostas curtas e diretas. Sem repetir o pedido, sem resumo final redundante.
- Pedidos recorrentes (tráfego, campanha, criativo, copy, carrossel): ir direto na skill
  correspondente, sem perguntar o que já está definido aqui ou na nota do cliente.
- Ler só o trecho necessário de um arquivo; não repetir busca já feita na conversa.
- Só perguntar quando a resposta mudar o que será feito.
- Um assunto por sessão; não abrir várias sessões paralelas para o mesmo tema.
- Subagente só quando a tarefa for grande e independente — cada um recarrega contexto.

## Onde ficam as skills
| Local | O que tem |
|---|---|
| `.claude/skills/` (este vault) | 18 skills: 11 de Meta Ads + 6 de formato Obsidian + `edicao-video-ra`. Versionadas no Git, valem em qualquer máquina que clonar. Zips para o app em `99-Setup/Skills-para-o-app/`. |
| `~/.claude/skills` (notebook) | 26 skills do arsenal Vibehub. Só neste notebook, **não** versionadas. |
| Plugin `anthropic-skills` | Fornece `estrutura-campanha-funil`, `matheus-zappiello`, `copy-lp-queiroz` e outras. Gerenciado pelo app, fora das duas pastas acima. |
| Plugin `paid-ads` (notebook) | Paid Ads v3 (AgriciDaniel/claude-ads, MIT): 34 skills de auditoria, desperdício, orçamento, criativo e relatório para 12 plataformas. Só leitura por padrão. Instalar: `claude plugin install paid-ads --marketplace agricidaniel/claude-ads`. Comandos `/paid-ads:ads setup`, `/paid-ads:ads audit meta`, `/paid-ads:ads report`. |

## Skills por tarefa
- **Tráfego pago (método)**: `gestao-trafego-ra`, `estrutura-campanha-funil`, `matheus-zappiello`.
- **Meta Ads (rotina da conta / motor de decisão)**: `motor-de-decisao-meta` (TCPL, teto de anúncios, fair-share d7,
  desligar/rotacionar/escalar, leitura diária com 1 proposta, auditoria mensal, script `ads.py`). Resumo: `03-Conhecimento/Meta-Ads-Motor-de-Decisao.md`.
- **Meta Ads (auditoria e análises, só leitura)**: `analises-meta-ads` (nota 0–10 + ICE, fadiga, sobreposição, diagnóstico de CPL,
  anomalia, pacing, desperdício, frequência, resumo semanal, prompts prontos). Resumo: `03-Conhecimento/Meta-Ads-Analises-e-Auditoria.md`.
- **Auditoria de conta (nota, desperdício, relatório padrão)**: plugin `paid-ads` (`/paid-ads:ads audit meta` com CSV do Gerenciador). O método da agência continua sendo o `gestao-trafego-ra`.
- **Meta Ads (operação)**: `diagnostico-de-campanha-meta`, `calculadora-de-metas-meta`,
  `estrutura-de-campanha-meta`, `estrategista-de-criativos-meta`, `copy-de-anuncio-meta`,
  `auditor-de-politicas-meta`, `relatorio-para-cliente-meta`.
- **Criativo e concorrência**: `criativo-de-anuncio` (variações em escala, iteração por dados, IA de imagem/vídeo/voz),
  `extrator-anuncios-concorrentes` (Biblioteca de Anúncios → ângulos).
- **Edição de vídeo (padrão RA)**: `edicao-video-ra` (motor + estilos em `03-Conhecimento/Edicao-Video/`).
- **Conteúdo / vídeo**: `editar-video (Fábrica de Conteúdo)`, `carrosseis-paper`, `recriar-carrossel`, `recriar-carrossel-image-gen`,
  `reels-aula-paper`, `paper-design`, `edit-videos`, `cortes-multi-perfil`,
  `headlines-youtube`, `thumbnails-youtube`, `gerar-roteiros`, `roteiros-virais`,
  `gerar-sequencia-stories`, `tom-de-voz`.
- **Sites e captação**: `copy-lp-queiroz`, `gerar-iscas`, `briefing-de-site`, `criar-site-motion`.
- **Prospecção e publicação**: `prospeccao-com-agentes`, `publicar-agendar-posts`, `automacao-direct`.
- **Infra**: `setup-vibehub-os`, `revisar-seguranca`, `vha-vibe-marketing`.
- **Formato Obsidian**: `obsidian-markdown`, `obsidian-bases`, `obsidian-cli`, `json-canvas`, `knap`, `defuddle`.

## Edição de vídeo
- **Fábrica de Conteúdo com IA** em `C:\Users\Usuario\fabrica-de-conteudo` (skill global `editar-video`, dispara sozinha).
  Manual: `03-Conhecimento/Fabrica-de-Conteudo.md`.
- Fluxo do Drive: bruto em `Meu Drive\Fabrica\Entrada\<cliente>\` → copiado para a Fábrica → editado →
  final em `Meu Drive\Fabrica\Prontos\<cliente>\`.
- **Nunca** pôr vídeo, áudio ou dado de cliente neste vault. Na nota do cliente vai só a linha em `## Vídeos (Fábrica)`.
- Pelo celular, a porta de entrada é esta pasta (`Documents\claude`) via Remote Control.
- Estilos RA (executivo, cinema, retrospectiva), Acervo RA (sons, luzes, LUTs) e regras do Ricardo: skill `edicao-video-ra`.
  Usar junto com a Fábrica: a Fábrica é o motor no notebook; `edicao-video-ra` dá o padrão visual RA.

## Mapa do vault
| Pasta | Conteúdo |
|---|---|
| `00-Inbox/` | Ideias e pedidos soltos, para triar depois |
| `01-Clientes/` | Uma nota por cliente (briefing, contas, campanhas, histórico) |
| `02-Projetos/` | Projetos próprios — **CRM RADAR** (`CRM-Trafego.md`, app no Lovable), OpenJarvis |
| `03-Conhecimento/` | Métodos, aulas do Vibehub, processos |
| `04-Templates/` | Modelos de nota (cliente, diário) |
| `05-Diario/` | Notas diárias |
| `99-Setup/` | Guias de instalação e configuração |

## Ambiente do notebook
- Git 2.55.0 · Node 26.7.0 · npm 11.19.0 · Python 3.15.0 · Obsidian 1.14.4 com Obsidian Git 2.42.0.
- ffmpeg 9.0.2, yt-dlp 2026.08.19, jq, uv, Pillow, numpy, librosa, google-genai instalados (out/2026).
- CLI `claude` 2.1.307 em `~\.local\bin`, **no PATH** e logado (15/11). Permissões amplas em `~\.claude\settings.json`
  (acceptEdits + allow geral; bloqueia só comandos destrutivos).
- **Remote Control** ativo em `Documents\claude` (modo same-dir): pedir pelo app → Code escolhendo o notebook.
- Whisper local não roda no Python 3.15 (sem PyTorch) → transcrição via ElevenLabs Scribe.
- Windows: 815 GB livres de 931 GB. Na tomada **não suspende nem desliga a tela** — bom para sessões longas.

## Conectores (claude.ai → Conectores) — conferido em 2026-11-07
- **Funcionando**: Canva · GitHub · Gmail · Drive/Docs/Sheets/Slides · Agenda · Notion · Trello ·
  Supabase · Lovable · Magnific · Apify · Vibehub · Brightdeck · Adobe · morphix · Motion · Supermetrics.
- **Meta Ads**: em 15/11 o **conector oficial "FACEBOOK META ADS" voltou** (21 contas; 4 ainda sem MCP liberado pela Meta)
  e o **Pipeboard bateu o limite semanal do plano grátis**. Usar o oficial para ler; Pipeboard quando o limite renovar. O conector oficial "FACEBOOK META ADS"
  e o vidIQ podem ainda pedir reconexão; Windsor bloqueado (plano grátis = 1 conta); Adspirer só enxerga
  `BM- ANTONIO JUNIOR` (cota 11/15 no mês). Antes de operar campanha, conferir qual está vivo.
Sem conector oficial: **CapCut** (usar Remotion/Magnific/vidIQ) e **Gemini** (chave de API/OpenRouter).
Tabela completa de conectores e MCPs em `99-Setup/03-Skills-e-Conectores.md`.
