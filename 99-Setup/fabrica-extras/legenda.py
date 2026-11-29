"""Remonta a transcrição do vídeo montado a partir das transcrições das fontes (large-v3).
uso: legenda.py saida.mp4.tempos.json pasta_transcripts saida_transcript.json [ERRADO=CERTO ...]"""
import json, sys
from pathlib import Path

tempos = json.load(open(sys.argv[1])); TX = Path(sys.argv[2]); out = sys.argv[3]
troca = dict(x.split("=", 1) for x in sys.argv[4:])
ws = []
for ini, t in zip(tempos["inicio"], tempos["trechos"]):
    j = TX / (Path(t["src"]).stem + ".json")
    d = json.load(open(j))
    for w in d["words"]:
        if w.get("type", "word") != "word":
            continue
        if w["start"] >= t["a"] - 0.02 and w["end"] <= t["b"] + 0.05:
            x = dict(w)
            x["start"] = round(w["start"] - t["a"] + ini, 3)
            x["end"] = round(min(w["end"], t["b"]) - t["a"] + ini, 3)
            nucleo = x["text"].strip(",.?!")
            if nucleo.lower() in troca:
                x["text"] = x["text"].replace(nucleo, troca[nucleo.lower()])
            ws.append(x)
res = []
for i, w in enumerate(ws):
    res.append(w)
    if i + 1 < len(ws):
        res.append({"text": " ", "start": w["end"], "end": ws[i + 1]["start"], "type": "spacing"})
json.dump({"language_code": "pt", "text": " ".join(w["text"] for w in ws), "words": res}, open(out, "w"), ensure_ascii=False)
print(" ".join(f"{w['text']}@{w['start']:.1f}" for w in ws))
