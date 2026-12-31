from lxml import html,etree
from pathlib import Path
from urllib.parse import urlparse,unquote
import json, re
out=Path('dist')
sm=etree.parse(str(out/'sitemap.xml')).xpath('//*[local-name()="loc"]/text()')
assert len(set(sm))==13
for url in sm:
 p=out/urlparse(url).path.lstrip('/')/'index.html'
 h=html.fromstring(p.read_bytes(),parser=html.HTMLParser(encoding='utf-8'))
 assert len(h.xpath('//h1'))==1
 assert h.xpath('//header/a[@class="name"]/@href')==['https://www.linkedin.com/in/sergey-demyanov/']
 assert h.xpath('//nav/a/text()')==['All','Essays','Research Papers']
 if url.endswith('/research/'):
    assert len(h.xpath('//div[@class="abstract"]'))==6
    assert len(h.xpath('//a[text()="Full text"]'))==3
    for block in h.xpath('//div[@class="abstract"]'):
        path=block.getparent().xpath('./h3/a/@href')[0]
        txt=(out/path.strip('/')/'text.md').read_text().split('## Abstract\n')[1].split('\n**JEL')[0].replace(chr(92)+'$', '$')
        assert ' '.join(txt.split())==' '.join(' '.join(block.itertext()).split()),path
 if url=='https://demyanov.net/':
    assert h.xpath('//section/h2/text()')==['Essays','Research papers','Abstracts only']
 assert h.xpath('//header//img/@src')==['/sergey-demyanov.jpg']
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
assert len(list(out.rglob('*.pdf')))==3
assert len(list(out.rglob('*.png')))==4
assert all(not p.is_symlink() and not p.name.startswith('.') for p in out.rglob('*'))
assert 'Allow: /' in (out/'robots.txt').read_text()
