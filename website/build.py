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
sections=['Research']*3+['Articles']*2
papers=[('Assessment Without Appraisal','Implementing Valuation by Open Refusal','7685803'),('Valuation by Open Refusal','A model of how rejected bids reveal information about value.','7685778')]
author='Sergey Demyanov'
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
    schema={'@context':'https://schema.org','@type':'CollectionPage','name':title,'description':summary,'url':canonical,'inLanguage':'en','author':{'@type':'Person','name':author,'url':base+'/','image':base+'/sergey-demyanov.jpg'}}
    if i is not None:
        schema.update({'@type':'ScholarlyArticle' if i<3 else 'Article','headline':titles[i],'isAccessibleForFree':True,'encoding':{'@type':'MediaObject','encodingFormat':'text/markdown','contentUrl':base+md(i)}})
        meta=f'<link rel="alternate" type="text/markdown" href="{base+md(i)}"><meta name="citation_author" content="Demyanov, Sergey"><meta name="citation_title" content="{esc(titles[i])}">'
        if i<3: meta+=f'<meta name="citation_pdf_url" content="{raw+src[i][:-2]}pdf">'
        if i in [1,2]: schema['isPartOf']={'@type':'ScholarlyArticle','name':titles[0],'url':base+T}
    nav=''.join(link(p,n,' aria-current="page"' if p==path else (' class="on"' if n==active else '')) for p,n in [('/','All'),('/research/','Research'),('/articles/','Articles')])
    longtitle=esc(title+' | '+author)
    write(path+'index.html',f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{longtitle}</title><meta name="author" content="{author}"><meta name="description" content="{esc(summary)}"><meta name="robots" content="index,follow,max-snippet:-1">
<link rel="canonical" href="{canonical}"><meta property="og:url" content="{canonical}"><meta property="og:title" content="{longtitle}"><meta property="og:description" content="{esc(summary)}"><meta property="og:type" content="{'article' if i is not None else 'website'}">
{meta}<link rel="icon" href="/mark.svg" type="image/svg+xml"><link rel="stylesheet" href="/style.css">
<script type="application/ld+json">{json.dumps(schema,ensure_ascii=False)}</script></head>
<body><a class="skip" href="#main">Skip to content</a>
<header><a class="name" href="/"><img class="portrait" alt="" width="56" height="56" src="/sergey-demyanov.jpg">{author}</a><nav aria-label="Publications">{nav}</nav></header>
<main id="main">{body}</main>
<footer>{link('/',author)}<div>{link(git,'GitHub')}{link('https://sdemyanov.substack.com/','Substack')}{link('/llms.txt','Text index')}</div></footer></body></html>
''')
def links(*items): return '<div class="links">'+''.join(link(*v) for v in items)+'</div>'
def docs(i):
    d=[(paths[i]+'text.txt','Plain text'),(md(i),'Markdown')]
    if i<3:d+=[(raw+src[i][:-2]+'pdf','PDF')]
    if i==0:d+=[(ssrn+'6457078','SSRN'),(paths[1],'Appendix'),(paths[2],'Valuation estimates')]
    return d
def listing(i):
    return f'<div class="item"><h3>{link(paths[i],titles[i])}</h3><p>{desc[i]}</p>{links(*docs(i))}</div>'
research=listing(0)+''.join(f'<div class="minor"><h3>{link(ssrn+s,t)}</h3>{link(ssrn+s,"SSRN")}</div>' for t,d,s in papers)
articles=listing(3)+listing(4)
for section in ['','Research','Articles']:
    path='/'+section.lower()+'/' if section else '/'
    title=section or 'Publications'
    blurb={'':'Research papers and essays on taxation, property rights and family policy.','Research':'Working papers, supplementary material and calculations.','Articles':'Essays on economics and family policy, originally published on Substack.'}[section]
    body=f'<div class="intro"><h1>{title}</h1><p>{blurb}</p></div>'
    for n,stuff in [('Research',research),('Articles',articles)]:
        if section and section!=n: continue
        heading=n if not section else ('Working papers' if n=='Research' else 'Essays')
        body+=f'<section class="group"><h2>{heading}</h2><div>{stuff}</div></section>'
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
    if i<3:
        s=re.sub(r'^(#+) ',r'#\1 ',s,flags=re.M).replace('### Abstract\n','## Abstract\n')
    elif i==4:
        f,b=s.split('## Appendix:',1)
        s=f.replace('### ','## ')+'## Appendix:'+b
    fmt='markdown-raw_html-raw_attribute+autolink_bare_uris+gfm_auto_identifiers-smart' + ('-tex_math_dollars' if i>=3 else '')
    h=subprocess.run([*pandoc,'--from',fmt,'--to','html5','--mathml','--wrap=none'],input=s,text=True,capture_output=True,check=True)
    if h.stderr:print(h.stderr[:500])
    plain=subprocess.run([*pandoc,'--from',fmt,'--to','plain','--wrap=none'],input='# '+titles[i]+'\n\nSergey Demyanov\n\n'+s,text=True,capture_output=True,check=True)
    txt=plain.stdout
    if i<3:
        txt=titles[i]+'\n\n'+('Sergey Demyanov\n\n' if i==2 else '')+s
    else:
        refs=dict.fromkeys(re.findall(r'\[([^\]\n]+)\]\((https?://[^)]+)\)',s))
        txt+='\nLinks\n\n'+''.join(label+' — '+href+'\n' for label,href in refs)
    write(path+'text.txt','\ufeff'+txt)
    html=re.sub(r'(<table\b.*?</table>)',r'<div class="table" tabindex="0" role="region" aria-label="Scrollable table">\1</div>',h.stdout,flags=re.S)
    heads=[('#'+anchor,unescape(re.sub(r'<[^>]+>','',label))) for anchor,label in re.findall(r'<h2 id="([^"]+)">(.*?)</h2>',html)]
    toc='<details><summary>Contents</summary><ol>'+''.join('<li>'+link(*x)+'</li>' for x in heads)+'</ol></details>'
    collection=sections[i]
    top=link('/'+collection.lower()+'/',collection)
    if i in (1,2):top+=' / '+link(T,titles[0])
    title=titles[i] if i!=1 else 'Supplementary Appendix · '+titles[0]
    related={0:[1,2,3],1:[0,2],2:[0,1],3:[0,4],4:[3]}[i]
    end='<aside><h2>Related reading</h2>'+''.join(link(paths[j],titles[j]) for j in related)+'</aside>'
    page(path,title,desc[i],f'<article><div class="crumb">{top}</div><h1>{titles[i]}</h1><div class="by">{author}</div>{links(*docs(i))}{toc}<div class="text">{html}</div>{end}</article>',collection,i)
shutil.copy('style.css',out/'style.css')
shutil.copy('mark.svg',out/'mark.svg')
shutil.copy('sergey-demyanov.jpg',out/'sergey-demyanov.jpg')
write('/robots.txt',f'User-agent: *\nAllow: /\n\nSitemap: {base}/sitemap.xml\n')
write('/sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{base+x}</loc></url>\n' for x in urls)+'</urlset>\n')
index='# Sergey Demyanov\n\n> Economics papers and essays. Each text link opens the full document. Research texts retain the original LaTeX notation.\n'
for section in ['Research','Articles']:
    index+='\n## '+section+'\n\n'
    for i,p in enumerate(paths):
        if sections[i]==section:index+=f'- [{titles[i]}]({base+p}text.txt) - {desc[i]} [HTML]({base+p}) [Markdown]({base+md(i)})\n'
index+='\n## Related working papers on SSRN\n\n'+''.join(f'- [{t}]({ssrn+s})\n' for t,d,s in papers)
write('/llms.txt',index.replace('’',chr(39)))
write('/404.html','<!doctype html><html lang="en"><title>Page not found</title><h1>Page not found</h1><a href="/">All publications</a></html>')

