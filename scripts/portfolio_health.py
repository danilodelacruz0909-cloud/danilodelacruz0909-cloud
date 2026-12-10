import json, urllib.request, urllib.error, datetime, pathlib, time, xml.etree.ElementTree as ET, html
out=pathlib.Path("public-data");out.mkdir(exist_ok=True)
def fetch(url):
 with urllib.request.urlopen(urllib.request.Request(url,headers={"User-Agent":"EngineeringPortfolio"}),timeout=15) as r:return json.load(r)
data={"updated":datetime.datetime.now(datetime.timezone.utc).isoformat(),"accounts":[]}
for user in ["danilodelacruz0909-cloud","OphireumTechnology"]:
 try:
  repos=fetch("https://api.github.com/users/"+user+"/repos?per_page=100")
  data["accounts"].append({"user":user,"repositories":[{k:r.get(k) for k in ["name","html_url","language","pushed_at","stargazers_count","open_issues_count","archived"]} for r in repos if not r["private"]]})
 except Exception as e:data["accounts"].append({"user":user,"error":type(e).__name__})
try:
 start=time.monotonic()
 with urllib.request.urlopen(urllib.request.Request("https://ophireummultimedia.com/",headers={"User-Agent":"EngineeringPortfolio"}),timeout=20) as r:data["website"]={"status":r.status,"milliseconds":round((time.monotonic()-start)*1000)}
except urllib.error.HTTPError as e:data["website"]={"status":e.code}
except Exception as e:data["website"]={"error":type(e).__name__}
try:
 data["releases"]=[{"tag":r["tag_name"],"url":r["html_url"],"published":r["published_at"]} for r in fetch("https://api.github.com/repos/OphireumTechnology/taxguard/releases?per_page=5")]
except Exception as e:data["release_error"]=type(e).__name__
(out/"portfolio.json").write_text(json.dumps(data,indent=2))
lines=["# Public engineering status","Updated: "+data["updated"],"Website: "+str(data["website"])]
for a in data["accounts"]:lines.append(a["user"]+": "+str(len(a["repositories"]))+" public repositories" if "repositories" in a else a["user"]+": unavailable")
lines.append("Security scope: XML parsing, Python compilation and static portfolio checks only; not a vulnerability audit.")
(out/"status.md").write_text(chr(10).join(lines)+chr(10))
for p in pathlib.Path("assets").glob("*.svg"):ET.parse(p)
