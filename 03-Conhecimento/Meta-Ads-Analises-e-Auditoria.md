---
tags: [conhecimento, meta-ads, auditoria, metodo]
fonte: página "Skill Ads" (@ralph.ecom) + repositórios públicos claude-ads, metaflow-marketing-skills, marketing-skills (MIT), google-ads-skills (Apache), google/skills — lido em 2026-12-10
---

# Meta Ads — Análises e Auditoria (pacote "Skill Ads")

Virou a skill **`analises-meta-ads`** (`.claude/skills/analises-meta-ads/`) e refinou `motor-de-decisao-meta` e `criativo-de-anuncio`.
Ligação com o motor: [[03-Conhecimento/Meta-Ads-Motor-de-Decisao]].

## O que a página indicava
| # | Pacote | O que é | Situação no vault |
|---|---|---|---|
| 1 | **claude-ads** (AgriciDaniel, MIT) | plugin `paid-ads`: 34 skills, `/ads audit meta`, `/ads audit google`, `/ads plan`, `/ads create`, `/ads report` | **ativo** no projeto |
| 2 | **metaflow-marketing-skills** (MIT) | 29 skills (Meta/Google + muito SEO) | **ativo** no projeto + absorvido na skill |
| 3 | google-ads-skills (itallstartedwithaidea, Apache) | 5 skills de Google Ads | substituído por agent-skills; não instalado |
| 4 | google/skills (oficial) | 241 skills (Google Ads API, GA4, Data Manager) | só se for operar Google Ads via API |
| 5 | marketing-skills (irinabuht12-oss, MIT) | 49 análises (fadiga, sobreposição, CPA, pacing…) | 9 análises Meta absorvidas na skill, **sem** o conector Ryze |
| 6 | google/filonov (bônus) | análise de criativos em escala | não instalado |

## Regras que entraram (resumo)
- **Fadiga**: melhor janela de 7 d vs últimos 7 d — CPR +25%, CTR/hook −20%, CPM +30%, descontando a conta inteira. Freq ≥ 2,5 só reforça. Só com ≥ 10 dias e ≥ 20 resultados.
- **CPL = CPM ÷ (1000 × CTR × conversão)** — decompor antes de culpar o criativo; log-share diz quanto cada fator puxou.
- **Sobreposição**: < 15% limpo, 15–30% monitorar, > 30% consolidar; custo só se CPM ≥ 15% acima.
- **Anomalia**: z > 2 vs 14 dias; quebras duras = gasto 0, 0 conversão, gasto > 2× diário.
- **Pacing**: projeção = gasto + ritmo 7 d × dias restantes; alerta > 115% / < 85%.
- **Desperdício**: 60 dias; gasto ≥ 2× meta sem resultado ou CPR > 2× média.
- **Frequência**: inflexão = CPR +30% vs melhor faixa; padrão 2,5 topo / 5 remarketing; > 4 no criativo derruba conversão.
- **Rastreamento**: CAPI obrigatória, EMQ ≥ 7, servidor ≥ 75% do navegador, Meta vs planilha entre 60% e 110%.
- **Aprendizado**: < 20% do gasto em aprendizado; consolidar 5+ conjuntos limitados em 2–3.
- **Resumo semanal**: semana vs média de 4; material = 15% + 1 dia de verba; máx. 5 problemas e 3 vitórias.

## 4 regras de segurança da página
Começar só leitura (colar relatório) · cuidado com conectores de terceiros · IA sugere, Ricardo aprova (rascunho/pausado) · conferir no Gerenciador.

## Plugins — já instalados no projeto
Ativados em `.claude/settings.json` (valem em toda sessão do Claude Code aberta neste vault; na primeira vez o Claude Code pede para confiar no marketplace — aceitar).
Prompts de uso: [[03-Conhecimento/Prompts-Skill-Ads]].

Instalação manual, se precisar (Claude Code (terminal em `Documents\claude`):
```
/plugin marketplace add AgriciDaniel/claude-ads
/plugin install paid-ads@ai-marketing-hub-claude-ads
```
(A página fala em `claude-ads@...`; no repositório o plugin se chama **`paid-ads`**.) Metaflow, se quiser:
```
/plugin marketplace add narayan-metaflow/metaflow-marketing-skills
/plugin install metaflow-marketing-skills@metaflow-marketing-skills
```
Os dois são MIT e não têm hooks. Cada plugin soma descrições de skills ao contexto de toda sessão — instalar só se for usar.
