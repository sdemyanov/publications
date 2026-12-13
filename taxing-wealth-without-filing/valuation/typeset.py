from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.lib.colors import HexColor as color
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
import re,html
for face in ['Serif','Sans']:
    for style in ['Regular','Bold','Italic','BoldItalic']:
        name='Liberation'+face+'-'+style
        fm.registerFont(TTFont(name,'/usr/share/fonts/truetype/liberation/'+name+'.ttf'))
    fm.registerFontFamily(face,normal='Liberation'+face+'-Regular',bold='Liberation'+face+'-Bold',italic='Liberation'+face+'-Italic',boldItalic='Liberation'+face+'-BoldItalic')
    fm.registerFontFamily('Liberation'+face+'-Regular',normal='Liberation'+face+'-Regular',bold='Liberation'+face+'-Bold',italic='Liberation'+face+'-Italic',boldItalic='Liberation'+face+'-BoldItalic')
paper=Path('Assessment.md').read_text().split('---',2)[2].strip()
pages=paper.split(r'\newpage')
out=Canvas('Assessment.pdf',pagesize=(612,792)); out.setTitle('Taxing Wealth Without Filing | Assessment under uncertainty');out.setAuthor('Supplementary Appendix • Draft')
ink='#173C59'; blue='#215E71';text='#172533'; muted='#3D6078'
body='LiberationSerif-Regular'; sans='LiberationSans-Regular'; bold='LiberationSans-Bold'
W=504; X=54
def draw(x,y,st,font,sz,fill,align='left'):
    out.setFont(font,sz);out.setFillColor(color(fill))
    {'left':out.drawString,'right':out.drawRightString,'center':out.drawCentredString}[align](x,y,st)
def inline(s):
    s=s.replace(r'\$','💵');s=html.escape(s,quote=False)
    for a,b in [(r'\leq',' ≤ '),(r'\sim',' ~ '),(r'\log','log '),(r'\Phi','Φ'),(r'\sigma','σ'),(r'\mid',' | '),(r'\tau','τ'),(r'\max','max'),(r'\%','%'),('{,}',','),('^{-1}','<super>−1</super>'),('^2','²'),('^*','*'),('_+','<sub>+</sub>')]:
        s=s.replace(a,b)
    s=re.sub(r'\$([^$]+)\$',lambda m:'<i>'+re.sub(r'_([a-zA-Z0-9])',r'<sub>\1</sub>',m[1])+'</i>',s)
    s=s.replace('💵','$')
    s=re.sub(r'\[([^\]]+)\]\((https[^)]+)\)',r'<a color="#176080" href="\2"><u>\1</u></a>',s)
    return s.replace('*Private Company Valuations by Mutual Funds.*','<i>Private Company Valuations by Mutual Funds.</i>').replace('*Review of Finance*','<i>Review of Finance</i>')
def formula(s):
    if r'\pi(b)=E' in s:return 'π(b) = E[min{a(X − b), h(b − r)}] − K/V.'
    if 'b^*=' in s:return 'b* = (1 − p)x<sub>p</sub> + pr, &nbsp;&nbsp;&nbsp;&nbsp; π(b*) = ap(E[X | X ≤ x<sub>p</sub>] − r) − K/V.'
    if 'g^*=' in s:return 'g* = 1 − E[X | X ≤ x<sub>p</sub>] + (K/V)(1/a + 1/h).'
    if 'E[R' in s:return 'E[R<sub>1</sub>]/V = r + [1 − p(1 − a)](b* − r)'
    if r'\Delta' in s:return 'ΔG(q) = P<sub>0</sub> y [τq − t<sub>0</sub>]<sub>+</sub> / (y + max{t<sub>0</sub>, τq}).'
    raise ValueError(s)
def page(n,p,fs,drawing=False):
    y=724
    for b in re.split(r'\n\s*\n',p.strip()):
        b=b.strip()
        if b.startswith('|'):
            rows=[[inline(c.strip().replace('**','')).replace('<i>','').replace('</i>','') for c in row.strip('|').split('|')] for j,row in enumerate(b.splitlines()) if j!=1]
            ts=fs*.85; rh=fs*1.49
            widths=[max(fm.stringWidth(c,bold,ts) for c in col)+13 for col in zip(*rows)]
            assert sum(widths)<W,(widths,b)
            extra=(W-sum(widths))/len(widths)
            for j,row in enumerate(rows):
                strong=j==0 or row[0] in ['Total','All firms']
                if drawing:
                    out.setFillColor(color('#E3EFF2' if strong else '#F2F6F8' if j%2==0 else '#FFFFFF'))
                    out.rect(X,y-rh,W,rh,stroke=0,fill=1)
                    x=X
                    for k,c in enumerate(row):
                        w=widths[k]+extra
                        draw(x+6 if k==0 else x+w-6,y-rh*.695,c,bold if strong else sans,ts,ink if strong else text,'left' if k==0 else 'right')
                        x+=w
                y-=rh
            if drawing:
                out.setStrokeColor(color('#96AEB8'));out.line(X,y,X+W,y)
            y-=8;continue
        if b.startswith('![]'):
            h=fs*15.45
            if drawing:out.drawImage('entry.png',(612-h*7.05/2.69)/2,y-h,h*7.05/2.69,h)
            y-=h+4;continue
        font=body;size=fs;leading=1.28*fs;shade=text;sp=fs*.66;align=0
        if b.startswith('#'):
            lev=b.count('#');st=inline(b.strip('# '));font=bold;shade=ink if lev<3 else blue
            size=[0,19.2,fs*1.18,fs*.93][lev];leading=size*1.2
            y-=[0,0,4,3][lev];sp=[0,12,5,5][lev]
        elif b.startswith('$$'):
            st=formula(b);size=fs*1.16;leading=size*1.45;align=1;shade=ink;sp=fs*.85
        else:
            st=inline(b)
            if n==7 and b.startswith('['):size=fs*.92;leading=1.24*size
        para=Paragraph(st,ParagraphStyle('main',fontName=font,fontSize=size,leading=leading,textColor=color(shade),alignment=align))
        h=para.wrap(W,790)[1];y-=h
        if drawing:para.drawOn(out,X,y)
        y-=sp
    return y
for i,p in enumerate(pages,1):
    draw(X,752,'TAXING WEALTH WITHOUT FILING',bold,9,ink)
    draw(X+W,752,'SUPPLEMENTARY APPENDIX     /     DRAFT',sans,8.6,blue,'right')
    out.setStrokeColor(color('#99B3BC'));out.line(X,743,X+W,743);out.line(X,53,X+W,53)
    draw(X,35,'Assessment under uncertainty    /    December 2026',sans,9,muted)
    draw(X+W,35,f'{i}   /   {len(pages)}',bold,9,ink,'right')
    fs=12
    while page(i,p,fs)<60:fs-=.05
    print(i,round(fs,2),page(i,p,fs,True));out.showPage()
out.save()
