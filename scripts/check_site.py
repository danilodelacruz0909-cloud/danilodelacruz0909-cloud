from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
class Check(HTMLParser):
 def handle_starttag(self,tag,attrs):
  for k,v in attrs:
   if k not in ('href','src') or not v:continue
   u=urlsplit(v)
   if not u.scheme and not u.netloc and u.path:assert (Path('site')/u.path).exists(),v
for p in Path('site').glob('*.html'):Check().feed(p.read_text())
print('Local HTML links verified')
