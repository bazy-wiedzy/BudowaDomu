# PDF-y z list kontrolnych: miejsce na notatki + rysunki
import re,glob,os,subprocess,sys
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'; os.makedirs(R+'pdf',exist_ok=True)
CSS="""@page{size:A4;margin:16mm 14mm 16mm}body{font:12pt/1.45 Arial,Helvetica,sans-serif;color:#1d2327}h1{font-size:21pt;margin:0 0 4mm}h2{font-size:15pt;margin:7mm 0 2mm;break-after:avoid}h3{font-size:12.5pt;margin:4mm 0 1mm;break-after:avoid}
.c{display:flex;gap:3mm;margin:2mm 0;break-inside:avoid}.k{flex:0 0 5mm;height:5mm;border:1.6px solid #1d2327;border-radius:1mm;margin-top:.5mm}.n{border-bottom:1px solid #9aa3aa;height:8mm}.g{display:grid;grid-template-columns:1fr 1fr;gap:4mm;margin:3mm 0}.g img{width:100%;border:1px solid #ccc;border-radius:2mm;break-inside:avoid}.e{break-before:page}.d{display:flex;gap:8mm;margin:2mm 0 4mm}.d div{flex:1;border-bottom:1px solid #9aa3aa;padding-top:3mm}table{border-collapse:collapse;width:100%;font-size:11pt}td,th{border:1px solid #9aa3aa;padding:1.5mm 2mm;text-align:left}blockquote{margin:2mm 0;padding-left:4mm;border-left:3px solid #9aa3aa}"""
def il(s):
    s=re.sub(r"\[← [^\]]*\]\([^)]*\)|\[[^\]]* →\]\([^)]*\)","",s); s=re.sub(r"\[([^\]]+)\]\([^)]+\)",r"\1",s)
    return re.sub(r"\*\*(.+?)\*\*",r"<b>\1</b>",s)
def html(md):
    o=[];tab=False
    for l in md.split("\n"):
        if l.startswith("|"):
            if re.match(r"^\|[-| :]+\|$",l): continue
            c=[il(x.strip()) for x in l.strip("|").split("|")]; t="td" if tab else "th"
            if not tab: o.append("<table>"); tab=True
            o.append("<tr>"+"".join(f"<{t}>{x}</{t}>" for x in c)+"</tr>"); continue
        if tab: o.append("</table>"); tab=False
        m=re.match(r"^(#+) (.*)",l)
        if m: o.append(f"<h{len(m[1])}>{il(m[2])}</h{len(m[1])}>")
        elif re.match(r"^\s*- \[ \] ",l): o.append(f'<div class=c><div class=k></div><div>{il(re.sub(r"^\s*- \[ \] ","",l))}</div></div>')
        elif re.match(r"^\s*(-|\d+\.) ",l): o.append(f"<div class=c><div>•</div><div>{il(re.sub(r'^\s*(-|\d+\.) ','',l))}</div></div>")
        elif l.startswith(">"): o.append(f"<blockquote>{il(l[1:])}</blockquote>")
        elif l.startswith("!") or "Wersja do druku" in l: pass
        elif il(l).strip(" ·-"): o.append(f"<p>{il(l)}</p>")
    if tab: o.append("</table>")
    return "\n".join(o)
def pdf(naz,tyt,body):
    p=f'/tmp/{naz}.html'; open(p,'w').write(f'<!DOCTYPE html><html lang=pl><meta charset=utf-8><title>{tyt}</title><style>{CSS}</style>{body}')
    subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu','--no-pdf-header-footer','--allow-file-access-from-files',f'--print-to-pdf={R}pdf/{naz}.pdf','file://'+p],capture_output=True,timeout=100)
HD='<div class=d><div>Data:</div><div>Miejsce:</div><div>Kto był:</div></div>'; NT="<h3>Notatki</h3>"+"<div class=n></div>"*7
for f in ("ogledziny-dzialki","przed-zakupem-dzialki","przed-betonowaniem-fundamentow"):
    b=html(open(R+f'listy-kontrolne/{f}.md').read()); b=b.replace("</h1>","</h1>"+HD,1)
    if "betonow" in f: b+='<div class="g e">'+"".join(f'<img src="file://{R}assets/schematy/p-{n}.svg">' for n in("otulina","naroze-zbrojenia","wibrowanie","pielegnacja","dno-wykopu","przejscie-rury"))+"</div>"
    pdf(f,f,b+NT)
E={"07":"zageszczanie dno-wykopu","08":"otulina naroze-zbrojenia wibrowanie pielegnacja","09":"hydroizolacja-laczenie cokol-ocieplenie przejscie-rury zageszczanie","10":"pierwsza-warstwa przewiazanie nadproze pod-oknem","11":"stemple balkon-prety wieniec naroze-zbrojenia","12":"murlata drewno-komin","13":"membrana-zaklad okap wentylacja-dachu komin-obrobka","14":"przewiazanie drewno-komin","15":"montaz-okna parapet prog-tarasu","16":"przewody bruzdy","17":"spadek-rury otulina-rur bruzdy","18":"kanal-wentylacja kanal-zimno","20":"tasma-brzegowa styropian-podloga","21":"dylatacja tasma-brzegowa wilgoc-wylewki","22":"klej-styropian uklad-styropianu szczelina-styropian siatka okno-elewacja cokol-ocieplenie","23":"welna paroizolacja-sciana plyty-gk","24":"pompa-miejsce","25":"hydroizolacja-lazienka spadek-prysznic klej-plytki silikon","26":"wilgoc-wylewki podloga-szczelina","27":"drzwi-podciecie","28":"spadek-terenu kostka prog-tarasu"}
md=open(R+'listy-kontrolne/odbiory-etapow.md').read(); cz=re.split(r"\n(?=## \d\d)",md)
b="<h1>Odbiory etapów budowy</h1><p>Każdy etap ma osobną kartkę. Wydrukuj tę, której potrzebujesz, i podpisz ją z wykonawcą. Rysunki pokazują zasadę, a wymiary podaje projekt.</p>"
for c in cz[1:]:
    k=c[3:5]; b+=f'<div{"" if k=="01" else " class=e"}>'+html(c)+HD.replace("Miejsce:","Wykonawca:").replace("Kto był:","Podpisy:")
    if k in E: b+=('<div class=g style="grid-template-columns:1fr 1fr 1fr">' if len(E[k].split())>4 else '<div class=g>')+"".join(f'<img src="file://{R}assets/schematy/p-{n}.svg">' for n in E[k].split())+"</div>"
    b+="<h3>Usterki i terminy poprawek</h3>"+"<div class=n></div>"*4+"</div>"
pdf("odbiory-etapow","Odbiory etapów budowy",b)
