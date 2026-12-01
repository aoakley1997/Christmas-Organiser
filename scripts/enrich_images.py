import json, re, urllib.request, urllib.parse, concurrent.futures
from html.parser import HTMLParser
from pathlib import Path
class Meta(HTMLParser):
    def __init__(self):
        super().__init__(); self.meta={}; self.title=''; self.in_title=False; self.images=[]
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if tag=='meta': self.meta[a.get('property',a.get('name',''))]=a.get('content','')
        if tag=='title': self.in_title=True
        if tag=='img': self.images.append((a.get('alt','')+' '+a.get('title',''),a.get('data-src') or a.get('src') or ''))
    def handle_endtag(self,tag):
        if tag=='title': self.in_title=False
    def handle_data(self,data):
        if self.in_title: self.title+=data
def fetch(url):
    try:
        req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0 ChristmasTogether link preview'})
        with urllib.request.urlopen(req,timeout=12) as r:
            if 'html' not in r.headers.get('Content-Type',''): return None
            p=Meta(); p.feed(r.read(2000000).decode('utf-8','replace'))
            img=urllib.parse.urljoin(r.geturl(),p.meta.get('og:image:secure_url') or p.meta.get('og:image') or p.meta.get('twitter:image') or '')
            if not img.startswith('https://') or img==r.geturl(): img=''
            return (img,p.meta.get('og:title') or p.title,[(alt,urllib.parse.urljoin(r.geturl(),src)) for alt,src in p.images if src])
    except Exception: return None
def norm(s): return re.sub(r'[^a-z0-9]+',' ',s.lower()).strip()
path=Path('events-v27.json')
events=json.loads(path.read_text())
urls={e['url'] for e in events if e.get('url','').startswith('https://') and not e.get('photo')}
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
    results=dict(zip(sorted(urls),pool.map(fetch,sorted(urls))))
count=0
for e in events:
    result=results.get(e.get('url'))
    if e.get('photo') or not result: continue
    img,title,images=result
    name=norm(e['name'])
    if len(name)<5: continue
    matching=[src for alt,src in images if name in norm(alt) and src.startswith('https://') and not re.search(r'logo|icon|\.svg(?:\?|$)',src,re.I)]
    if matching: img=matching[0]
    elif name not in norm(title): continue
    if not img: continue
    e['photo']=img; e['photoSource']=e['url']; count+=1
path.write_text(json.dumps(events,ensure_ascii=False,indent=2)+'\n')
print(f'Added {count} matching link preview images; {sum(bool(e.get("photo")) for e in events)} total.')
