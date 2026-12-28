import json,urllib.request,urllib.parse,io,time,subprocess,sys
from PIL import Image,ImageDraw
H={'User-Agent':'BudowaDomu/1.0 (https://github.com/bazy-wiedzy/BudowaDomu; szukanie zdjec)'}
def get(u):
    for i in range(4):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=40).read()
        except Exception as e: time.sleep(4*(i+1))
    return None
seen=set();out=[]
for l in open('szukaj/zapytania.txt'):
    q=l.strip()
    if not q: continue
    u='https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(dict(action='query',format='json',generator='search',gsrsearch=q+' filetype:bitmap',gsrnamespace=6,gsrlimit=10,prop='imageinfo',iiprop='url|size|extmetadata',iiurlwidth=330))
    d=get(u)
    if not d: print('X',q);continue
    for p in sorted(json.loads(d).get('query',{}).get('pages',{}).values(),key=lambda p:p.get('index',0)):
        t=p['title'];i=p['imageinfo'][0];li=i['extmetadata'].get('LicenseShortName',{}).get('value','?')
        if t in seen or i['width']<800 or 'HABS' in t or 'HAER' in t: continue
        seen.add(t);b=get(i['thumburl']);time.sleep(.3)
        try: im=Image.open(io.BytesIO(b)).convert('RGB')
        except Exception: continue
        im.thumbnail((240,180));out.append((q,t,li,im))
W=8
for s in range(0,len(out),48):
    c=out[s:s+48];A=Image.new('RGB',(W*246,((len(c)+W-1)//W)*200),'white');D=ImageDraw.Draw(A)
    for k,(q,t,li,im) in enumerate(c):
        x,y=k%W*246,k//W*200;A.paste(im,(x,y+14));D.text((x+2,y),str(s+k)+' '+q[:30],fill='red')
    A.save(f'szukaj/ark{s//48:02d}.jpg',quality=72)
open('szukaj/lista.tsv','w').write(''.join(f'{k}\t{t}\t{li}\n' for k,(q,t,li,im) in enumerate(out)))
