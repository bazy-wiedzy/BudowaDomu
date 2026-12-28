import json,re,urllib.parse,urllib.request,time,html,os
UA={"User-Agent":"BudowaDomu-repo/1.0 (https://github.com/bazy-wiedzy/BudowaDomu)"}
Q="""Schubkarre Garten|garden construction|lawn seeding|Rollrasen|sod lawn installation|raised bed garden|Hochbeet|drip irrigation|lawn sprinkler|Rasensprenger|tree planting stake|Baum pflanzen|mulch garden|compost bin|Regentonne|wildflower meadow garden|garden path paving|topsoil pile|rotary tiller|Gartenfräse|tree protection construction|Baumschutz Baustelle|home office desk|Schreibtisch Homeoffice|standing desk|garage workshop|Werkbank|woodworking shop|dust collector|CEE Steckdose|table saw workshop|fire extinguisher wall|garden shed|Gartenhaus|pergola garden|robotic lawn mower""".split("|")
out={}
for q in Q:
    p=urllib.parse.urlencode({"action":"query","format":"json","generator":"search","gsrsearch":q+" filetype:bitmap","gsrnamespace":6,"gsrlimit":8,"prop":"imageinfo","iiprop":"url|extmetadata|size","iiurlwidth":330})
    d=None
    for k in range(5):
        try: d=json.loads(urllib.request.urlopen(urllib.request.Request("https://commons.wikimedia.org/w/api.php?"+p,headers=UA),timeout=60).read()); break
        except Exception as e: print(q,e); time.sleep(12*(k+1))
    if not d: continue
    L=[]
    for g in sorted(d.get("query",{}).get("pages",{}).values(),key=lambda g:g["index"]):
        i=g["imageinfo"][0]; m=i.get("extmetadata",{}); lic=m.get("LicenseShortName",{}).get("value","")
        if re.search(r"\b(nc|nd)\b",lic,re.I) or i["width"]<900: continue
        L.append((g["title"],lic,i["thumburl"]))
    out[q]=L; time.sleep(3)
seen={};os.makedirs("szukaj/m",exist_ok=True);n=0;idx=[]
for q,L in out.items():
    for t,l,u in L:
        if t in seen: continue
        seen[t]=1
        try: b=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read()
        except Exception as e:
            time.sleep(10)
            try: b=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read()
            except Exception: continue
        open(f"szukaj/m/{n:03d}.jpg","wb").write(b); idx.append(f"{n:03d}\t{q}\t{t}\t{l}"); n+=1; time.sleep(.8)
open("szukaj/idx.tsv","w").write("\n".join(idx)); print(n)
