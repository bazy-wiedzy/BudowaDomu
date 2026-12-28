import json,re,urllib.parse,urllib.request,time,html,os
UA={"User-Agent":"BudowaDomu-repo/1.0 (https://github.com/bazy-wiedzy/BudowaDomu)"}
Q="""KNX actuator|KNX Taster|EIB KNX installation|smart home hub|Home Assistant hardware|Zigbee sensor|motion detector wall|Bewegungsmelder|Rolladen Schalter|Unterputzdose|Unterputz Relais|Shelly relay|smart plug|electricity distribution board DIN rail|Verteilerkasten KNX|smart lock door|Türschloss elektronisch|keypad door lock|video doorbell|weather station roof|Anemometer house|awning sensor|Außenjalousie Raffstore|external venetian blinds|Raspberry Pi home automation|ESP8266 sensor|smart thermostat|room thermostat wall|Raumthermostat|water shutoff valve motorized|water leak detector|smoke detector ceiling|Rauchmelder|smart meter Germany|Stromzähler digital|wallbox garage|home battery storage|garage door opener|network cabinet home|patch panel home|Leerrohr Wand|electrical wiring house construction|Elektroinstallation Rohbau|Kabel Decke Rohbau|Fenstermontage|window installation construction|Fenster Einbau Rohbau|bathroom waterproofing membrane|Abdichtung Dusche|shower waterproofing|Lüftungsanlage Wohnraum|heat recovery ventilation unit|Lüftungsrohre Decke|ventilation ducts house|rental house keys|key box wall|Schlüsselkasten|duplex house Poland|Zweifamilienhaus|vinyl plank flooring""".split("|")
out={}
for q in Q:
    p=urllib.parse.urlencode({"action":"query","format":"json","generator":"search","gsrsearch":q+" filetype:bitmap","gsrnamespace":6,"gsrlimit":7,"prop":"imageinfo","iiprop":"url|extmetadata|size","iiurlwidth":330})
    try: d=json.loads(urllib.request.urlopen(urllib.request.Request("https://commons.wikimedia.org/w/api.php?"+p,headers=UA),timeout=60).read())
    except Exception as e: print(q,e); continue
    L=[]
    for g in sorted(d.get("query",{}).get("pages",{}).values(),key=lambda g:g["index"]):
        i=g["imageinfo"][0]; m=i.get("extmetadata",{}); lic=m.get("LicenseShortName",{}).get("value","")
        if re.search(r"\b(nc|nd)\b",lic,re.I) or i["width"]<900: continue
        L.append((g["title"],lic,i["thumburl"]))
    out[q]=L; time.sleep(.6)
seen={};os.makedirs("szukaj/m",exist_ok=True);n=0;idx=[]
for q,L in out.items():
    for t,l,u in L:
        if t in seen: continue
        seen[t]=1
        try: b=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read()
        except Exception as e: time.sleep(3); continue
        open(f"szukaj/m/{n:03d}.jpg","wb").write(b); idx.append(f"{n:03d}\t{q}\t{t}\t{l}"); n+=1; time.sleep(.35)
open("szukaj/idx.tsv","w").write("\n".join(idx)); print(n)
