"""Demonstrativo de aulas da Sarto (sem valores). Uso: python3 -I demonstrativo_pdf.py dados.json capa.png saida.pdf"""
import json, sys
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
                                Image, KeepTogether, PageBreak)

AZUL = colors.HexColor("#0b1f3a"); VERDE = colors.HexColor("#1e8a4c"); ROXO = colors.HexColor("#3a5bd9")
CINZA = colors.HexColor("#6b7280"); LINHA = colors.HexColor("#d9dde3"); FUNDO = colors.HexColor("#f3f5f8")

def st(name, **kw):
    base = dict(fontName="Helvetica", fontSize=8.5, leading=11, textColor=colors.HexColor("#111827"))
    base.update(kw); return ParagraphStyle(name, **base)

H1 = st("h1", fontName="Helvetica-Bold", fontSize=19, leading=23, textColor=AZUL)
SUB = st("sub", fontSize=8.5, textColor=CINZA)
H2 = st("h2", fontName="Helvetica-Bold", fontSize=12, leading=15, textColor=AZUL, spaceBefore=8)
CAP = st("cap", fontName="Helvetica-Bold", fontSize=7, textColor=CINZA)
H3 = st("h3", fontName="Helvetica-Bold", fontSize=9.5, leading=12, spaceBefore=6, spaceAfter=3)
TXT = st("txt"); B = st("b", fontName="Helvetica-Bold"); PEQ = st("peq", fontSize=7, leading=9, textColor=CINZA)
KN = st("kn", fontName="Helvetica-Bold", fontSize=18, leading=21, textColor=AZUL); KL = st("kl", fontSize=6.5, textColor=CINZA)
TH = st("th", fontSize=6.5, textColor=CINZA)

def kpis(items, W):
    cells = [[Paragraph(str(n), KN) for n, _ in items], [Paragraph(l.upper(), KL) for _, l in items]]
    t = Table(cells, colWidths=[W / len(items)] * len(items))
    t.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), 0.6, LINHA), ("BACKGROUND", (0, 0), (-1, -1), FUNDO),
                           ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]))
    return t

def tabela(rows, header, widths, extra=None):
    data = [[Paragraph(h, TH) for h in header]] + rows
    t = Table(data, colWidths=widths, repeatRows=1)
    s = [("LINEBELOW", (0, 0), (-1, -1), 0.4, LINHA), ("VALIGN", (0, 0), (-1, -1), "TOP"),
         ("BACKGROUND", (0, 0), (-1, 0), FUNDO), ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]
    t.setStyle(TableStyle(s + (extra or []))); return t

def main(dados, capa, saida):
    d = json.load(open(dados))
    doc = SimpleDocTemplate(saida, pagesize=A4, leftMargin=16 * mm, rightMargin=16 * mm, topMargin=14 * mm, bottomMargin=16 * mm)
    W = doc.width
    def rodape(c, _d):
        c.saveState(); c.setFont("Helvetica", 6.5); c.setFillColor(CINZA)
        c.drawString(16 * mm, 9 * mm, "Demonstrativo de aulas · Ricardo Alexandre · Estrategista Digital")
        c.drawRightString(A4[0] - 16 * mm, 9 * mm, str(c.getPageNumber())); c.restoreState()
    s = [Image(capa, width=W, height=W * 9 / 16), Spacer(1, 6), Paragraph("DEMONSTRATIVO DE AULAS", H1), Paragraph(d["subtitulo"], SUB)]
    for lote in d["lotes"]:
        bloco = [Paragraph(lote["titulo"], H2), Paragraph(lote["faixa"].upper(), CAP), Spacer(1, 4), kpis(lote["kpis"], W), Spacer(1, 4)]
        s.append(KeepTogether(bloco))
        for turma in lote["turmas"]:
            rows = []
            for a in turma["aulas"]:
                ent = f'<font color="#1e8a4c"><b>{a["formato"]}</b></font>'
                if a.get("perguntas"): ent += '  <font color="#3a5bd9"><b>Perguntas dos alunos</b></font>'
                rows.append([Paragraph(f'<b>{a["aula"]}</b>', TXT), Paragraph(a["tema"], TXT),
                             Paragraph(ent + f'<br/><font size="6.5" color="#6b7280">{a["det"]}</font>', TXT)])
            s.append(KeepTogether([Paragraph(turma["nome"], H3), tabela(rows, ["AULA", "TEMA", "SITUAÇÃO"], [W * .15, W * .47, W * .38])]))
        for n in lote.get("notas", []): s += [Spacer(1, 3), Paragraph(n, PEQ)]
    s.append(PageBreak())
    r = d["resumo"]
    rows = [[Paragraph(f"<b>{c}</b>" if i == 0 else c, TXT) for i, c in enumerate(l)] for l in r["linhas"]]
    s += [Paragraph("Resumo · Quantidade de aulas", H2), Spacer(1, 4),
          tabela(rows, r["cab"], [W * .28] + [W * .72 / (len(r["cab"]) - 1)] * (len(r["cab"]) - 1))]
    for n in r.get("notas", []): s += [Spacer(1, 3), Paragraph(n, PEQ)]
    c = d["conferencia"]
    rows = [[Paragraph(x, TXT) for x in l] for l in c["linhas"]]
    s += [Spacer(1, 10), Paragraph(c.get("titulo", "Conferência com os e-mails da Sarto"), H2), Paragraph(c["faixa"].upper(), CAP), Spacer(1, 4),
          tabela(rows, ["LOTE", "#", "E-MAIL", "TURMA", "AULA", "GRAVAÇÕES"], [W * .08, W * .06, W * .14, W * .17, W * .43, W * .12],
                 [("FONTNAME", (0, -1), (-1, -1), "Helvetica-Bold")])]
    for n in c.get("notas", []): s += [Spacer(1, 3), Paragraph(n, PEQ)]
    doc.build(s, onFirstPage=rodape, onLaterPages=rodape)

if __name__ == "__main__":
    main(*sys.argv[1:4])
