"""Build the public archive from snapshots of sdemyanov/publications with Python 3 + pandoc."""
import os, re, json, subprocess, shutil
from html import escape as esc, unescape
from pathlib import Path
from urllib.parse import urljoin
pandoc=['pandoc']
if os.environ.get('PANDOC_DATA_DIR'):
    pandoc.append('--data-dir='+os.environ['PANDOC_DATA_DIR'])
base='https://demyanov.net'
assert re.fullmatch(r'https://[a-z0-9.-]+',base)
out=Path('dist')
out.mkdir(exist_ok=True)
git='https://github.com/sdemyanov/publications'
raw=base+'/files/'
ssrn='https://ssrn.com/abstract='
src=["taxing-wealth-without-filing/paper.md","taxing-wealth-without-filing/supplementary-appendix.md","taxing-wealth-without-filing/valuation/Assessment.md","could-a-wealth-tax-replace-the-income-tax/article.md","my-daughter-will-help-pay-for-your-retirement/article.md"]
# Only this allowlist is copied, never a Git checkout or a symlink.
def asset(path):
    f=Path('content')/path
    assert f.is_file() and not f.is_symlink() and f.resolve().is_relative_to(Path('content').resolve())
    return f
extra=[p[:-2]+'pdf' for p in src[:3]]+['taxing-wealth-without-filing/'+n for n in ('figure1.png','figure2.png','figure3.png','valuation/entry.png')]
for path in extra:
    target=out/'files'/path
    target.parent.mkdir(exist_ok=True,parents=True)
    shutil.copyfile(asset(path),target)
T='/research/taxing-wealth-without-filing/'
paths=[T,T+'appendix/',T+'valuation/','/articles/wealth-tax/','/articles/family-incentives/']
titles=['Taxing Wealth Without Filing','Supplementary Appendix','How much understatement attracts a bid?','Could a Wealth Tax Replace the Income Tax?', 'My Daughter Will Help Pay for Your Retirement']
desc=[
'Can a government collect a wealth tax without asking people to list their assets? This paper studies what happens when the tax follows the ownership records.',
'Definitions, proofs and numerical estimates for Taxing Wealth Without Filing, including the treatment of private businesses.',
'How much must a tax assessment fall short before someone risks making a binding offer? Calculations for private firms and homes.',
'What a missing rent check tells us about taxing wealth, and how far a 2.5% tax on registered assets could go toward replacing income taxes.',
'Why we keep putting off kids, and three rules I’d change.']
essays='Essays'
research='Research Papers'
linkedin='https://www.linkedin.com/in/sergey-demyanov/'
navitems=[('/','All'),('/articles/',essays),('/research/',research)]
slugs=['assessment-without-appraisal','valuation-by-open-refusal','money-velocity','capital-mobility','equity-risk-sharing','equity-backed-dollar','decision-free-taxation','central-bank-instruments']
for slug in slugs:
    src.append('papers/'+slug+'.md')
    paths.append('/research/'+slug+'/')
    titles.append(asset(src[-1]).read_text().splitlines()[0].removeprefix('# '))
desc.extend([
    'How a registry can use binding offers to assess private shares, property and estates.',
    'What can a rejected bid tell us about the value of an asset that rarely trades?',
    'Could a central bank change the cost of holding money independently of the cost of borrowing it?',
    'How a daily charge on foreign claims and a one-time exit charge could affect capital flows.',
    'What if earning a paycheck gave you a stake in the stock market?',
    'A proposal to define the dollar as a share of a basket of 500 listed U.S. companies.',
    'Can banks and registries collect taxes without asking taxpayers to calculate what they owe?',
    'Two policy instruments for changing how fast money circulates and where capital flows.'])
full=[0,5,6,10,11,12]
forthcoming=[7,8,9]
ids={0:'6457078',5:'7685803',6:'7685778',10:'6201500',11:'6287978',12:'6297759'}
sections=[essays if i in (3,4) else research for i in range(len(paths))]
abstracts={}
for i in full+forthcoming:
    a=asset(src[i]).read_text().split('## Abstract\n',1)[1].split('\n**JEL',1)[0].strip()
    abstracts[i]=a.replace(r'\$', '$')
    assert 100 < len(a.split()) < 400 and '#' not in a
pdfs={i:'/files/'+src[i][:-2]+'pdf' for i in range(3)}
for i in [3,4,5,6,10,11,12]:
    pdfname=paths[i].split('/')[-2]+'.pdf'
    pdfs[i]=paths[i]+pdfname
    dst=out/pdfs[i].lstrip('/')
    dst.parent.mkdir(exist_ok=True,parents=True)
    shutil.copyfile(asset('papers/'+pdfname),dst)
def download(i):
    return (pdfs[i],'Download PDF',' download class="pdf"')
author='Sergey Demyanov'
x_profile='https://x.com/sdemyanov'
bio='I write about how better incentives can help us build a fairer society and a more sustainable economy.'
urls=[]
def link(path,label,attr=''):
    return f'<a href="{esc(path,quote=True)}"{attr}>{esc(label)}</a>'
def md(i): return paths[i]+'text.md'
def write(path,data):
    dst=out/path.lstrip('/')
    dst.parent.mkdir(exist_ok=True,parents=True)
    dst.write_text(data,encoding='utf-8')
def page(path,title,summary,body,active='',i=None):
    urls.append(path)
    canonical=base+path
    meta=''
    schema={'@context':'https://schema.org','@type':'CollectionPage','name':title,'description':summary,'url':canonical,'inLanguage':'en','author':{'@type':'Person','name':author,'url':base+'/','sameAs':[linkedin,x_profile],'honorificSuffix':'PhD','jobTitle':'Incentive engineer','description':bio,'image':base+'/sergey-demyanov.jpg'}}
    if i is not None:
        schema.update({'@type':'Article' if sections[i]==essays else ('CreativeWork' if i in forthcoming else 'ScholarlyArticle'),'headline':name(i),'isAccessibleForFree':True,'encoding':{'@type':'MediaObject','encodingFormat':'text/markdown','contentUrl':base+md(i)}})
        meta=f'<link rel="alternate" type="text/markdown" href="{base+md(i)}"><meta name="citation_author" content="Demyanov, Sergey"><meta name="citation_title" content="{esc(name(i))}">'
        if i in abstracts:
            schema['abstract']=abstracts[i]
            if i in full:
                meta+=f'<meta name="citation_abstract" content="{esc(abstracts[i])}">'
                schema['sameAs']=ssrn+ids[i]
            else:
                schema['creativeWorkStatus']='Abstract only'
                meta=f'<link rel="alternate" type="text/markdown" href="{base+md(i)}">'
        meta+=f'<link rel="alternate" type="text/plain" href="{base+path}text.txt">'
        if i in pdfs:
            meta+=f'<meta name="citation_pdf_url" content="{base+pdfs[i]}">'
            schema['encoding']=[schema['encoding'],{'@type':'MediaObject','encodingFormat':'application/pdf','contentUrl':base+pdfs[i]}]
        if i in [1,2]: schema['isPartOf']={'@type':'ScholarlyArticle','name':titles[0],'url':base+T}
    nav=''.join(link(p,n,' aria-current="page"' if p==path else (' class="on"' if n==active else '')) for p,n in navitems)
    navigation=f'<nav aria-label="Publications">{nav}</nav>'
    if path=='/':
        body=f'<div class="catalog"><h1>Publications</h1>{navigation}</div>'+body
        navigation=''
    longtitle=esc(title+' | '+author)
    write(path+'index.html',f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{longtitle}</title><meta name="author" content="{author}"><meta name="description" content="{esc(summary)}"><meta name="robots" content="index,follow,max-snippet:-1">
<link rel="canonical" href="{canonical}"><meta property="og:url" content="{canonical}"><meta property="og:title" content="{longtitle}"><meta property="og:description" content="{esc(summary)}"><meta property="og:type" content="{'article' if i is not None else 'website'}">
{meta}<link rel="icon" href="/favicon.ico?v=sd1" sizes="16x16 32x32 48x48">
<link rel="icon" type="image/png" sizes="96x96" href="/sd-96.png">
<link rel="icon" type="image/svg+xml" sizes="any" href="/sd.svg">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png?v=sd1">
<link rel="stylesheet" href="/style.css?v=portrait4">
<script type="application/ld+json">{json.dumps(schema,ensure_ascii=False).replace('<',chr(92)+'u003c')}</script></head>
<body><a class="skip" href="#main">Skip to content</a>
<header class="{'home' if path=='/' else 'compact'}"><div class="identity">
<a class="name" href="{linkedin}" title="LinkedIn"><img class="portrait" alt="" width="800" height="800" src="/sergey-demyanov.jpg?v=800"><span>{author}<small>, PhD</small></span></a>
<div class="profile">Incentive engineer <span aria-hidden="true">·</span> <a href="{x_profile}">@sdemyanov on X <span aria-hidden="true">↗</span></a></div>
</div>{f'<p class="bio">{esc(bio)}</p>' if path=='/' else ''}{navigation}</header>
<main id="main">{body}</main>
<footer>{link(linkedin,author)}<div>{link(git,'GitHub')}{link('https://sdemyanov.substack.com/','Substack')}{link('/llms.txt','Text index')}</div></footer></body></html>
''')
def links(*items): return '<div class="links">'+''.join(link(*v) for v in items)+'</div>'
def docs(i):
    d=[(paths[i]+'text.txt','Plain text'),(md(i),'Markdown')]
    if i in pdfs:d.insert(0,download(i))
    if i in forthcoming:
        counterpart=10 if i==9 else 12
        d.append((paths[counterpart],'Related full paper'))
    if i in ids: d+=[(ssrn+ids[i],'SSRN')]
    if i==0:d+=[(paths[1],'Appendix'),(paths[2],'Valuation estimates')]
    return d
def name(i):
    return titles[i]+(': From Self-Reporting to Participation' if i==0 else '')
def anchor(i):
    return paths[i].strip('/').split('/')[-1]
def listing(i,expanded=False):
    heading=f'<h3>{link(paths[i],name(i))}</h3>'
    if expanded:
        label='Full text' if i in full else 'Abstract page'
        actions=links((paths[i],label),*docs(i))
        body='<div class="abstract">'+''.join('<p>'+esc(p)+'</p>' for p in abstracts[i].split('\n\n'))+'</div>'
        return f'<div class="item" id="{anchor(i)}">{heading}{actions}{body}</div>'
    if i in (3,4):
        actions=links((paths[i],'Read essay'),*docs(i))
    else:
        entries=[('/research/#'+anchor(i),'Abstract')]
        if i in full: entries.extend([(paths[i],'Full text'),download(i),(paths[i]+'text.txt','Plain text')])
        actions=links(*entries)
    return f'<div class="item">{heading}<p>{esc(desc[i])}</p>{actions}</div>'
def group(title,items,expanded=False):
    return '<section class="group"><h2>'+title+'</h2><div>'+''.join(listing(i,expanded) for i in items)+'</div></section>'
for path,section in navitems:
    title='Publications' if path=='/' else section
    blurb={'All':bio,research:'Working papers and abstracts on taxation, asset valuation and monetary policy.',essays:'Essays on economics and family policy, originally published on Substack.'}[section]
    body='' if section=='All' else f'<div class="intro"><h1>{title}</h1>'
    if section==research:
        body+='<div class="jump">'+''.join('<div><b>'+label+'</b>'+''.join(link('#'+anchor(i),short) for i,short in zip(items,labels))+'</div>' for label,items,labels in [
            ('Working papers',full,['Taxing Wealth Without Filing','Assessment Without Appraisal','Valuation by Open Refusal','The Equity-Backed Dollar','Decision-Free Taxation','Two Central Bank Instruments']),
            ('Abstracts only',forthcoming,['Heat Is All You Need?','Monetary Gravity and Escape Velocity','The Equity-Backed Dollar · Risk and Reward Sharing'])])+'</div>'
        body+=links(('/research/full-text.txt','All research in one text file'))
    elif section==essays:
        body+='<p>'+blurb+'</p>'
    if section!='All':body+='</div>'
    if section!=research: body+=group('Essays' if section=='All' else 'Published essays',[3,4])
    if section!=essays:
        body+=group('Working papers' if section==research else 'Research papers',full,section==research)
        body+=group('Abstracts only',forthcoming,section==research)
    if section=='All':body+=links(('/llms-full.txt','All publications in one text file'))
    page(path,title,blurb,body,section)
for i,path in enumerate(paths):
    s=asset(src[i]).read_text()
    s=re.sub(r'^---\n.*?\n---\n\n','',s,flags=re.S)
    s=s.split('\n---\n\n**For AI agents**')[0].rstrip()+'\n'
    s=re.sub(r'!\[(.*?)\]\(([^)]+\.png)\)',lambda m:'!['+(m[1] or 'Bid entry threshold by asset value')+']('+urljoin(raw+src[i],m[2])+')',s)
    s=s.replace(git+'/blob/main/'+src[4],base+paths[4])
    assert s.startswith('# '+titles[i]+'\n')
    for extra_path in extra: s=s.replace(git+'/blob/main/'+extra_path,raw+extra_path)
    write(md(i),s)
    s=s.split('\n',1)[1].lstrip()
    if i in forthcoming: s=s.removeprefix(author+'\n\n')
    if i<3:
        s=re.sub(r'^(#+) ',r'#\1 ',s,flags=re.M).replace('### Abstract\n','## Abstract\n')
    elif i==4:
        f,b=s.split('## Appendix:',1)
        s=f.replace('### ','## ')+'## Appendix:'+b
    fmt='markdown-raw_html-raw_attribute+autolink_bare_uris+gfm_auto_identifiers-smart' + ('-tex_math_dollars' if i>=3 else '')
    if i in (10,11,12): fmt+='-fancy_lists'
    h=subprocess.run([*pandoc,'--from',fmt,'--to','html5','--mathml','--wrap=none'],input=s,text=True,capture_output=True,check=True)
    if h.stderr:print(h.stderr[:500])
    plain=subprocess.run([*pandoc,'--from',fmt,'--to','plain','--wrap=none'],input=('# '+titles[i]+'\n\n'+('' if i in full else author+'\n\n')+s),text=True,capture_output=True,check=True)
    txt=plain.stdout
    if i<3:
        txt=titles[i]+'\n\n'+('Sergey Demyanov\n\n' if i==2 else '')+s
    elif i in (3,4):
        refs=dict.fromkeys(re.findall(r'\[([^\]\n]+)\]\((https?://[^)]+)\)',s))
        txt+='\nLinks\n\n'+''.join(label+' — '+href+'\n' for label,href in refs)
    if i in (10,11,12):
        # Keep fixed-width tables and the original monetary diagram aligned.
        txt=re.sub(r'^(?:#{1,4} |~~~$)','',asset(src[i]).read_text(),flags=re.M)
        txt=txt.replace('**','').replace(r'\*','*').replace(r'\.','.')
    write(path+'text.txt','\ufeff'+txt)
    html=re.sub(r'(<table\b.*?</table>)',r'<div class="table" tabindex="0" role="region" aria-label="Scrollable table">\1</div>',h.stdout,flags=re.S)
    heads=[('#'+anchor,unescape(re.sub(r'<[^>]+>','',label))) for anchor,label in re.findall(r'<h2 id="([^"]+)">(.*?)</h2>',html)]
    toc='<details><summary>Contents</summary><ol>'+''.join('<li>'+link(*x)+'</li>' for x in heads)+'</ol></details>'
    collection=sections[i]
    top=link('/articles/' if collection==essays else '/research/',collection)
    if i in (1,2):top+=' / '+link(T,titles[0])
    title=name(i) if i!=1 else 'Supplementary Appendix · '+titles[0]
    if i in forthcoming:
        html=html.replace('<h2 id="abstract">Abstract</h2>','',1)
        toc=''
        top+=' / Abstract only'
        title+=' (abstract)'
    related={0:[1,2,5,6,3],1:[0,2],2:[0,1,5,6],3:[0,4],4:[3],5:[6,0],6:[5,0],7:[12,8],8:[12,7],9:[10,7],10:[9,12,0],11:[0,12],12:[7,8,11]}[i]
    end='<aside><h2>Related reading</h2>'+''.join(link(paths[j],titles[j]) for j in related)+'</aside>'
    by='' if i in full else '<div class="by">'+link(linkedin,author)+'</div>'
    if i in (10,11,12):
        html=html.replace('\ufe0e','').replace('Sergey Demyanov, PhD',link(linkedin,author)+', PhD',1)
    if i in full:
        html=html.replace('Sergey Demyanov ·',link(linkedin,author)+' ·',1).replace('Sergey Demyanov (Independent',link(linkedin,author)+' (Independent',1)
    page(path,title,desc[i],f'<article><div class="crumb">{top}</div><h1>{esc(titles[i])}</h1>{by}{links(*docs(i))}{toc}<div class="text">{html}</div>{end}</article>',collection,i)
shutil.copy('style.css',out/'style.css')
for icon in ['mark.svg','sd-96.png','apple-touch-icon.png','favicon.ico']:
    shutil.copy(icon,out/icon)
shutil.copy('mark.svg',out/'sd.svg')
shutil.copy('sergey-demyanov.jpg',out/'sergey-demyanov.jpg')
write('/robots.txt',f'User-agent: *\nAllow: /\n\nSitemap: {base}/sitemap.xml\n')
write('/sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{base+x}</loc></url>\n' for x in urls)+'</urlset>\n')
index=f'# Sergey Demyanov, PhD\n\nIncentive engineer · [@sdemyanov on X]({x_profile})\n\n{bio}\n\n> Essays and economics research. Use plain text or Markdown for the complete document, including equations and references where present. The final section contains abstracts only.\n'
for label,items in [(essays,[3,4]),(research,full),('Supplementary material for Taxing Wealth Without Filing',[1,2]),('Abstracts only',forthcoming)]:
    index+='\n## '+label+'\n\n'
    for i in items:
        index+=f'- [{name(i)}]({base+paths[i]}text.txt) — {desc[i]} [HTML]({base+paths[i]}) [Markdown]({base+md(i)})\n'
def corpus(items):
    parts=[]
    for i in items:
        kind='Abstract only' if i in forthcoming else ('Essay' if i in (3,4) else ('Supplement' if i in (1,2) else 'Working paper'))
        source=base+paths[i]
        body=(out/paths[i].strip('/')/'text.txt').read_text(encoding='utf-8-sig')
        parts.append(f'## {kind} | {name(i)}\nSource: {source}\n'+('PDF: '+base+pdfs[i]+'\n' if i in pdfs else '')+'\n'+body)
    return '# Sergey Demyanov\n\n'+'\n\n---------\n\n'.join(parts)
ordered=full+[1,2]+forthcoming
write('/research/full-text.txt',corpus(ordered))
write('/llms-full.txt',corpus([3,4]+ordered))
index=index.replace('## Essays','[All publications in full]('+base+'/llms-full.txt) · [All research in full]('+base+'/research/full-text.txt)\n\n## Essays')
write('/llms.txt',index.replace('’',chr(39)))
write('/404.html','<!doctype html><html lang="en"><title>Page not found</title><h1>Page not found</h1><a href="/">All publications</a></html>')
