import json, urllib.request, xml.etree.ElementTree as ET, html, pathlib, datetime, os
out=pathlib.Path('engineering-data'); out.mkdir(exist_ok=True)
def get(url, github=False):
 headers={'User-Agent':'PublicEngineeringPortfolio'}
 if github: headers['Authorization']='Bearer '+os.environ['GITHUB_TOKEN']
 with urllib.request.urlopen(urllib.request.Request(url,headers=headers),timeout=25) as r: return r.read()
rows=[]
for user in ['danilodelacruz0909-cloud','OphireumTechnology']:
 data=json.loads(get('https://api.github.com/users/'+user+'/repos?per_page=100&type=owner',True))
 public=[r for r in data if not r.get('private') and r.get('visibility','public')=='public']
 rows.append((user,len(public),sum(r['stargazers_count'] for r in public)))
now=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M UTC')
svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 180"><rect width="900" height="180" rx="12" fill="#081521"/><text x="24" y="32" fill="#26dce5" font-size="22">PUBLIC REPOSITORY DASHBOARD</text>'
for i,(u,n,s) in enumerate(rows): svg+=f'<text x="24" y="{70+i*35}" fill="#e0f4fa" font-size="18">{html.escape(u)} | {n} public repositories | {s} stars</text>'
svg+=f'<text x="24" y="155" fill="#9bbbc7" font-size="13">Snapshot {now} | first 100 repositories per account</text></svg>'
(out/'dashboard.svg').write_text(svg)
news=['# Engineering reading feed','Updated '+now,'']
for url in ['https://github.blog/engineering/feed/','https://blog.python.org/feeds/posts/default']:
 try:
  root=ET.fromstring(get(url)); items=root.findall('.//item') or root.findall('{http://www.w3.org/2005/Atom}entry')
  if not items: news.append('- No articles returned: '+url)
  for item in items[:5]:
   title=item.findtext('title') or item.findtext('{http://www.w3.org/2005/Atom}title') or 'Article'; link=item.findtext('link'); atom=item.find('{http://www.w3.org/2005/Atom}link'); link=link or (atom.get('href') if atom is not None else '')
   if link.startswith('https://') and not any(c in link for c in ' <>\t'+chr(10)+chr(13)): news.append('- '+html.escape(title).replace('[','(').replace(']',')').replace('\n',' ')+' — '+link)
 except Exception: news.append('- Feed unavailable: '+url)
(out/'news.md').write_text('\n'.join(news)+'\n')
ET.parse(out/'dashboard.svg')
