import json, re, urllib.request, urllib.parse, concurrent.futures
from html.parser import HTMLParser
from pathlib import Path
class Meta(HTMLParser):
    def __init__(self):
        super().__init__(); self.meta={}; self.title=''; self.in_title=False; self.images=[]; self.links=[]; self.anchor=None
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if tag=='meta': self.meta[a.get('property',a.get('name',''))]=a.get('content','')
        if tag=='title': self.in_title=True
        if tag=='a': self.anchor=[a.get('href',''),'']
        if tag=='img': self.images.append((a.get('alt','')+' '+a.get('title',''),a.get('data-src') or a.get('data-lazy-src') or a.get('src') or ''))
    def handle_endtag(self,tag):
        if tag=='title': self.in_title=False
        if tag=='a' and self.anchor: self.links.append(self.anchor); self.anchor=None
    def handle_data(self,data):
        if self.in_title: self.title+=data
        if self.anchor: self.anchor[1]+=data
def fetch(url):
    try:
        req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0 ChristmasTogether link preview'})
        with urllib.request.urlopen(req,timeout=12) as r:
            if 'html' not in r.headers.get('Content-Type',''): return None
            p=Meta(); p.feed(r.read(2000000).decode('utf-8','replace'))
            img=urllib.parse.urljoin(r.geturl(),p.meta.get('og:image:secure_url') or p.meta.get('og:image') or p.meta.get('twitter:image') or '')
            if not img.startswith('https://') or img==r.geturl(): img=''
            return (img,p.meta.get('og:title') or p.title,[(alt,urllib.parse.urljoin(r.geturl(),src)) for alt,src in p.images if src],[(urllib.parse.urljoin(r.geturl(),href),label) for href,label in p.links if href])
    except Exception: return None
def norm(s): return re.sub(r'[^a-z0-9]+',' ',s.lower()).strip()
path=Path('events-v27.json')
events=json.loads(path.read_text())
urls={e['url'] for e in events if e.get('url','').startswith('https://') and not e.get('photo')}
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
    results=dict(zip(sorted(urls),pool.map(fetch,sorted(urls))))
def choose(e,result):
    if not result: return None
    img,title,images,links=result
    name=norm(e['name'])
    if len(name)<5: return None
    matching=[src for alt,src in images if name in norm(alt+' '+urllib.parse.unquote(urllib.parse.urlparse(src).path)) and src.startswith('https://') and not re.search(r'logo|icon|\.svg(?:\?|$)',src,re.I)]
    if matching: return matching[0]
    if img and name in norm(title): return img
    return None
def enrich(e):
    if e.get('photo'): return False
    source=e.get('url','')
    result=results.get(source)
    img=choose(e,result)
    if not img and result:
        name=norm(e['name'])
        links=[url for url,label in result[3] if url.startswith('https://') and url!=source and urllib.parse.urlparse(url).hostname==urllib.parse.urlparse(source).hostname and (name in norm(label) or name in norm(urllib.parse.unquote(urllib.parse.urlparse(url).path)))]
        for link in list(dict.fromkeys(links))[:3]:
            img=choose(e,fetch(link))
            if img: source=link; break
    if not img: return False
    e['photo']=img; e['photoSource']=source
    return True
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
    count=sum(pool.map(enrich,events))
path.write_text(json.dumps(events,ensure_ascii=False,indent=2)+'\n')
print(f'Added {count} matching link preview images; {sum(bool(e.get("photo")) for e in events)} total.')
