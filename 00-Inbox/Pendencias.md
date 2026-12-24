# Pendências (travas)

## 🟢 Feito na noite de 2026-11-07
- [x] Post semanal automático **cancelado**.
- [x] Sessões arquivadas: "Aumentar orçamento", "Meta contas bloqueadas", "Configuração de ferramentas".
- [x] PR #1 fechado; trabalho da Sarto + auditoria + Vibehub juntados no `main` (PR #2).
- [x] Obsidian Git: sync automático a cada 10 min (pull ao abrir).
- [x] Vibehub pessoal em `03-Conhecimento/Vibehub/` + script de instalação do arsenal.
- [x] Notas para 16 clientes em `01-Clientes/` + tabela da carteira (`00-Clientes.base`).
- [x] 7 skills de Meta Ads com o contexto da Agência RA.
- [x] CRM RADAR: banco reativado, app em construção no Lovable, guia de CRM e oferta em [[CRM-Trafego]].

## 🟣 Modo Agência (2026-11-15)
- [x] 7 agentes (`.claude/agents/`) e 8 comandos (`.claude/commands/`) criados — ver [[06-Modo-Agencia]].
- [ ] Ligar conectores: Metricool, Firecrawl, TikTok for Business (e Semrush/Similarweb se quiser pagar).
      Página já aberta no Chrome em 15/11 (claude.ai/settings/connectors) — falta você clicar em Conectar.
- [ ] **Perplexity: colar a chave de novo** — MCP já registrado (`--scope user`, conectado), mas a chave gravada
      em 15/11 veio corrompida pelo Ctrl+V (API respondeu 401). Rodar `99-Setup/configurar-perplexity.ps1`
      e colar com o **botão direito**; o script testa a chave antes de gravar. Depois abrir terminal novo.
- [x] **Obsidian Git parado desde 22/10** — causa: o Obsidian ficou fechado desde 23/10 (o plugin só roda com o app aberto).
      Corrigido em 15/11: Obsidian na inicialização do Windows (atalho em Startup) e reaberto; 1º commit automático às 02:30.
- [x] Agentes (7) e comandos (8) conferidos em 15/11. Skills do Vibehub: 26 em `~/.claude/skills` (script não precisou rodar).

## 🟠 HD externo e Drive (2026-11-15)
- [x] F: organizado (estrutura numerada 01–09 + 99 - Revisar Total), duplicados apagados, 216 GB livres.
- [x] 2ª rodada (17–18/11): Orkut restaurado, ocultos, músicas, capas, fotos, documentos, prints — ver [[2026-11-18]].
- [ ] Conferir a Lixeira e esvaziar (o espaço do F: só volta depois). Restaurar = log `Documents\Inventario-lixeira-2026-11-17.csv`.
- [ ] Conferir `F:\01 - Documentos\09 - Escaneados a conferir` (23 PDFs ilegíveis no OCR) e `08 - Fotos de documentos\Imagens do WhatsApp`.
- [ ] Pasta 10 (jurídico): baixar a pasta jurídica do Drive (BO, processo, 3 fotos) com internet boa; prints de conversa não estão no HD — estão no celular.
- [ ] Com internet boa: instalar Google Drive para computador (login 1x), subir material de cliente para as pastas de cada cliente,
      espelhar a estrutura do F: e ligar backup das fotos no Google Fotos (conferir espaço da conta antes: fotos ≈ 17 GB).
- [ ] Séries sem áudio PT: Arrow, Breaking Bad, House of Cards (e parte de Dexter/HTGAWM). Só com áudio que você já tenha.

## 🔴 Só você pode (guia: [[05-Reconectar-Meta-e-Conectores]])
- [ ] **Tornar o repositório `claude` privado** — hoje é público (IDs e gastos de contas, dados de cliente).
- [x] **Pipeboard reconectado** (09/11): 20 contas lidas.
- [x] **Reconectar** "FACEBOOK META ADS" e vidIQ — feito, conferido em 24/12.
- [ ] **Supermetrics e Motion** — remover (teste expirado / sem workspace) ou assinar/configurar.
- [ ] **Windsor** — desligar 14 contas (plano grátis = 1) ou desconectar o Windsor.
- [x] **Campanha GPS (ADELAIDE)** — conferido em 09/11: PAUSADA.
- [ ] **Apagar branches velhos** no GitHub (`compassionate-cori`, `skills-meta-ads`, `kind-carson`, `new-session`): o Claude foi bloqueado pela trava de segurança. GitHub → Branches → lixeira.
- [ ] **Limpar conectores** incompletos/repetidos e tirar o Health Data Avatar das auditorias de Instagram.
- [ ] **CRM**: pedir no Lovable "corrija todos os erros de build e typecheck" (1 mensagem), olhar a prévia e clicar Publish.
- [x] Arsenal Vibehub no notebook (26 skills, conferido 15/11). - [ ] Criar a chave da ElevenLabs.

## Resolvidas em 2026-10-21
- [x] **ffmpeg 9.0.2 e yt-dlp 2026.08.19** instalados via winget — skills de vídeo destravadas.
- [x] **CLI `claude` 2.1.307** instalado (falta só pôr a pasta no PATH, ver abaixo).
- [x] **Branch `claude/zealous-knuth-pb7bs6`** apagado no local e no GitHub (estava todo no `main`).
- [x] **Energia** — na tomada o notebook já está configurado para nunca suspender.
- [x] **Limpeza do Downloads (22/10)** — 26 arquivos (96,6 MB) enviados para a Lixeira:
      14 instaladores `Claude Setup` e 12 zips de skills já instaladas. Dá pra restaurar.
- [x] **Skills de Obsidian (kepano)** — em `.claude/skills/` do vault (vêm junto no clone).
- [x] **Instalar as skills do Vibehub** — 23 em `~/.claude/skills` no notebook.
- [x] **Obsidian no notebook** — vault registrado, aberto e plugin Obsidian Git 2.42.0 instalado.
- [x] **Juntar o vault no `main`** — merge feito, 13 skills no `main`, README unificado.

## Abertas — só eu posso resolver
- [x] **PATH do CLI `claude`** — resolvido em 15/11 (`claude --version` = 2.1.307, login feito, Remote Control ligado).
      Antes: — o binário está em `C:\Users\Usuario\.local\bin\claude.exe`,
      mas a pasta não entrou no PATH. Rodar uma vez no PowerShell e reabrir o terminal:
      `[System.Environment]::SetEnvironmentVariable("Path", [System.Environment]::GetEnvironmentVariable("Path","User") + ";$HOME\.local\bin", "User")`
- [ ] **Perplexity MCP** — MCP oficial confirmado (`perplexityai/modelcontextprotocol`).
      Depende do CLI `claude`. Comandos prontos em `99-Setup/03-Skills-e-Conectores.md`.
      Chave em https://www.perplexity.ai/settings/api, guardada em `PERPLEXITY_API_KEY`.
- [x] **Conector Adspirer** — conectado (só enxerga `BM- ANTONIO JUNIOR`).
- [ ] **Stripe MCP** — desde 31/10/2026 só aceita Agent Key ou OAuth. Só importa se for ligar a Stripe.
- [ ] **GitHub sem escrita no `ricardinhonego-cmd/meu-primeiro-projeto`** — instalar o app Claude
      nesse repositório: https://github.com/apps/claude/installations/select_target


## Abertas — projetos
- [ ] **Inventário Maria Sarto** — push autorizado; pedido enviado à sessão original em 2026-10-01.
- [ ] **OpenJarvis** — `cd ~/jarvis && uv run jarvis doctor` e colar a saída pro Claude.
      Alternativa recomendada pelo Vibehub: Vibehub OS (skill `setup-vibehub-os`).
- [ ] **CRM de tráfego pago** — reconstruído no Lovable em 07/11; ver [[CRM-Trafego]].
- [x] **Aumentar orçamento (26/10)** — cancelado pelo Ricardo em 07/11.
- [x] **Meta Ads (contas bloqueadas)** — resolvido em 22/10: nenhuma conta bloqueada ([[Meta-Contas-Status]]). Arquivar a sessão.
- [ ] **Limite semanal** — evitar abrir várias sessões paralelas para o mesmo assunto.
