import json, os, urllib.request, html
from pathlib import Path
q='query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{contributionCount date}}}} repositories(first:100,privacy:PUBLIC,ownerAffiliations:OWNER){totalCount nodes{name stargazerCount forkCount primaryLanguage{name}}}}}'
req=urllib.request.Request('https://api.github.com/graphql',data=json.dumps({'query':q,'variables':{'login':'danilodelacruz0909-cloud'}}).encode(),headers={'Authorization':'Bearer '+os.environ['GITHUB_TOKEN'],'Content-Type':'application/json','User-Agent':'Ophireum-profile'})
data=json.load(urllib.request.urlopen(req))
if data.get('errors'): raise RuntimeError(data['errors'])
u=data['data']['user']; cal=u['contributionsCollection']['contributionCalendar']; repos=u['repositories']; out=Path('generated');out.mkdir(exist_ok=True)
def save(name,body,h=300):
 (out/name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="{h}" viewBox="0 0 1000 {h}"><rect width="1000" height="{h}" rx="14" fill="#081521"/>{body}</svg>')
def label(x,y,t,size=16):return f'<text x="{x}" y="{y}" fill="#bceef4" font-family="monospace" font-size="{size}">{html.escape(str(t))}</text>'
city=label(24,28,'CONTRIBUTION CITY / '+str(cal['totalContributions'])+' contributions')
grid=label(24,28,'PAC-MAN / CONTRIBUTION MATRIX')
for i,w in enumerate(cal['weeks']):
 for j,d in enumerate(w['contributionDays']):
  n=d['contributionCount']; x=30+i*17;y=65+j*27; h=min(65,n*4)
  if n: city+=f'<path d="M{x} {y} l9 -5 9 5 -9 5z M{x} {y} v{-h} l9 -5 9 5 v{h} l-9 5z" fill="#147d91" stroke="#39dce5" stroke-width=".6"/>'
  grid+=f'<rect x="{x}" y="{y}" width="13" height="13" rx="2" fill="{["#172b38","#165565","#18899b","#26dce5"][min(3,n)]}"/>'
grid+='<g><animateTransform attributeName="transform" type="translate" from="0 0" to="900 0" dur="8s" repeatCount="indefinite"/><path d="M30 72 L42 64 A14 14 0 1 0 42 80 Z" fill="#ffd84a"/></g>'
save('city.svg',city);save('pacman.svg',grid)
stars=sum(r['stargazerCount'] for r in repos['nodes']); forks=sum(r['forkCount'] for r in repos['nodes'])
langs={}
for r in repos['nodes']:
 l=r['primaryLanguage']
 if l: langs[l['name']]=langs.get(l['name'],0)+1
body=label(25,32,'PUBLIC ENGINEERING METRICS',22)
for i,(k,v) in enumerate([('Public repositories',repos['totalCount']),('Contributions',cal['totalContributions']),('Stars (first 100 repos)',stars),('Forks (first 100 repos)',forks)]):body+=label(25+i*245,85,k,12)+label(25+i*245,125,v,30)
body+=label(25,170,'Primary languages: '+', '.join(f'{k} ({v})' for k,v in sorted(langs.items(),key=lambda p:-p[1])[:6]),14)
save('metrics.svg',body,200)
save('milestones.svg',label(25,35,'VERIFIED ACTIVITY MILESTONES',22)+label(25,85,f'{cal["totalContributions"]} contributions  /  {repos["totalCount"]} public repositories  /  {stars} stars',18),120)
