# Skills para o app Claude (claude.ai / desktop / celular)

No **Claude Code** (notebook, nuvem, Remote Control) as skills já carregam sozinhas de `.claude/skills/` deste vault.
No **app Claude** é preciso subir cada skill uma vez:

1. claude.ai → **Configurações → Capacidades (Capabilities) → Skills** → **Enviar skill** (Upload skill).
2. Enviar cada `.zip` desta pasta:
   - `motor-de-decisao-meta.zip`
   - `criativo-de-anuncio.zip`
   - `extrator-anuncios-concorrentes.zip`
   - `analises-meta-ads.zip`
3. Deixar as quatro ligadas. Elas disparam sozinhas pelo assunto (ou peça pelo nome).

No app, o `ads.py` não roda (não há terminal): lá a skill usa os conectores (FACEBOOK META ADS, Pipeboard, Supermetrics).

Regerar os .zip depois de editar uma skill (no notebook, PowerShell, dentro de `.claude\skills`):
```powershell
"motor-de-decisao-meta","criativo-de-anuncio","extrator-anuncios-concorrentes","analises-meta-ads" | % { Compress-Archive $_ "..\..\99-Setup\Skills-para-o-app\$_.zip" -Force }
```
