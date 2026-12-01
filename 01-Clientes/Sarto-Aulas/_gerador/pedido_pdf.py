"""Gera o PDF de pedido de edição das aulas da Sarto a partir de um JSON.

Uso: python3 -I pedido_pdf.py pedido.json saida.pdf

Formato do JSON:
{
  "data": "01/12/2026",
  "subtitulo": "2 e-mails da Sarto - 2 aulas",
  "tabela": [["1", "Turma Básica - Lesson 13", "AULA BASE", "30/11 08:29", "35 min"]],
  "tabela_ultima_coluna": "Final aprox.",
  "aulas": [{"titulo": "...", "formato": "base|perguntas", "fid": "id do Drive ou null",
             "meta": "...", "pedido": "...", "conteudo": "...",
             "itens": [["cortar|limpar|manter|texto|livre", "texto"]], "nota": "..."}],
  "avisos": ["..."],
  "controle": "texto do quadro final"
}
"""
import json
import sys

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import KeepTogether, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

spec = json.load(open(sys.argv[1], encoding='utf-8'))
out = sys.argv[2]

H = ParagraphStyle('h', fontName='Helvetica-Bold', fontSize=17, leading=21, spaceAfter=2)
SUB = ParagraphStyle('s', fontName='Helvetica', fontSize=9, textColor=colors.HexColor('#5b6470'), leading=12, spaceAfter=8)
H2 = ParagraphStyle('h2', fontName='Helvetica-Bold', fontSize=12, leading=15, spaceBefore=10, spaceAfter=3)
P = ParagraphStyle('p', fontName='Helvetica', fontSize=9.5, leading=13)
META = ParagraphStyle('m', parent=P, fontSize=8.5, textColor=colors.HexColor('#5b6470'))
PED = ParagraphStyle('ped', parent=P, fontName='Helvetica-Oblique', backColor=colors.HexColor('#fff8e1'),
                     borderPadding=4, spaceBefore=4, spaceAfter=6)
LI = ParagraphStyle('li', parent=P, leftIndent=10, bulletIndent=0, spaceAfter=1.5)
NOTE = ParagraphStyle('n', parent=P, fontSize=8.5, textColor=colors.HexColor('#5b6470'), spaceBefore=4)
TOT = ParagraphStyle('tot', parent=P, borderColor=colors.black, borderWidth=1, borderPadding=6, spaceBefore=4)

TAGS = {
    'cortar': '<font color="#b42318"><b>CORTAR</b></font> ',
    'limpar': '<font color="#b42318"><b>LIMPAR</b></font> ',
    'manter': '<font color="#17652e"><b>MANTER</b></font> ',
    'texto': '<font color="#1d4ed8"><b>TEXTO NA TELA</b></font> ',
    'livre': '',
}
FORMATO = {
    'base': '<font color="#17652e"><b>[AULA BASE]</b></font>',
    'perguntas': '<font color="#1d4ed8"><b>[MELHORES PERGUNTAS]</b></font>',
}


def link(fid):
    if not fid:
        return 'sem gravação no e-mail'
    u = f'https://drive.google.com/file/d/{fid}/view'
    return f'<a href="{u}" color="#1d4ed8">{u}</a>'


story = [Paragraph('Sarto - Pedido de edição de aulas', H),
         Paragraph(f"Solicitação de {spec['data']} - {spec['subtitulo']} - tempos tirados da transcrição do Meet "
                   "(podem variar uns 30 s)", SUB)]

rows = [['#', 'Aula', 'Formato', 'Gravação', spec.get('tabela_ultima_coluna', 'Final aprox.')]] + spec['tabela']
t = Table(rows, colWidths=[8 * mm, 58 * mm, 42 * mm, 38 * mm, 26 * mm])
t.setStyle(TableStyle([('FONT', (0, 0), (-1, -1), 'Helvetica', 8.5), ('FONT', (0, 0), (-1, 0), 'Helvetica-Bold', 8.5),
                       ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#f1f4f7')),
                       ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#d6dbe1')), ('VALIGN', (0, 0), (-1, -1), 'TOP')]))
story += [t, Spacer(1, 4)]

for i, a in enumerate(spec['aulas'], 1):
    blk = [Paragraph(f"{i}. {a['titulo']} {FORMATO[a['formato']]}", H2),
           Paragraph(a['meta'] + '<br/>Link: ' + link(a.get('fid')), META),
           Paragraph('Pedido da Sarto: "' + a['pedido'] + '"', PED),
           Paragraph(a['conteudo'], P), Spacer(1, 2)]
    blk += [Paragraph(TAGS[k] + txt, LI, bulletText='-') for k, txt in a['itens']]
    if a.get('nota'):
        blk.append(Paragraph(a['nota'], NOTE))
    story.append(KeepTogether(blk))

story.append(Spacer(1, 6))
story += [Paragraph(x, NOTE) for x in spec.get('avisos', [])]
story += [Spacer(1, 8), Paragraph(spec['controle'], TOT)]

SimpleDocTemplate(out, pagesize=A4, leftMargin=14 * mm, rightMargin=14 * mm, topMargin=14 * mm, bottomMargin=14 * mm,
                  title=f"Sarto - Pedido de edição {spec['data']}").build(story)
