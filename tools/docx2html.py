import sys, html, docx
from docx.oxml.ns import qn
d = docx.Document(sys.argv[1])
rels = d.part.rels
def runs_html(el):
    out = []
    for ch in el:
        if ch.tag == qn('w:r'):
            t = ''.join((x.text or '') if x.tag == qn('w:t') else ('<br>' if x.tag == qn('w:br') else '') for x in ch)
            t = html.escape(t, quote=False).replace('&lt;br&gt;', '<br>')
            rpr = ch.find(qn('w:rPr'))
            if rpr is not None:
                if rpr.find(qn('w:b')) is not None and rpr.find(qn('w:b')).get(qn('w:val')) not in ('0','false'): t = f'<strong>{t}</strong>'
                if rpr.find(qn('w:i')) is not None and rpr.find(qn('w:i')).get(qn('w:val')) not in ('0','false'): t = f'<em>{t}</em>'
            out.append(t)
        elif ch.tag == qn('w:hyperlink'):
            rid = ch.get(qn('r:id'))
            inner = runs_html(ch)
            url = rels[rid].target_ref if rid in rels else None
            out.append(f'<a href="{html.escape(url)}">{inner}</a>' if url else inner)
    return ''.join(out)
body = d.element.body
out, inlist = [], False
for el in body:
    if el.tag == qn('w:p'):
        st = el.find(qn('w:pPr'))
        sname = ''
        if st is not None and st.find(qn('w:pStyle')) is not None: sname = st.find(qn('w:pStyle')).get(qn('w:val'))
        h = runs_html(el)
        if not h.strip(): continue
        if sname.startswith('ListBullet'):
            if not inlist: out.append('<ul>'); inlist = True
            out.append(f'<li>{h}</li>'); continue
        if inlist: out.append('</ul>'); inlist = False
        tag = {'Title': 'h1', 'Heading1': 'h2', 'Heading2': 'h3'}.get(sname, 'p')
        cls = ' class="eyebrow"' if not out and tag == 'p' else ''
        out.append(f'<{tag}{cls}>{h}</{tag}>')
    elif el.tag == qn('w:tbl'):
        if inlist: out.append('</ul>'); inlist = False
        rows = el.findall(qn('w:tr'))
        t = ['<table>']
        for i, r in enumerate(rows):
            cells = r.findall(qn('w:tc'))
            c = 'th' if i == 0 else 'td'
            t.append('<tr>' + ''.join(f'<{c}>' + '<br>'.join(runs_html(p) for p in tc.findall(qn('w:p')) if runs_html(p).strip()) + f'</{c}>' for tc in cells) + '</tr>')
        t.append('</table>'); out.append(''.join(t))
if inlist: out.append('</ul>')
css = '''@page{size:A4;margin:16mm 15mm}body{font-family:"Helvetica Neue",Arial,sans-serif;color:#2a1f33;font-size:11pt;line-height:1.45;background:#fff}
.eyebrow{color:#e3036f;font-size:8.5pt;font-weight:700;letter-spacing:.08em;margin:0 0 6pt}
h1{color:#6700bf;font-size:22pt;margin:0 0 4pt}h2{color:#6700bf;font-size:14pt;margin:16pt 0 6pt;break-after:avoid}h3{color:#9227ee;font-size:12pt;margin:10pt 0 3pt}
strong{color:#6700bf}a{color:#6700bf}ul{padding-left:18pt;margin:4pt 0}li{margin:0 0 4pt}p{margin:0 0 6pt}
table{border-collapse:collapse;width:100%;margin:6pt 0 10pt;font-size:9.5pt}tr{break-inside:avoid}th{background:#f4ecfb;color:#6700bf;text-align:left}th,td{border:1px solid #cdb8e6;padding:5pt 6pt;vertical-align:top}
td:first-child{font-weight:700;color:#6700bf}'''
print(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{html.escape(sys.argv[2])}</title><style>{css}</style></head><body>' + '\n'.join(out) + '</body></html>')
