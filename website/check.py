from lxml import html,etree
from pathlib import Path
from urllib.parse import urlparse,unquote
import json, re
out=Path('dist')
sm=etree.parse(str(out/'sitemap.xml')).xpath('//*[local-name()="loc"]/text()')
assert len(set(sm))==16
for url in sm:
 p=out/urlparse(url).path.lstrip('/')/'index.html'
 h=html.fromstring(p.read_bytes(),parser=html.HTMLParser(encoding='utf-8'))
 assert len(h.xpath('//h1'))==1
 assert {urlparse(x).path for x in h.xpath('//link[@rel="icon"]/@href')}=={'/sd.svg','/sd-96.png','/favicon.ico'}
 assert [urlparse(x).path for x in h.xpath('//link[@rel="apple-touch-icon"]/@href')]==['/apple-touch-icon.png']
 assert h.xpath('//header//a[@class="name"]/@href')==['https://www.linkedin.com/in/sergey-demyanov/']
 assert h.xpath('//header//a[@class="name"]/span')[0].text_content()=='Sergey Demyanov, PhD'
 assert h.xpath('//header//div[@class="profile"]/a/@href')==['https://x.com/sdemyanov']
 assert '@sdemyanov on X' in h.xpath('//header')[0].text_content()
 assert 'Incentive engineer' in h.xpath('//header')[0].text_content()
 assert h.xpath('//nav/a/text()')==['All','Essays','Research Papers']
 if url.endswith('/research/'):
    assert len(h.xpath('//div[@class="abstract"]'))==9
    assert len(h.xpath('//a[text()="Full text"]'))==6
    for block in h.xpath('//div[@class="abstract"]'):
        path=block.getparent().xpath('./h3/a/@href')[0]
        txt=(out/path.strip('/')/'text.md').read_text().split('## Abstract\n')[1].split('\n**JEL')[0].replace(chr(92)+'$', '$')
        assert ' '.join(txt.split())==' '.join(' '.join(block.itertext()).split()),path
 if url=='https://demyanov.net/':
    assert 'I write about how better incentives can help us build a fairer society and a more sustainable economy.' in h.xpath('//header/p[@class="bio"]')[0].text_content()
    assert h.xpath('//header/following-sibling::main//h1/text()')==['Publications']
    assert h.xpath('//section/h2/text()')==['Essays','Research papers','Abstracts only']
 assert h.xpath('//header//img/@src')==['/sergey-demyanov.jpg?v=800']
 assert (out/'sergey-demyanov.jpg').stat().st_size>0
 assert h.xpath('//link[@rel="canonical"]/@href')==[url]
 assert not h.xpath('//script[@src] | //iframe | //script[not(@type="application/ld+json")]')
 json.loads(h.xpath('//script/text()')[0])
 for link in h.xpath('//a/@href'):
    if link.startswith('#'):
        assert unquote(link[1:]) in h.xpath('//@id'), (p,link)
    elif link.startswith('/'):
        f=out/urlparse(link).path.lstrip('/')
        if f.is_dir(): f=f/'index.html'
        assert f.is_file(),f
    else: assert link.startswith(('https://','http://','mailto:')),link
 print(urlparse(url).path, len(h.xpath('//table')),len(h.xpath('//math')),len(h.xpath('//a')))
 if h.xpath('//article'):
    abstract_only='Abstract only' in h.xpath('//div[@class="crumb"]')[0].text_content()
    pdf=h.xpath('//article//a[@download]/@href')
    assert len(pdf)==int(not abstract_only)
    if pdf:
        assert urlparse(url).path in (out/'llms-full.txt').read_text()
        assert h.xpath('//meta[@name="citation_pdf_url"]/@content')==['https://demyanov.net'+pdf[0]]
    assert (p.parent/'text.txt').read_text(encoding='utf-8-sig') in (out/'llms-full.txt').read_text()
    if '/research/' in url: assert (p.parent/'text.txt').read_text(encoding='utf-8-sig') in (out/'research/full-text.txt').read_text()
    min_bytes=1100 if abstract_only else 16000
    assert len(h.xpath('//div[@class="text"]')[0].text_content())>min_bytes*.5
    if (Path('content/papers')/(p.parent.name+'.md')).exists():
        assert (p.parent/'text.md').read_text().strip()==(Path('content/papers')/(p.parent.name+'.md')).read_text().strip()
    assert (p.parent/'text.md').stat().st_size>min_bytes
    assert url+'text.md' in (out/'llms.txt').read_text()
    if 'wealth-tax/' in url:assert len(h.xpath('//table'))==4

    assert (p.parent/'text.txt').stat().st_size>min_bytes
    assert url+'text.txt' in (out/'llms.txt').read_text()
 for href in h.xpath('//@src | //@href | //meta[@name="citation_pdf_url"]/@content'):
    if href.startswith('https://demyanov.net/'):
        assert (out/urlparse(href).path.lstrip('/')).exists(),href
assert len(list(out.rglob('*.pdf')))==10
assert len(set(out.rglob('*.png'))-{out/'apple-touch-icon.png',out/'sd-96.png'})==4
for file,size in [('apple-touch-icon.png',180),('sd-96.png',96)]:
 data=(out/file).read_bytes()
 assert data[:8]==b'\x89PNG\r\n\x1a\n' and data[16:24]==size.to_bytes(4,'big')*2
assert (out/'favicon.ico').read_bytes()[:6]==b'\x00\x00\x01\x00\x03\x00'
assert (out/'sd.svg').read_bytes()==(out/'mark.svg').read_bytes()
assert all(not p.is_symlink() and not p.name.startswith('.') for p in out.rglob('*'))
assert 'Allow: /' in (out/'robots.txt').read_text()

assert len(list(out.rglob('text.md')))==13
for slug in ['equity-backed-dollar','central-bank-instruments','decision-free-taxation']:
    d=out/'research'/slug
    doc=html.fromstring((d/'index.html').read_text())
    body=doc.xpath('//h1')[0].text_content()+doc.xpath('//div[@class="text"]')[0].text_content()
    assert ''.join(body.split())==''.join((d/'text.txt').read_text(encoding='utf-8-sig').split()),slug
