import hashlib,json,os,urllib.request,pathlib,datetime
from html.parser import HTMLParser
class Extract(HTMLParser):
 def __init__(self): super().__init__(); self.skip=0; self.parts=[]
 def handle_starttag(self,t,a):
  if t in ('script','style'): self.skip+=1
  if t=='a' and not self.skip:
   self.parts.extend(v for k,v in a if k=='href' and v)
 def handle_endtag(self,t):
  if t in ('script','style') and self.skip:self.skip-=1
 def handle_data(self,d):
  if not self.skip:self.parts.append(' '.join(d.split()))
sources=json.loads(pathlib.Path('sources.json').read_text()); state=pathlib.Path('source_state.json'); old=json.loads(state.read_text()) if state.exists() else {}; new=dict(old); notices=[]; health={}; today=datetime.datetime.now(datetime.timezone.utc).isoformat()
for name,url in sources.items():
 try:
  req=urllib.request.Request(url,headers={'User-Agent':'HolidayCalendarMonitor/1.0'})
  with urllib.request.urlopen(req,timeout=35) as r: raw=r.read(8_000_001); charset=r.headers.get_content_charset() or 'utf-8'
  if len(raw)>8_000_000:raise ValueError('Response too large')
  parser=Extract();parser.feed(raw.decode(charset,errors='replace')); content='\n'.join(x for x in parser.parts if x)
  if len(content)<100:raise ValueError('Insufficient page content')
  digest=hashlib.sha256(content.encode()).hexdigest()
  if old.get(name)!=digest:notices.append(f'- {name}: page changed or first check — {url}')
  new[name]=digest
  health[name]={"url":url,"checked_at":today,"status":"reachable","changed":old.get(name)!=digest}
 except Exception as e:
  health[name]={"url":url,"checked_at":today,"status":"failed","error":str(e)}
  notices.append(f'- {name}: check failed ({type(e).__name__}: {e}) — {url}')
pathlib.Path('source_health.json').write_text(json.dumps(health,indent=2)+'\n')
state.write_text(json.dumps(new,indent=2,sort_keys=True)+'\n')
pathlib.Path('review.txt').write_text('\n'.join(notices))
print('\n'.join(notices) or 'No page changes detected')
