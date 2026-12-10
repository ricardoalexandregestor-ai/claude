#!/usr/bin/env python3
"""
ads.py — cliente da Marketing API da Meta para o motor de decisão da Agência RA. Só stdlib (Python 3.11+).
Adaptado do pacote "Skills Meta Ads" (original em euro/UE) para R$ e Brasil.

Uso:
  ads.py --client <pasta 06-ads do cliente> <comando> [opções]
  (ou: export ADS_DIR=<pasta 06-ads>)

A pasta 06-ads fica FORA do vault (tem .env com token e leads.csv com dado pessoal).

Leitura (o agente roda sozinho):
  status                                   conta, pagamento, limite, campanhas
  numbers [--days N] [--level campaign|adset|ad] [--by country|region|platform|placement]
  leads [--form ID] [--days N] [--json]    leads crus da Meta
  sync-leads [--json]                      leads novos → leads.csv (mostra só os novos)
  open-leads [--json]                      leads do leads.csv sem resposta
  mark-lead <email|nome> --by <nome> [--channel email|whatsapp|ligacao] [--outcome ...] [--note ...]
  preview <creative_id>
  ad-status [--json]                       revisão / reprovações

Mexem em dinheiro ("sim" escrito do Ricardo):
  launch <launch.toml> [--dry-run]         cria tudo PAUSADO
  go <launch.toml> --week N                liga campanha+conjunto+anúncios da semana
  activate <id> | pause <id>               campanha / conjunto / anúncio
  budget <adset_id> <R$/dia>               máx +20% e máx ADS_MAX_DAILY
  create-audience | delete <id>

Toda escrita é registrada em <06-ads>/api-log.md.
"""
import argparse, json, mimetypes, os, sys, time, tomllib, uuid, urllib.request, urllib.parse, urllib.error
from datetime import datetime, timedelta
from pathlib import Path

V = "v24.0"
G = f"https://graph.facebook.com/{V}/"
SYM = os.environ.get("ADS_CURRENCY_SYMBOL", "R$")
EU = {"AT", "BE", "BG", "HR", "CY", "CZ", "DK", "EE", "FI", "FR", "DE", "GR", "HU", "IE", "IT", "LV", "LT", "LU",
      "MT", "NL", "PL", "PT", "RO", "SK", "SI", "ES", "SE"}
OUTCOMES = ["respondeu", "ligacao", "serio", "visita", "sem-interesse", "sem-resposta", "falso"]


# ---------- setup ----------
def missing(v) -> bool:
    return not v or v.upper().startswith(("PASTE", "COLE"))


def load_env(d: Path) -> dict:
    env = {}
    f = d / ".env"
    if not f.exists():
        sys.exit(f"falta {f}")
    for line in f.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            env[k.strip()] = v.split(" #")[0].strip().strip('"').strip("'")
    for k in ("META_ACCESS_TOKEN", "AD_ACCOUNT_ID"):
        if missing(env.get(k)):
            sys.exit(f"{k} faltando em {f}")
    if missing(env.get("PAGE_ID")):  # acha a página sozinho (o .env às vezes é reescrito à mão)
        pages = json.load(urllib.request.urlopen(f"{G}me/accounts?fields=id,name&access_token={env['META_ACCESS_TOKEN']}")).get("data", [])
        if len(pages) != 1:
            sys.exit(f"PAGE_ID faltando em {f} e {len(pages)} páginas encontradas: escreva à mão")
        env["PAGE_ID"] = pages[0]["id"]
        with f.open("a", encoding="utf-8") as fh:
            fh.write(f"\nPAGE_ID={env['PAGE_ID']}\n")
        print(f"PAGE_ID recuperado: {pages[0]['name']}")
    env["ADS_MAX_DAILY"] = env.get("ADS_MAX_DAILY") or env.get("ADS_MAX_DAILY_EUR") or "150"
    return env


class Meta:
    def __init__(self, env: dict, d: Path):
        self.t, self.act, self.page = env["META_ACCESS_TOKEN"], env["AD_ACCOUNT_ID"], env["PAGE_ID"]
        self.ig = None if missing(env.get("IG_USER_ID")) else env["IG_USER_ID"]
        self.max_daily = float(env["ADS_MAX_DAILY"])
        self.dir = d
        self._page_token = None

    def _call(self, method, path, params=None, data=None, files=None, token=None):
        params = dict(params or {})
        params["access_token"] = token or self.t
        url = G + path.lstrip("/")
        if method == "GET":
            url += "?" + urllib.parse.urlencode(params)
            req = urllib.request.Request(url)
        elif files:
            body, ctype = multipart({**params, **(data or {})}, files)
            req = urllib.request.Request(url, data=body, method="POST", headers={"Content-Type": ctype})
        else:
            allp = {k: v for k, v in {**params, **(data or {})}.items() if v is not None}
            allp = {k: (json.dumps(v) if isinstance(v, (dict, list)) else v) for k, v in allp.items()}
            req = urllib.request.Request(url, data=urllib.parse.urlencode(allp).encode(), method=method)
        for attempt in range(6):
            try:
                with urllib.request.urlopen(req, timeout=600) as r:
                    if method != "GET": time.sleep(1.2)  # respiro entre escritas: conta nova é frágil
                    return json.load(r)
            except urllib.error.HTTPError as e:
                err = json.load(e).get("error", {})
                if err.get("code") in (17, 613, 80004) and attempt < 5:
                    wait = 90 * (attempt + 1); print(f"  … limite de requisições da Meta, esperando {wait}s", flush=True); time.sleep(wait); continue
                raise SystemExit(f"ERRO META {err.get('code')}: {err.get('message')} "
                                 f"{err.get('error_user_msg', '')} [{path}]")

    def get(self, path, token=None, **params):
        return self._call("GET", path, params, token=token)

    def post(self, path, **data):
        r = self._call("POST", path, data=data)
        self.log(f"POST {path} {json.dumps({k: v for k, v in data.items() if k not in ('source',)}, ensure_ascii=False)[:300]} → {r}")
        return r

    def page_token(self):
        if not self._page_token:
            self._page_token = self.get(self.page, fields="access_token")["access_token"]
        return self._page_token

    def log(self, msg):
        stamp = datetime.now().strftime("%Y-%m-%d %H:%M")
        with (self.dir / "api-log.md").open("a", encoding="utf-8") as fh:
            fh.write(f"- {stamp} · {msg}\n")


def multipart(fields: dict, files: dict):
    b = uuid.uuid4().hex
    out = bytearray()
    for k, v in fields.items():
        out += f"--{b}\r\nContent-Disposition: form-data; name=\"{k}\"\r\n\r\n{v}\r\n".encode()
    for k, p in files.items():
        p = Path(p)
        ct = mimetypes.guess_type(p.name)[0] or "application/octet-stream"
        out += f"--{b}\r\nContent-Disposition: form-data; name=\"{k}\"; filename=\"{p.name}\"\r\nContent-Type: {ct}\r\n\r\n".encode()
        out += p.read_bytes() + b"\r\n"
    out += f"--{b}--\r\n".encode()
    return bytes(out), f"multipart/form-data; boundary={b}"


def money(cents) -> str:
    return f"{SYM} {int(cents) / 100:.2f}"


def daily_of(s: dict) -> float:
    return float(s.get("daily_budget", s.get("daily_budget_eur", 0)))


# ---------- leitura ----------
def cmd_status(m: Meta, a):
    acc = m.get(m.act, fields="name,account_status,currency,amount_spent,spend_cap,funding_source_details,disable_reason")
    st = {1: "ACTIVE", 2: "DISABLED", 3: "UNSETTLED", 7: "PENDING_RISK_REVIEW", 9: "IN_GRACE_PERIOD", 100: "PENDING_CLOSURE"}.get(acc["account_status"], acc["account_status"])
    fund = acc.get("funding_source_details", {}).get("display_string", "NENHUM ⚠️")
    cap = acc.get("spend_cap", "0")
    print(f"{acc['name']} · {st} · {acc['currency']} · gasto total {money(acc['amount_spent'])}")
    print(f"pagamento: {fund}")
    print(f"limite da conta: {'NÃO DEFINIDO ⚠️' if cap in ('0', 0, None) else money(cap)} · teto diário do motor: {SYM} {m.max_daily:.0f}")
    igs = m.get(m.act + "/instagram_accounts", fields="username").get("data", [])
    print(f"instagram na conta de anúncios: {', '.join('@' + i['username'] for i in igs) or 'NENHUM ⚠️ (Business Suite → Contas do Instagram → Ativos conectados → adicionar a conta de anúncios)'}")
    camps = m.get(m.act + "/campaigns", fields="name,status,effective_status,objective,special_ad_categories,daily_budget,lifetime_budget,created_time", limit=50).get("data", [])
    print(f"\ncampanhas: {len(camps)}")
    for c in camps:
        adsets = m.get(c["id"] + "/adsets", fields="name,status,effective_status,daily_budget,targeting{geo_locations}").get("data", [])
        print(f"  [{c['id']}] {c['name']} · {c['effective_status']} · {c['objective']} · cat {c.get('special_ad_categories')}")
        for s in adsets:
            geo = s.get("targeting", {}).get("geo_locations", {})
            where = ",".join(geo.get("countries", []) + [r.get("name", r.get("key", "")) for r in geo.get("regions", [])] + [c2.get("name", c2.get("key", "")) for c2 in geo.get("cities", [])])
            ads = m.get(s["id"] + "/ads", fields="name,effective_status").get("data", [])
            print(f"    └ conjunto [{s['id']}] {s['name']} · {s['effective_status']} · {money(s.get('daily_budget', 0))}/dia · {where} · {len(ads)} anúncios")
            for ad in ads:
                print(f"        · [{ad['id']}] {ad['name']} · {ad['effective_status']}")


def _act(actions, *types):
    for x in actions or []:
        if x.get("action_type") in types:
            return float(x.get("value", 0))
    return 0.0


LEAD_TYPES = ("lead", "onsite_conversion.lead_grouped", "onsite_conversion.messaging_conversation_started_7d")


def cmd_numbers(m: Meta, a):
    since = (datetime.now() - timedelta(days=a.days)).strftime("%Y-%m-%d")
    until = datetime.now().strftime("%Y-%m-%d")
    fields = ("campaign_name,adset_name,ad_name,spend,impressions,reach,frequency,ctr,cpc,cpm,actions,"
              "cost_per_action_type,video_play_actions,video_thruplay_watched_actions")
    bd = {"country": "country", "region": "region", "platform": "publisher_platform", "placement": "publisher_platform,platform_position"}
    extra = {"breakdowns": bd[a.by]} if a.by else {}
    rows = m.get(m.act + "/insights", level=a.level, fields=fields,
                 time_range=json.dumps({"since": since, "until": until}), limit=500, **extra).get("data", [])
    if not rows:
        print(f"sem dados {since} → {until}")
        return
    print(f"{since} → {until} · nível {a.level} · leads = formulário + conversas iniciadas")
    hdr = f"{'nome':40} {'gasto':>10} {'impr':>7} {'freq':>5} {'CTR%':>5} {'CPM':>7} {'hook%':>6} {'leads':>5} {'CPL':>9}"
    print(hdr); print("-" * len(hdr))
    if a.by: rows.sort(key=lambda r: (r.get("ad_name") or r.get("adset_name") or "", -float(r.get("spend", 0))))
    for r in rows:
        name = r.get("ad_name") or r.get("adset_name") or r.get("campaign_name")
        if a.by: name = f"{name[:22]} · {r.get('country') or r.get('region') or ''}{r.get('publisher_platform', '')}{' ' + r.get('platform_position', '') if r.get('platform_position') else ''}"
        impr = float(r.get("impressions", 0))
        plays = _act(r.get("video_play_actions"), "video_view")
        hook = f"{plays / impr * 100:.0f}" if impr and plays else "-"
        leads = _act(r.get("actions"), *LEAD_TYPES)
        spend = float(r.get("spend", 0))
        cpl = spend / leads if leads else 0.0
        print(f"{name[:40]:40} {SYM + ' ' + format(spend, '.2f'):>10} {impr:>7.0f} {float(r.get('frequency', 0)):>5.2f} "
              f"{float(r.get('ctr', 0)):>5.2f} {float(r.get('cpm', 0)):>7.2f} {hook:>6} {leads:>5.0f} {SYM + ' ' + format(cpl, '.2f'):>9}")
    print("\nregras: freq>2,5 = criativo queimado · CTR baixo = gancho/promessa · hook<15% após gasto mínimo = desligar · CPL>1,5× alvo 3 dias = desligar · <1.000 impr = não julgar")


def cmd_leads(m: Meta, a):
    since = int((datetime.now() - timedelta(days=a.days)).timestamp())
    forms = [{"id": a.form}] if a.form else m.get(m.page + "/leadgen_forms", fields="id,name,status", token=m.page_token()).get("data", [])
    out = []
    for f in forms:
        leads = m.get(f["id"] + "/leads", fields="id,created_time,ad_name,adset_name,campaign_name,field_data,platform",
                      filtering=json.dumps([{"field": "time_created", "operator": "GREATER_THAN", "value": since}]),
                      limit=100, token=m.page_token()).get("data", [])
        for l in leads:
            fd = {x["name"]: ", ".join(x.get("values", [])) for x in l.get("field_data", [])}
            out.append({"id": l["id"], "created": l["created_time"], "form": f.get("name", f["id"]), "ad": l.get("ad_name", ""),
                        "platform": l.get("platform", ""), "fields": fd})
    if a.json:
        print(json.dumps(out, ensure_ascii=False)); return
    if not out:
        print(f"nenhum lead nos últimos {a.days} dias"); return
    for l in out:
        print(f"· {l['created'][:16]} · {l['ad']} · " + " | ".join(f"{k}={v}" for k, v in l["fields"].items()))


def cmd_preview(m: Meta, a):
    for fmt in ("INSTAGRAM_STANDARD", "INSTAGRAM_REELS", "MOBILE_FEED_STANDARD"):
        r = m.get(a.creative_id + "/previews", ad_format=fmt).get("data", [{}])[0].get("body", "")
        src = r.split('src="')[1].split('"')[0].replace("&amp;", "&") if 'src="' in r else "(nenhuma)"
        print(f"{fmt}: {src}")


# ---------- leads: um CSV por cliente ----------
CSV_COLS = ["id", "recebido", "anuncio", "plataforma", "nome", "email", "telefone", "interesse", "orcamento", "prazo",
            "contato_preferido", "contatado_em", "contatado_por", "canal", "notas", "desfecho", "desfecho_em"]


def _csv_path(m): return m.dir / "leads.csv"


def _csv_read(m):
    import csv
    p = _csv_path(m)
    if not p.exists(): return []
    with p.open(newline="", encoding="utf-8") as fh: return list(csv.DictReader(fh))


def _csv_write(m, rows):
    import csv
    with _csv_path(m).open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=CSV_COLS); w.writeheader()
        for r in rows: w.writerow({k: r.get(k, "") for k in CSV_COLS})


def _field(fd, *keys):
    for k in keys:
        for kk, v in fd.items():
            if kk.lower() == k: return v
    return ""


def cmd_sync_leads(m: Meta, a):
    """Lê leads novos da Meta, acrescenta no leads.csv, mostra SÓ os novos (JSON com --json)."""
    a.form = None; a.json = True
    import io, contextlib
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf): cmd_leads(m, a)
    fresh = json.loads(buf.getvalue() or "[]")
    rows = _csv_read(m); known = {r["id"] for r in rows}
    new = []
    for l in fresh:
        if l["id"] in known: continue
        fd = l["fields"]
        row = {"id": l["id"], "recebido": l["created"][:16].replace("T", " "), "anuncio": l["ad"], "plataforma": l["platform"],
               "nome": _field(fd, "full_name", "nome_completo", "nome completo", "nome", "name"),
               "email": _field(fd, "email", "e-mail"),
               "telefone": _field(fd, "phone_number", "telefone", "whatsapp", "celular"),
               "interesse": _field(fd, "interesse", "property", "servico", "serviço", "produto"),
               "orcamento": _field(fd, "orcamento", "orçamento", "budget"),
               "prazo": _field(fd, "prazo", "quando", "timing"),
               "contato_preferido": _field(fd, "contato", "contact", "contato_preferido")}
        rows.append(row); new.append(row)
    if new: _csv_write(m, rows); m.log(f"sync-leads: {len(new)} leads novos no leads.csv")
    print(json.dumps(new, ensure_ascii=False) if a.out_json else (f"{len(new)} leads novos" + "".join(f"\n· {r['recebido']} {r['nome']} <{r['email']}> {r['interesse']} / {r['prazo']}" for r in new)))


def cmd_open_leads(m: Meta, a):
    rows = [r for r in _csv_read(m) if not r.get("contatado_em")]
    if a.out_json: print(json.dumps(rows, ensure_ascii=False)); return
    if not rows: print("nenhum lead esperando resposta ✓"); return
    print(f"{len(rows)} leads SEM resposta:")
    for r in rows:
        hours = (datetime.now() - datetime.strptime(r["recebido"], "%Y-%m-%d %H:%M")).total_seconds() / 3600
        print(f"  · {r['nome']} <{r['email']}> · {r['contato_preferido']} · esperando há {hours:.0f} h")


def cmd_mark_lead(m: Meta, a):
    rows = _csv_read(m); q = a.who.lower()
    hit = [r for r in rows if q in (r["email"] + " " + r["nome"] + " " + r["id"] + " " + r["telefone"]).lower()]
    if len(hit) != 1: sys.exit(f"{len(hit)} leads batem com '{a.who}': seja mais específico (e-mail)")
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    if a.outcome:
        hit[0].update({"desfecho": a.outcome, "desfecho_em": now})
    if not hit[0].get("contatado_em") or not a.outcome:
        hit[0].update({"contatado_em": hit[0].get("contatado_em") or now, "contatado_por": a.by, "canal": a.channel})
    if a.note: hit[0]["notas"] = (hit[0].get("notas", "") + " · " if hit[0].get("notas") else "") + a.note
    _csv_write(m, rows); m.log(f"mark-lead: {hit[0]['id']} contatado por {a.by} via {a.channel}")
    print(f"✓ {hit[0]['nome']} · contatado {hit[0]['contatado_em']} · desfecho: {hit[0].get('desfecho') or '—'}")


# ---------- lançamento ----------
def validate(spec: dict, m: Meta) -> list[str]:
    e = []
    c = spec.get("campaign", {})
    if "special_category" not in c:
        e.append("campaign.special_category faltando: escreva explicitamente, mesmo [] (imóvel = [\"HOUSING\"])")
    if c.get("objective") not in ("OUTCOME_LEADS", "OUTCOME_TRAFFIC", "OUTCOME_ENGAGEMENT", "OUTCOME_AWARENESS", "OUTCOME_SALES"):
        e.append("campaign.objective inválido")
    tot = 0
    eu_audience = False
    for s in spec.get("adset", []):
        b = daily_of(s)
        if b < 5: e.append(f"conjunto {s.get('name')}: daily_budget < 5")
        tot += b
        if not (s.get("countries") or s.get("regions") or s.get("cities")):
            e.append(f"conjunto {s.get('name')}: sem localização (countries / regions / cities)")
        if set(s.get("countries", [])) & EU: eu_audience = True
        if s.get("custom_audiences") and s.get("interests"): e.append(f"conjunto {s.get('name')}: ou custom_audiences ou interests, não os dois")
        if "HOUSING" in c.get("special_category", []) and (s.get("age_min") or s.get("age_max") or s.get("gender")):
            e.append(f"conjunto {s.get('name')}: com HOUSING não pode idade/gênero")
    if eu_audience and not c.get("beneficiary"):
        e.append("campaign.beneficiary faltando (DSA: público na UE exige beneficiário; payer opcional)")
    if tot > m.max_daily:
        e.append(f"verba total {SYM} {tot:.0f}/dia > teto do motor {SYM} {m.max_daily:.0f}/dia (ADS_MAX_DAILY): precisa de \"sim\" escrito e teto maior")
    form = spec.get("form")
    if c.get("objective") == "OUTCOME_LEADS" and not form and not spec.get("form_id"):
        e.append("OUTCOME_LEADS sem [form] nem form_id")
    if form and not str(form.get("privacy_url", "")).startswith("http"):
        e.append("form.privacy_url é obrigatória e precisa ser URL real (LGPD)")
    for ad in spec.get("ad", []):
        f = ad.get("file")
        if not f: e.append(f"anúncio {ad.get('name')}: file faltando"); continue
        for p in ([f] if isinstance(f, str) else f):
            if not (m.dir / p).exists() and not Path(p).exists():
                e.append(f"anúncio {ad.get('name')}: arquivo não encontrado {p}")
        if not ad.get("text"): e.append(f"anúncio {ad.get('name')}: text faltando")
        if ad.get("type") not in ("video", "image", "carousel"):
            e.append(f"anúncio {ad.get('name')}: type precisa ser video|image|carousel")
    return e


def upload(m: Meta, p: str, kind: str):
    path = Path(p) if Path(p).exists() else m.dir / p
    if kind == "video":
        r = m._call("POST", m.act + "/advideos", files={"source": path})
        m.log(f"upload vídeo {path.name} → {r}")
        return r["id"]
    r = m._call("POST", m.act + "/adimages", files={"filename": path})
    h = list(r["images"].values())[0]["hash"]
    m.log(f"upload imagem {path.name} → {h}")
    return h


def create_form(m: Meta, f: dict) -> str:
    questions = [{"type": "FULL_NAME"}, {"type": "EMAIL"}, {"type": "PHONE"}]
    for q in f.get("questions", []):
        questions.append({"type": "CUSTOM", "key": q["key"], "label": q["text"], "options": [{"key": o, "value": o} for o in q["options"]]}
                         if q.get("options") else {"type": "CUSTOM", "key": q["key"], "label": q["text"]})
    r = m._call("POST", m.page + "/leadgen_forms", data={
        "name": f["name"], "locale": f.get("locale", "pt_BR"),
        "questions": json.dumps(questions),
        "privacy_policy": json.dumps({"url": f["privacy_url"], "link_text": "Política de privacidade"}),
        "question_page_custom_headline": f.get("title", ""),
        "context_card": json.dumps({"title": f.get("title", ""), "content": [f.get("intro", "")], "style": "PARAGRAPH_STYLE"}) if f.get("intro") else None,
        "thank_you_page": json.dumps({"title": f.get("thanks_title", "Obrigado!"), "body": f.get("thanks_text", "Vamos falar com você em breve."),
                                      "button_type": "VIEW_WEBSITE", "button_text": f.get("thanks_button", "Ver mais"), "website_url": f.get("thanks_url", f["privacy_url"])}),
        "is_optimized_for_quality": "true" if f.get("higher_intent", True) else "false",
    }, token=m.page_token())
    m.log(f"formulário '{f['name']}' → {r['id']}")
    return r["id"]


def cmd_launch(m: Meta, a):
    spec = tomllib.loads(Path(a.file).read_text(encoding="utf-8"))
    errs = validate(spec, m)
    if errs:
        print("LANÇAMENTO BLOQUEADO:"); [print("  ✗", x) for x in errs]; sys.exit(2)
    c, adsets, ads = spec["campaign"], spec["adset"], spec["ad"]
    tot = sum(daily_of(s) for s in adsets)
    print(f"✓ spec válida · {c['name']} · {len(adsets)} conjunto(s) · {len(ads)} anúncios · {SYM} {tot:.0f}/dia · cat {c['special_category']}")
    if a.dry_run:
        print("dry-run: nada foi criado"); return
    prev = Path(a.file).with_suffix(".ids.json")
    ids = json.loads(prev.read_text()) if prev.exists() else {}
    ids["updated"] = datetime.now().isoformat(timespec="minutes")
    form_id = spec.get("form_id")
    if not form_id and spec.get("form"):
        existing = m.get(m.page + "/leadgen_forms", fields="id,name", token=m.page_token()).get("data", [])
        form_id = next((f["id"] for f in existing if f["name"] == spec["form"]["name"]), None) or create_form(m, spec["form"])
    ids["form"] = form_id
    exist = m.get(m.act + "/campaigns", fields="id,name,effective_status", limit=100).get("data", [])
    camp = next(({"id": x["id"]} for x in exist if x["name"] == c["name"] and x["effective_status"] != "DELETED"), None)
    if camp:
        print(f"  ↺ campanha já existe {camp['id']}, reaproveitando")
        if c.get("special_category_countries"):
            m.post(camp["id"], special_ad_categories=c["special_category"], special_ad_category_country=c["special_category_countries"])
    else:
        camp = m.post(m.act + "/campaigns", name=c["name"], objective=c["objective"], status="PAUSED", buying_type="AUCTION",
                      is_adset_budget_sharing_enabled="false",
                      special_ad_categories=c["special_category"],
                      **({"special_ad_category_country": c["special_category_countries"]} if c.get("special_category_countries") else {}))
    ids["campaign"] = camp["id"]
    ids.setdefault("adset", {}); ids.setdefault("ad", {})
    for s in adsets:
        geo = {}
        if s.get("countries"): geo["countries"] = s["countries"]
        if s.get("regions"): geo["regions"] = [{"key": k} for k in s["regions"]]
        if s.get("cities"): geo["cities"] = [{"key": k, "radius": s.get("radius_km", 15), "distance_unit": "kilometer"} for k in s["cities"]]
        targeting = {"geo_locations": geo,
                     "targeting_automation": {"advantage_audience": 1 if s.get("advantage_audience", not s.get("interests")) else 0}}
        if s.get("interests"):
            found = []
            for name in s["interests"]:
                hit = m.get("search", type="adinterest", q=name, limit=5, locale="pt_BR").get("data", [])
                hit = next((h for h in hit if h["name"].lower() == name.lower()), hit[0] if hit else None)
                if not hit: sys.exit(f"interesse não encontrado: {name}")
                found.append({"id": hit["id"], "name": hit["name"]})
            targeting["flexible_spec"] = [{"interests": found}]
        if s.get("age_min"): targeting["age_min"] = s["age_min"]
        if s.get("age_max"): targeting["age_max"] = s["age_max"]
        if s.get("custom_audiences"):
            targeting["custom_audiences"] = [{"id": i} for i in s["custom_audiences"]]
        opt = "LEAD_GENERATION" if c["objective"] == "OUTCOME_LEADS" else s.get("optimization", "POST_ENGAGEMENT" if c["objective"] == "OUTCOME_ENGAGEMENT" else "LINK_CLICKS")
        already = m.get(camp["id"] + "/adsets", fields="id,name,effective_status").get("data", [])
        r = next(({"id": x["id"]} for x in already if x["name"] == s["name"] and x["effective_status"] != "DELETED"), None)
        if r:
            print(f"  ↺ conjunto já existe {r['id']}, reaproveitando e atualizando o público")
            m.post(r["id"], targeting=targeting)  # promoted_object é imutável: não é atualizado
        else:
            dsa = {"dsa_beneficiary": c["beneficiary"], "dsa_payor": c.get("payer", c["beneficiary"])} if c.get("beneficiary") else {}
            r = m.post(m.act + "/adsets", name=s["name"], campaign_id=camp["id"], status="PAUSED",
                       daily_budget=int(daily_of(s) * 100), billing_event="IMPRESSIONS", optimization_goal=opt,
                       bid_strategy="LOWEST_COST_WITHOUT_CAP", targeting=targeting, **dsa,
                       **({"destination_type": "ON_AD", "promoted_object": {"page_id": m.page}} if opt == "LEAD_GENERATION"
                          else {"destination_type": "ON_POST", "promoted_object": {"page_id": m.page}} if opt == "POST_ENGAGEMENT"
                          else {"promoted_object": {"page_id": m.page}} if opt in ("PAGE_LIKES", "THRUPLAY") else {}))
        ids["adset"][s["name"]] = r["id"]
        ads_already = {x["name"] for x in m.get(r["id"] + "/ads", fields="name,effective_status").get("data", []) if x["effective_status"] != "DELETED"}
        for ad in ads:
            if ad["name"] in ads_already:
                print(f"  ↺ anúncio já existe: {ad['name']}"); continue
            if ad.get("adset", adsets[0]["name"]) != s["name"]:
                continue
            cta = {"type": ad.get("cta", "LEARN_MORE")}
            if form_id: cta["value"] = {"lead_gen_form_id": form_id}
            elif ad.get("link"): cta["value"] = {"link": ad["link"]}
            story = {"page_id": m.page}
            if m.ig: story["instagram_user_id"] = m.ig
            link = ad.get("link", spec.get("link") or f"https://facebook.com/{m.page}")
            if ad["type"] == "video":
                vid = upload(m, ad["file"], "video")
                thumb = upload(m, ad["thumbnail"], "image") if ad.get("thumbnail") else None
                story["video_data"] = {"video_id": vid, "message": ad["text"], "title": ad.get("title", ""), "call_to_action": cta,
                                       **({"image_hash": thumb} if thumb else {})}
            elif ad["type"] == "image":
                story["link_data"] = {"image_hash": upload(m, ad["file"], "image"), "message": ad["text"], "name": ad.get("title", ""),
                                      "link": link, "call_to_action": cta}
            else:
                kids = [{"image_hash": upload(m, p, "image"), "name": t, "link": link, "call_to_action": cta}
                        for p, t in zip(ad["file"], ad.get("titles", [""] * len(ad["file"])))]
                story["link_data"] = {"message": ad["text"], "link": link, "child_attachments": kids, "call_to_action": cta}
            cr = m.post(m.act + "/adcreatives", name=ad["name"], object_story_spec=story)
            r2 = m.post(m.act + "/ads", name=ad["name"], adset_id=r["id"], creative={"creative_id": cr["id"]}, status="PAUSED")
            ids["ad"][ad["name"]] = {"ad": r2["id"], "creative": cr["id"]}
            print(f"  ✓ anúncio {ad['name']} → {r2['id']} (criativo {cr['id']})")
    out = Path(a.file).with_suffix(".ids.json")
    out.write_text(json.dumps(ids, indent=2, ensure_ascii=False))
    print(f"\nTUDO CRIADO PAUSADO · campanha {camp['id']} · ids em {out.name}")
    print("prévias: ads.py preview <creative_id> · para ligar (com \"sim\"): ads.py go <toml> --week 1")


# ---------- ações pontuais ----------
def cmd_set_status(m: Meta, a, status):
    r = m.post(a.id, status=status)
    print(f"{a.id} → {status} · {r}")


def cmd_budget(m: Meta, a):
    cur = int(m.get(a.adset_id, fields="daily_budget,name")["daily_budget"])
    new = int(a.value * 100)
    if new > cur * 1.2 + 1:
        sys.exit(f"RECUSADO: {money(cur)} → {money(new)} é mais que +20%. Máximo hoje: {money(int(cur * 1.2))}")
    siblings = m.get(m.act + "/adsets", fields="daily_budget,effective_status", limit=100).get("data", [])
    tot = sum(int(s.get("daily_budget", 0)) for s in siblings if s["effective_status"] == "ACTIVE" and s["id"] != a.adset_id) + new
    if tot / 100 > m.max_daily:
        sys.exit(f"RECUSADO: total ativo ficaria {money(tot)}/dia > teto {SYM} {m.max_daily:.0f}/dia")
    r = m.post(a.adset_id, daily_budget=new)
    print(f"verba {money(cur)} → {money(new)} · {r}")


def cmd_create_audience(m: Meta, a):
    """Cria os públicos de engajamento (página FB + perfil IG, 180 dias). Se a API recusar, criar no Gerenciador."""
    out = {}
    for name, src_id, src_type, event in (("Engajou · Página FB 180d", m.page, "page", "page_engaged"),
                                          ("Engajou · Instagram 180d", m.ig, "ig_business", "ig_business_profile_all")):
        if not src_id: continue
        rule = {"inclusions": {"operator": "or", "rules": [{"event_sources": [{"id": src_id, "type": src_type}], "retention_seconds": 180 * 86400,
                "filter": {"operator": "and", "filters": [{"field": "event", "operator": "eq", "value": event}]}}]}}
        r = m.post(m.act + "/customaudiences", name=name, subtype="ENGAGEMENT", rule=rule, prefill="1")
        out[name] = r["id"]; print(f"  ✓ {name} → {r['id']}")
    print("\ncoloque estes ids no launch.toml → conjunto de remarketing → custom_audiences =", json.dumps(list(out.values())))


def cmd_delete(m: Meta, a):
    r = m._call("DELETE", a.id); m.log(f"DELETE {a.id} → {r}"); print(f"{a.id} apagado · {r}")


def cmd_go(m: Meta, a):
    """Liga campanha + conjunto + anúncios de uma semana (do .ids.json do lançamento). Os outros ficam pausados."""
    spec = tomllib.loads(Path(a.file).read_text(encoding="utf-8")); ids = json.loads(Path(a.file).with_suffix(".ids.json").read_text())
    week_ads = [ad for ad in spec["ad"] if int(ad.get("week", 1)) == a.week]
    adsets = {ad.get("adset", spec["adset"][0]["name"]) for ad in week_ads}
    print(f"ligando: campanha {ids['campaign']} · conjunto {sorted(adsets)} · {len(week_ads)} anúncios da semana {a.week}")
    m.post(ids["campaign"], status="ACTIVE")
    for name in adsets: m.post(ids["adset"][name], status="ACTIVE")
    for ad in week_ads:
        if ad["name"] in ids["ad"]: m.post(ids["ad"][ad["name"]]["ad"], status="ACTIVE"); print(f"  ▶ {ad['name']}")
    m.log(f"GO semana {a.week} · com \"sim\" do Ricardo")
    print("ATIVO. A Meta revisa os anúncios (normalmente < 24h).")


def cmd_ad_status(m: Meta, a):
    """Status de revisão/entrega de cada anúncio."""
    out = []
    for ad in m.get(m.act + "/ads", fields="name,effective_status,configured_status,issues_info", limit=100).get("data", []):
        if ad.get("configured_status") != "ACTIVE" and ad["effective_status"] not in ("DISAPPROVED", "WITH_ISSUES"): continue
        reason = "; ".join(i.get("error_summary") or i.get("error_message", "") for i in ad.get("issues_info", []) or [])
        out.append({"id": ad["id"], "name": ad["name"], "status": ad["effective_status"], "reason": reason})
    print(json.dumps(out, ensure_ascii=False) if a.out_json else "\n".join(f"{x['status']:16} {x['name']} {x['reason']}" for x in out) or "nenhum anúncio ativo")


# ---------- main ----------
def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--client", default=os.environ.get("ADS_DIR"), help="pasta 06-ads do cliente (ou env ADS_DIR)")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("status")
    n = sub.add_parser("numbers"); n.add_argument("--days", type=int, default=7); n.add_argument("--level", default="ad", choices=["campaign", "adset", "ad"]); n.add_argument("--by", choices=["country", "region", "platform", "placement"], help="quebra")
    l = sub.add_parser("leads"); l.add_argument("--form"); l.add_argument("--days", type=int, default=7); l.add_argument("--json", action="store_true")
    sub.add_parser("preview").add_argument("creative_id")
    ls = sub.add_parser("sync-leads", help="leads novos da Meta → leads.csv"); ls.add_argument("--days", type=int, default=3); ls.add_argument("--json", dest="out_json", action="store_true")
    lo = sub.add_parser("open-leads", help="leads sem resposta"); lo.add_argument("--json", dest="out_json", action="store_true")
    lg = sub.add_parser("mark-lead", help="marca lead como contatado"); lg.add_argument("who", help="e-mail, nome ou telefone"); lg.add_argument("--by", required=True); lg.add_argument("--channel", default="whatsapp"); lg.add_argument("--note"); lg.add_argument("--outcome", choices=OUTCOMES)
    la = sub.add_parser("launch"); la.add_argument("file"); la.add_argument("--dry-run", action="store_true")
    sub.add_parser("activate").add_argument("id")
    sub.add_parser("pause").add_argument("id")
    b = sub.add_parser("budget"); b.add_argument("adset_id"); b.add_argument("value", type=float, help="R$/dia")
    sub.add_parser("create-audience", help="cria públicos de engajamento (página + IG)")
    sa = sub.add_parser("ad-status", help="status de revisão/entrega dos anúncios ativos"); sa.add_argument("--json", dest="out_json", action="store_true")
    sub.add_parser("delete").add_argument("id")
    v = sub.add_parser("go", help="liga campanha+conjunto+anúncios de uma semana"); v.add_argument("file"); v.add_argument("--week", type=int, default=1)
    a = p.parse_args()
    if not a.client:
        sys.exit("precisa de --client <pasta 06-ads> ou ADS_DIR")
    d = Path(a.client).expanduser().resolve()
    m = Meta(load_env(d), d)
    {"status": cmd_status, "numbers": cmd_numbers, "leads": cmd_leads, "sync-leads": cmd_sync_leads, "open-leads": cmd_open_leads, "mark-lead": cmd_mark_lead, "preview": cmd_preview, "launch": cmd_launch,
     "activate": lambda m, a: cmd_set_status(m, a, "ACTIVE"), "pause": lambda m, a: cmd_set_status(m, a, "PAUSED"), "budget": cmd_budget,
     "create-audience": cmd_create_audience, "delete": cmd_delete, "go": cmd_go, "ad-status": cmd_ad_status}[a.cmd](m, a)


if __name__ == "__main__":
    main()
