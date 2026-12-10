import sys,re,html
src=open(sys.argv[1]).read().split('\n')
def inline(t):
    t=html.escape(t,quote=False)
    t=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',t)
    t=re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?!\w)',r'<em>\1</em>',t)
    return t
out=[];i=0;inlist=False
while i<len(src):
    l=src[i]
    if l.startswith('|'):
        rows=[]
        while i<len(src) and src[i].startswith('|'):
            rows.append([c.strip() for c in src[i].strip().strip('|').split('|')]); i+=1
        h=rows[0]; body=[r for r in rows[2:]]
        out.append(('<table class="two">' if len(h)==2 else '<table>')+'<thead><tr>'+''.join(f'<th>{inline(c)}</th>' for c in h)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{inline(c)}</td>' for c in r)+'</tr>' for r in body)+'</tbody></table>')
        continue
    if inlist and not l.startswith('- '): out.append('</ul>'); inlist=False
    if l.startswith('### '): out.append(f'<h3>{inline(l[4:])}</h3>')
    elif l.startswith('## '): out.append(f'<h2>{inline(l[3:])}</h2>')
    elif l.startswith('# '): out.append(f'<h1>{inline(l[2:])}</h1>')
    elif l.strip()=='---': out.append('<hr>')
    elif l.startswith('- '):
        if not inlist: out.append('<ul>'); inlist=True
        out.append(f'<li>{inline(l[2:])}</li>')
    elif re.match(r'^\d+\. ',l): out.append(f'<p class="num">{inline(l)}</p>')
    elif l.strip(): out.append(f'<p>{inline(l)}</p>')
    i+=1
if inlist: out.append('</ul>')
css='''@page{size:A4;margin:16mm 15mm}body{font-family:"Helvetica Neue",Arial,sans-serif;color:#2a1f33;font-size:11pt;line-height:1.45;background:#fff}
h1{color:#6700bf;font-size:20pt;margin:0 0 4pt}h2{color:#6700bf;font-size:14pt;margin:14pt 0 6pt;break-after:avoid}h3{color:#9227ee;font-size:12pt;margin:10pt 0 3pt;break-after:avoid}
strong{color:#6700bf}hr{border:0;border-top:2px solid #e3036f;margin:12pt 0}h2{break-before:page}hr:first-of-type+h2{break-before:auto}
table{border-collapse:collapse;width:100%;margin:6pt 0;break-inside:avoid}th{background:#f4ecfb;color:#6700bf;text-align:left;font-size:10pt}table.two th:first-child{width:38%}th,td{border:1px solid #cdb8e6;padding:6pt 7pt;vertical-align:top;height:22pt}
ul{margin:4pt 0 4pt 16pt;padding:0}p.num{margin:3pt 0 3pt 0}p{margin:4pt 0}'''
print(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{sys.argv[2]}</title><style>{css}</style></head><body>'+'\n'.join(out)+'</body></html>')
