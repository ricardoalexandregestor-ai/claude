---
tags: [prompts, meta-ads, auditoria]
---

# Prompts prontos — novidades de Meta Ads (dez/2026)

Colar no Claude Code (notebook, nuvem ou celular via Remote Control) ou no app. Trocar `<cliente>`.
Sem TCPL definido, a referência é o **CPL médio da própria conta** nos últimos 30 dias.

## 1. Prompt mestre (raio-x completo de um cliente)
```
Use as skills analises-meta-ads e motor-de-decisao-meta no cliente <cliente>.
Leia 01-Clientes/<cliente>.md e puxe os dados dos últimos 90 dias pelo conector FACEBOOK META ADS
(se falhar: Pipeboard, depois Supermetrics). Sem TCPL definido, use como meta o CPL médio dos últimos 30 dias.
Entregue, nesta ordem:
1. Nota de saúde 0–10 com os 7 blocos (rastreamento, estrutura, públicos, criativos, aprendizado, verba, medição).
2. Fadiga: quais criativos trocar, renovar ou observar (melhor janela de 7 d vs últimos 7 d).
3. Por que o CPL mudou: participação de CPM, CTR e conversão.
4. Ritmo do mês: projeção de gasto e diário necessário.
5. Verba desperdiçada nos últimos 60 dias.
6. As 3 ações de maior ICE, com ID + nome.
Só leitura: não pause, não ative, não mexa em verba. Registre o resumo na nota do cliente e no diário de hoje.
```

## 2. Carteira inteira (segunda-feira)
```
Use analises-meta-ads §8 em todas as contas ativas de 01-Clientes/00-Clientes.base.
Para cada uma: status (No caminho / Atenção / Agir), até 2 problemas e 1 vitória da semana vs média das 4 anteriores.
Termine com o top 5 de ações da semana na carteira. Só leitura.
```

## 3. Atalhos rápidos
- `Esse criativo cansou? Cliente <cliente>, últimos 30 dias.` → fadiga
- `Por que o CPL de <cliente> subiu essa semana?` → diagnóstico de CPL
- `<cliente> vai estourar ou sobrar verba no mês?` → pacing
- `Onde <cliente> está queimando dinheiro?` → desperdício
- `Os conjuntos de <cliente> estão brigando entre si?` → sobreposição
- `Frequência ideal para <cliente>?` → faixas de frequência

## 4. Comandos do plugin claude-ads (Claude Code)
- `/ads audit meta` — auditoria com pontuação do plugin (cole o CSV do Gerenciador ou use o conector)
- `/ads audit google` — auditoria Google Ads
- `/ads plan` — plano de mídia · `/ads create` — campanha como rascunho · `/ads report` — relatório

## 5. Campanha nova como rascunho
```
/campanha <cliente> <objetivo> <verba/dia>
Monte estrutura, 5 ângulos, 5 textos e 5 títulos por ângulo, passe no auditor-de-politicas-meta.
Crie PAUSADA ou só como rascunho. Não publique.
```
