# Skills, conectores e MCPs

> Nunca guarde chaves de API neste repositório. As chaves ficam em variáveis de ambiente
> do sistema ou no gerenciador de conectores do app — nunca em arquivo versionado.

## Instalar as skills do Vibehub no notebook
Rode no terminal do notebook (o servidor na nuvem recebe 403 em `auth.vibehub.academy`).

### Windows (PowerShell)
```powershell
$d="$HOME\.claude\skills"; New-Item -ItemType Directory -Force $d | Out-Null; Set-Location $d
"setup-vibehub-os","vha-vibe-marketing-completo","tom-de-voz","gerar-roteiros","roteiros-virais",
"publicar-agendar-posts","automacao-direct","prospeccao-com-agentes","gerar-sequencia-stories",
"briefing-de-site","criar-site-motion","revisar-seguranca" | ForEach-Object {
  Invoke-WebRequest "https://auth.vibehub.academy/storage/v1/object/public/skills/$_.zip" -OutFile "$_.zip"
  Expand-Archive "$_.zip" -DestinationPath . -Force; Remove-Item "$_.zip"; "ok $_"
}
```
O pacote `vha-vibe-marketing-completo` traz 11 skills dentro. Total instalado: **23**.

## Skills do vault no app Claude
As skills de `.claude/skills/` valem sozinhas no Claude Code. No app (claude.ai/celular) subir os zips de
[[99-Setup/Skills-para-o-app/LEIA-ME|Skills-para-o-app]] em Configurações → Capacidades → Skills.

## Plugins de anúncios (ativos no projeto via `.claude/settings.json`)
`claude-ads` (plugin `paid-ads`, comandos `/ads audit meta|google`, `/ads plan`, `/ads report`) e `metaflow-marketing-skills`.
Comandos de instalação e avaliação em [[03-Conhecimento/Meta-Ads-Analises-e-Auditoria]]. O conteúdo útil já está na skill `analises-meta-ads`.

## Conectores do app (claude.ai → Configurações → Conectores)
| Ferramenta | Status | Observação |
|---|---|---|
| Canva | conectado | criar/editar/exportar designs |
| GitHub | conectado | falta escrita no `meu-primeiro-projeto` (ver Pendências) |
| Gmail · Drive · Agenda | conectado | |
| Notion · Trello | conectado | |
| Meta Ads (oficial) | **reconectar** (07/11) | `needs_reconnect` no app |
| Pipeboard Meta Ads | **reconectar o Facebook** (07/11) | https://pipeboard.co/connections |
| Windsor.ai | **leitura pausada** | plano grátis = 1 conta; há 15 ligadas |
| Supabase · Lovable | conectado | |
| vidIQ | **reconectar** (07/11) | |
| Magnific · Apify | conectado | |
| Vibehub | conectado | aulas, arsenal, prompts, templates |
| Adspirer | conectado | só `BM- ANTONIO JUNIOR` (Meta) + LinkedIn Sarto; cota 11/15 no mês |

Auditoria completa dos conectores: [[2026-11-07-Auditoria-Geral]].

## MCPs do arsenal Vibehub
| MCP | Endereço | Chave |
|---|---|---|
| Meta Ads | `https://mcp.facebook.com/ads` | conta Meta |
| Higgsfield | `https://mcp.higgsfield.ai/mcp` | conta Higgsfield (paga) |
| Firecrawl | `https://docs.firecrawl.dev/mcp-server` | `FIRECRAWL_API_KEY` (tem plano grátis) |
| Supabase | `https://supabase.com/docs/guides/getting-started/mcp` | token do projeto |
| Stripe | `https://docs.stripe.com/mcp` | Agent Key (ver aviso abaixo) |

## Perplexity MCP (oficial)

- Repositório oficial: https://github.com/perplexityai/modelcontextprotocol
- Documentação: https://docs.perplexity.ai/docs/getting-started/integrations/claude-code
- Pacote oficial: `@perplexity-ai/mcp-server`
- Ferramentas: `perplexity_search`, `perplexity_ask`, `perplexity_research`, `perplexity_reason`
- **Exige o CLI `claude`**, que não está instalado neste notebook.

Passo 1 — guardar a chave como variável de ambiente (a chave nunca entra no repositório):
```powershell
[System.Environment]::SetEnvironmentVariable("PERPLEXITY_API_KEY","COLE_A_CHAVE_AQUI","User")
```
Passo 2 — registrar o MCP no escopo de usuário (abra um PowerShell novo depois do passo 1):
```powershell
claude mcp add --scope user perplexity --env PERPLEXITY_API_KEY=$env:PERPLEXITY_API_KEY -- npx -y @perplexity-ai/mcp-server
```
Alternativa remota (sem instalar nada, login pelo `/mcp`):
```powershell
claude mcp add --scope user --transport http perplexity https://api.perplexity.ai/mcp
```
Conferir depois: `claude mcp list` e `/mcp` dentro da sessão.
Chave em https://www.perplexity.ai/settings/api — **paga por uso**.

> A sintaxe do `claude mcp add` mudou entre versões. Confirme na documentação oficial
> antes de colar, se o comando reclamar.

## MCPs pesquisados (status em 2026-10-21)
| Ferramenta | MCP oficial? | Chave paga? | Como instalar |
|---|---|---|---|
| Perplexity | **sim** (`perplexityai/modelcontextprotocol`) | sim, por uso | ver seção acima |
| Firecrawl | sim (`firecrawl-mcp`) | plano grátis disponível | `npx -y firecrawl-mcp` |
| Stripe | sim (Agent Toolkit) | chave da conta | remoto `https://mcp.stripe.com` |
| Higgsfield | sim (no arsenal) | sim | endpoint remoto acima |
| Manus | **não** — só de terceiros | sim | tem API oficial (`api.manus.ai`), MCP é comunitário |
| Hubla | não confirmado | — | sem documentação pública localizada (busca sem resultado) |
| Behance | **não** — API fora do ar desde 2021 | — | Adobe nunca restaurou; portal de dev removido |
| YouTube Create | não | — | app de celular, sem API |
| Node | não se aplica | — | é runtime, não MCP (já instalado: v26.7.0) |

> **Stripe — prazo:** a partir de 31/10/2026 o MCP da Stripe deixa de aceitar secret key de
> acesso total. É preciso migrar para Agent Key ou OAuth.

> Regra: **não instalar MCP de repositório não oficial.** Manus, Hubla e Behance ficam de fora
> até existir fonte oficial.

## Ferramentas do sistema exigidas pelas skills
| Ferramenta | Status | Instalar |
|---|---|---|
| Git 2.55.0 | ok | — |
| Node 26.7.0 / npm 11.19.0 | ok | — |
| Python 3.15.0 | ok | — |
| ffmpeg 9.0.2 | ok (21/10) | — |
| yt-dlp 2026.08.19 | ok (21/10) | — |

## Aulas do Vibehub sobre este setup
- Módulo 2, Aula 2 — Ambiente: https://vibehub.academy/app/academy/modulo-2-a-base/ambiente
- Módulo 4, Aula 1 — Preparando o Ambiente: https://vibehub.academy/app/academy/modulo-4-ambiente/preparando-o-ambiente
- Vibe Business, Aula 2 — Setup Inicial: https://vibehub.academy/app/academy/trilha-vibe-business/vb-setup-conectores
- Vibe Business, Aula 8 — Vibehub OS (Jarvis): https://vibehub.academy/app/academy/trilha-vibe-business/vb-vibehub-os-jarvis
- Jarvis · Vibehub OS: https://vibehub.academy/app/academy/jarvis/jv-jarvis-vibehub-os
