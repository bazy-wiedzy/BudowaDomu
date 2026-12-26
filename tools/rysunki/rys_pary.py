from rys import *
import itertools
PW,PH=296,220; NAZ=[]; _c=itertools.count()
G,Z="#2b8a3e","#d6336c"; Z="#c92a2a"
def pan(x,ok,body,cap,h):
    c=G if ok else Z; i=next(_c)
    zn=Pa("M10 17 L16 23 L27 9","#fff",4) if ok else Pa("M11 9 L25 23 M25 9 L11 23","#fff",4)
    o=f'<g transform="translate({x} 52)"><clipPath id="c{i}"><rect width="{PW}" height="{PH}"/></clipPath>'
    o+=R(0,0,PW,32,c,c)+zn+T(40,23,"Dobrze" if ok else "Źle","o b",ex='style="fill:#fff"')
    o+=f'<g transform="translate(0 32)"><g clip-path="url(#c{i})"><rect width="{PW}" height="{PH}" fill="#f4f7f9"/>{body}</g><rect width="{PW}" height="{PH}" fill="none" stroke="{c}" stroke-width="3"/></g>'
    for j,l in enumerate(cap): o+=T(2,32+PH+24+21*j,l,"o")
    return o+'</g>'
def para(naz,tyt,g,b,cg,cb,uw=""):
    a,c=wrap(cg,33),wrap(cb,33); n=max(len(a),len(c)); h=52+32+PH+24+21*n
    body=pan(14,True,g,a,h)+pan(330,False,b,c,h)
    for l in wrap(uw,76): body+=T(16,h+14,l,"m"); h+=21
    zapisz(naz,tyt,body,h+10,f"{tyt}. Dobrze: {cg} Źle: {cb}"); NAZ.append((naz,tyt,cg,cb))
def kolo(x,y,r=22): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#e8590c" stroke-width="4"/>'
def strz(x1,y1,x2,y2,c="#1971c2",sw=4):
    import math; a=math.atan2(y2-y1,x2-x1); k=6+sw*2
    p=[(round(x2-k*math.cos(a+d),1),round(y2-k*math.sin(a+d),1)) for d in(.5,-.5)]
    return Ln(x1,y1,round(x2-k*.6*math.cos(a),1),round(y2-k*.6*math.sin(a),1),c,sw)+P([(x2,y2)]+p,c,c)
def tx(x,y,s,a="middle",c="m b"): 
    return f'<text x="{x}" y="{y}" class="{c}" text-anchor="{a}" stroke="#f4f7f9" stroke-width="5" paint-order="stroke" stroke-linejoin="round">{esc(s)}</text>'
def mur(x,y,w,h,bw=60,bh=30,off=30,f="#d5d9dc",s="#7f878d"):
    i=next(_c); o=f'<clipPath id="c{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#c{i})">'
    r=0; yy=y+h-bh
    while yy>y-bh:
        xx=x-(off if r%2 else 0)
        while xx<x+w: o+=R(xx,yy,bw,bh,f,s,2); xx+=bw
        yy-=bh; r+=1
    return o+'</g>'+R(x,y,w,h,"none","#3b444a",1.5)
def krople(pts): return "".join(Pa(f"M{x} {y} q-6 10 0 13 q6 -3 0 -13Z","#1971c2",1,"#4dabf7") for x,y in pts)
def rysa(d): return Pa(d,"#c92a2a",3)
def pret(x,y,r=5): return Ci(x,y,r,"#7b2d12","#3b1505",1)
# ---------- 07 ziemia ----------
def ubij(x,y): return R(x,y-16,52,10,"#495057")+R(x+12,y-34,28,18,"#f08c00")+Ln(x+36,y-30,x+66,y-66,"#495057",4)
para("p-zageszczanie","Zagęszczanie podsypki",
 R(0,190,296,30,"grunt")+"".join(R(30,190-32*(i+1),236,32,"piasek") for i in range(4))+ubij(110,62)+tx(148,150,"cienkie warstwy"),
 R(0,190,296,30,"grunt")+R(30,62,236,128,"piasek")+ubij(110,62)+R(30,96,236,94,"#f8e7c0","none",0)+"".join(Ci(50+k*37%220,110+(k*29)%70,4,"#fff","#b08d3c",1.5) for k in range(14))+tx(148,150,"luźno w środku"),
 "Piasek układany warstwami po ok. 20–30 cm, każda ubita osobno.","Cały piasek wsypany naraz. Zagęszczarka ubija tylko wierzch.","Skutek błędu: podłoga osiada, a ściany działowe pękają po kilku latach.")
para("p-dno-wykopu","Dno wykopu pod fundament",
 P([(0,60),(60,60),(80,170),(216,170),(236,60),(296,60),(296,220),(0,220)],"grunt")+R(92,158,112,12,"beton")+R(108,120,80,38,"beton")+tx(148,200,"nienaruszony grunt"),
 P([(0,60),(60,60),(80,196),(216,196),(236,60),(296,60),(296,220),(0,220)],"grunt")+P([(77,170),(219,170),(216,196),(80,196)],"#c9ab83")+"".join(Ci(90+k*13,176+(k*7)%16,3.5,"#8a6a45") for k in range(10))+R(108,132,80,38,"beton","#3b444a",1,'transform="rotate(5 148 150)"')+krople([(96,150),(204,146)]),
 "Kopanie do poziomu z projektu. Na dno od razu trafia chudy beton.","Wykop za głęboki i zasypany luźną ziemią. Dom stoi na gąbce.","Przekopane miejsce wypełnia się chudym betonem lub zagęszczoną podsypką według kierownika.")
# ---------- 08 fundament ----------
def lawa(y,dol): return R(48,60,200,130,"beton")+R(66,y,164,86,"none","#7b2d12",4)+"".join(pret(x,yy,7) for x in(74,148,222) for yy in(y+8,y+78))
para("p-otulina","Zbrojenie i otulina",
 R(0,190,296,30,"grunt")+R(34,180,228,10,"beton")+R(48,50,200,130,"beton")+R(66,66,164,92,"none","#7b2d12",4)+"".join(pret(x,yy,7) for x in(74,148,222) for yy in(74,150))+R(96,160,22,20,"#495057")+R(178,160,22,20,"#495057")+tx(148,114,"beton wokół"),
 R(0,180,296,40,"grunt")+R(48,50,200,130,"beton")+R(66,90,164,92,"none","#7b2d12",4)+"".join(pret(x,yy,7) for x in(74,148,222) for yy in(98,178))+kolo(148,176,30)+tx(148,130,"pręty na ziemi"),
 "Pręty na podkładkach. Beton otacza je z każdej strony.","Pręty leżą na gruncie. Woda dochodzi do stali i ją niszczy.","Pod ławą w gruncie potrzeba zwykle ok. 5 cm betonu wokół stali. Dokładną wartość podaje projekt.")
def naroze(ok):
    o=P([(40,40),(296,40),(296,120),(120,120),(120,220),(40,220)],"beton")
    if ok: o+=Pa("M296 58 H58 V220","#7b2d12",5)+Pa("M296 102 H58 V160","#7b2d12",5)+Pa("M102 220 V58 H200","#7b2d12",5)
    else: o+=Pa("M296 58 H60","#7b2d12",5)+Pa("M296 102 H60","#7b2d12",5)+Pa("M58 220 V118","#7b2d12",5)+Pa("M102 220 V118","#7b2d12",5)+kolo(80,106,34)
    return o
para("p-naroze-zbrojenia","Zbrojenie w narożniku (widok z góry)",naroze(True)+tx(200,160,"pręty zagięte"),naroze(False)+tx(210,160,"proste końce"),
 "Pręty skręcają za róg i zachodzą na pręty drugiej ściany.","Pręty kończą się przy rogu. Narożnik nie jest niczym połączony.","Tak samo sprawdzaj ławy i wieńce. Długość zakładu podaje projekt.")
para("p-wibrowanie","Zagęszczanie betonu",
 R(30,50,236,150,"beton")+"".join(pret(x,176,6) for x in range(60,250,44))+Pa("M150 0 Q170 20 150 50 V130","#212529",10)+R(142,110,16,46,"#868e96")+"".join(Pa(f"M{148-r} 134 a{r} {r} 0 0 1 {2*r} 0","#1971c2",2.5) for r in(26,42)),
 R(30,50,236,150,"beton")+"".join(pret(x,176,6) for x in range(60,250,44))+"".join(Pa(f"M{x} {y} q8 -14 20 -4 q14 4 4 16 q-10 12 -20 4 q-12 -4 -4 -16Z","#3b444a",1.5,"#fff") for x,y in((44,160),(90,170),(140,158),(200,172),(228,150)))+kolo(112,172,34),
 "Beton zagęszczony wibratorem. Szczelnie otacza pręty.","Beton tylko wylany. Zostają dziury, czyli raki.","Dużych raków nie zaciera się zaprawą po cichu. O naprawie decyduje kierownik.")
para("p-pielegnacja","Beton w pierwszych dniach",
 Ci(250,36,20,"#ffd43b","#f08c00",2)+R(20,110,256,70,"beton")+Pa("M12 184 V104 H284 V184","#1971c2",6)+krople([(60,84),(120,84),(180,84)])+R(0,180,296,40,"grunt")+tx(148,72,"mokro i pod folią"),
 Ci(250,36,24,"#ffd43b","#f08c00",2)+"".join(strz(236-k*34,64,220-k*38,100,"#f08c00",3) for k in range(4))+R(20,110,256,70,"beton")+rysa("M70 110 l8 18 l-6 16 l10 20")+rysa("M150 110 l-7 14 l8 20 l-4 16")+rysa("M220 110 l6 22 l-8 14")+R(0,180,296,40,"grunt"),
 "Beton przykryty i zwilżany zwykle przez co najmniej 7 dni.","Beton schnie na słońcu i wietrze. Pęka i jest słabszy.")
# ---------- 09 izolacje ----------
def cokol(): return R(0,150,296,70,"grunt")
para("p-hydroizolacja-laczenie","Izolacja pozioma i pionowa",
 R(0,120,100,100,"grunt")+R(110,130,70,90,"bloczek")+R(110,20,70,96,"mur")+R(180,130,116,30,"beton")+R(180,160,116,60,"piasek")+Pa("M106 220 V123 H296","#111",9)+tx(236,108,"jedna linia"),
 R(0,120,100,100,"grunt")+R(110,130,70,90,"bloczek")+R(110,20,70,96,"mur")+R(180,130,116,30,"beton")+R(180,160,116,60,"piasek")+Pa("M106 220 V160","#111",9)+Pa("M110 123 H168","#111",9)+Pa("M204 123 H296","#111",9)+strz(60,140,122,140)+strz(190,190,190,112)+kolo(106,140,20)+kolo(188,124,18),
 "Izolacja ściany łączy się z izolacją podłogi bez przerwy.","Są dwie przerwy. Przez każdą woda wchodzi w mur.")
def cok(ok):
    o=R(0,130,296,90,"grunt")+R(110,130,60,90,"bloczek")+R(110,0,60,130,"mur")+R(170,140,126,24,"beton")+R(170,116,126,24,"styropian")+R(170,96,126,20,"wylewka")
    o+=R(66,0,44,220,"styropian") if ok else R(66,0,44,84,"styropian")
    if not ok: o+=strz(150,110,50,110,"#e03131",6)+kolo(92,112,30)
    return o
para("p-cokol-ocieplenie","Ocieplenie przy ziemi",cok(True)+tx(30,80,""),cok(False),
 "Ocieplenie schodzi ze ściany pod ziemię bez przerwy.","Ocieplenie kończy się nad ziemią. Dolny pas ściany jest zimny.","Skutek błędu: chłodna podłoga przy ścianie i pleśń w narożnikach.")
def przep(ok):
    o=R(0,0,110,220,"grunt")+R(110,0,76,220,"beton")+R(186,0,110,220,"#eef2f5","none",0)
    if ok: o+=R(100,82,96,56,"#fff")+R(104,86,18,48,"#212529")+R(174,86,18,48,"#212529")+R(0,94,296,32,"#f08c00")
    else: o+=R(0,94,296,32,"#f08c00")+Pa("M110 90 q14 -10 26 2 q14 -10 24 2 q12 -10 26 0","#1971c2",5)+krople([(200,96),(206,122),(204,150)])+P([(186,196),(250,196),(262,210),(186,210)],"#74c0fc")+kolo(196,108,30)
    return o
para("p-przejscie-rury","Rura przez ścianę fundamentową",przep(True)+tx(242,170,"sucho"),przep(False)+tx(238,170,"mokro"),
 "Rura w tulei, a wokół niej uszczelnienie.","Rura zabetonowana lub obłożona zaprawą. Pracuje i przecieka.")
# ---------- 10 ściany ----------
para("p-przewiazanie","Przesunięcie bloczków",mur(28,30,240,180,80,36,40),mur(28,30,240,180,80,36,6)+rysa("M108 30 l-6 36 l2 36 l-5 36 l3 36 l-4 36"),
 "Spoiny pionowe mijają się. Ściana pracuje jako całość.","Spoiny są prawie jedna nad drugą. Tędy pójdzie pęknięcie.","Przesunięcie to zwykle ok. 10 cm lub więcej, zależnie od wysokości bloczka.")
def nadp(k): 
    o=mur(20,20,256,200,64,30,32)+R(88,110,120,110,"#eaf6fd")
    return o+R(88-k,80,120+2*k,30,"beton","#1d2327",2)
para("p-nadproze","Belka nad oknem",nadp(44)+tx(148,170,"okno"),nadp(8)+tx(148,170,"okno")+rysa("M84 110 l-12 24 l6 22 l-10 24")+rysa("M212 110 l12 24 l-6 22 l10 24")+kolo(84,96,22)+kolo(212,96,22),
 "Belka mocno wchodzi w ścianę po obu stronach.","Belka ledwo leży na brzegu. Mur pod nią pęka.","Minimalną długość oparcia podaje producent belki lub projekt. Zmierz ją, zanim belka zniknie pod tynkiem.")
def podok(ok):
    o=mur(20,20,256,200,64,30,32)+R(88,20,120,90,"#eaf6fd","#1d2327",2)
    if ok: o+=Ln(40,140,256,140,"#7b2d12",7)
    else: o+=rysa("M88 110 l-8 26 l8 22 l-10 40")+rysa("M208 110 l8 26 l-8 22 l10 40")
    return o
para("p-pod-oknem","Mur pod oknem",podok(True)+tx(148,64,"okno"),podok(False)+tx(148,64,"okno"),
 "W spoinie pod oknem leżą pręty wystające poza otwór.","Brak prętów. Od narożników okna idą ukośne rysy.","Dotyczy zwłaszcza betonu komórkowego i szerokich okien.")
def pierw(ok):
    o=R(0,180,296,40,"beton")+Ln(0,176,296,176,"#111",7)
    if ok: o+=R(20,156,256,17,"#adb5bd")+"".join(R(20+64*i,112,64,44,"#d5d9dc","#7f878d",2) for i in range(4))+"".join(R(20+64*i-32,68,64,44,"#d5d9dc","#7f878d",2) for i in range(1,5))+R(70,46,120,20,"#f08c00")+R(118,50,24,12,"#d3f9d8")+Ci(130,56,4,"#2b8a3e")
    else: o+="".join(R(20+64*i,128+[0,8,-6,5][i],64,44,"#d5d9dc","#7f878d",2,f'transform="rotate({[2,-3,3,-2][i]} {52+64*i} 150)"') for i in range(4))+"".join(R(52+64*i,84+[4,-4,3][i],64,44,"#d5d9dc","#7f878d",2,f'transform="rotate({[-2,3,-3][i]} {84+64*i} 106)"') for i in range(3))
    return o
para("p-pierwsza-warstwa","Pierwsza warstwa bloczków",pierw(True),pierw(False),"Ułożona na zaprawie wyrównującej i sprawdzona poziomicą.","Krzywa od początku. Każda następna warstwa powiela błąd.")
# ---------- 11 strop ----------
def wien(ok):
    o=R(120,130,80,90,"bloczek")+R(120,0,80,50,"bloczek")+R(200,64,96,66,"beton")+R(120 if not ok else 140,50,80 if not ok else 60,80,"beton")
    o+="".join(pret(x,y,5) for x in((156,188) if ok else(134,188)) for y in(66,114))
    o+=R(60,0,60,220,"styropian") if ok else R(90,0,30,50,"styropian")+R(90,130,30,90,"styropian")+strz(170,90,50,90,"#e03131",6)
    if ok: o+=R(120,50,20,80,"styropian")
    return o
para("p-wieniec","Wieniec i ocieplenie",wien(True),wien(False)+kolo(104,90,28),"Beton jest zakryty ociepleniem od zewnątrz.","Beton wychodzi na elewację. Ciepło ucieka na całym obwodzie domu.")
def balkon(ok):
    y=86 if ok else 126
    o=R(150,130,60,90,"mur")+R(150,0,60,76,"mur")+R(20 if ok else 20,76,276,54,"beton","#3b444a",1.5,'' if ok else 'transform="rotate(-3 180 100)"')+Ln(30,y,290,y,"#7b2d12",7)
    if not ok: o+=rysa("M148 76 l4 18 l-6 14")+kolo(148,84,22)
    else: o+=strz(60,30,60,72,"#495057",4)
    return o
para("p-balkon-prety","Balkon: gdzie leżą główne pręty",balkon(True)+tx(60,24,"ciężar"),balkon(False),"Główne pręty są u góry, bo tam płyta się rozciąga.","Główne pręty są na dole. Płyta pęka przy ścianie.","To błąd zagrażający życiu. Przed betonowaniem balkonu zawsze potrzebny jest odbiór kierownika.")
def stem(ok):
    o=R(20,50,256,36,"beton")+R(0,40,30,150,"mur")+R(266,40,30,150,"mur")+R(0,190,296,30,"piasek")
    if ok: o+="".join(R(x,86,10,96,"drewno")+R(x-16,182,42,8,"drewno") for x in(70,140,210))+R(50,86,200,8,"drewno")
    else: o=o.replace(R(20,50,256,36,"beton"),Pa("M20 50 Q148 84 276 50 V86 Q148 122 20 86Z","#3b444a",1.5,F("beton")))+rysa("M140 100 l6 -14 l-4 -12")+rysa("M168 99 l-5 -14 l5 -10")+R(60,178,100,10,"drewno")
    return o
para("p-stemple","Stemple pod stropem",stem(True),stem(False),"Stoją gęsto na deskach do czasu wskazanego w projekcie.","Zdjęte za wcześnie. Strop się ugina i pęka.","Beton dochodzi do pełnej wytrzymałości ok. 28 dni. Termin rozbiórki ustala kierownik, nie ekipa.")
# ---------- 12 więźba ----------
def murl(ok):
    o=R(90,110,116,110,"bloczek")+R(90,84,116,40,"beton")
    o+=(Ln(100,82,196,82,"#111",6) if ok else "")+R(112,36,72,46 if ok else 48,"drewno","#6b4a1c",2)
    if ok: o+=R(144,20,8,96,"#495057")+R(134,28,28,8,"#495057")+R(138,20,20,8,"#343a40")
    else: o+=strz(148,150,148,92)+krople([(120,88),(176,88)])+strz(214,80,270,30,"#e03131",5)
    return o
para("p-murlata","Belka na ścianie, czyli murłata",murl(True),murl(False)+tx(236,120,"wiatr"),"Leży na papie i jest przykręcona do betonu śrubami.","Bez papy i bez śrub. Drewno wilgotnieje, a wiatr może ruszyć dach.")
def kom(ok):
    x=16 if ok else 0
    o=R(112,0,72,220,"mur")+R(134,0,28,220,"#343a40")
    o+=R(0,90,112-x*1.8,36,"drewno")+R(184+x*1.8,90,120,36,"drewno")
    if ok: o+=R(83,90,29,36,"welna")+R(184,90,29,36,"welna")
    else: o+=kolo(112,108,24)+kolo(184,108,24)+Pa("M100 88 q-6 -16 4 -26 q0 12 8 14 q4 8 -2 14Z","#e8590c",1,"#ff922b")+Pa("M186 88 q-6 -16 4 -26 q0 12 8 14 q4 8 -2 14Z","#e8590c",1,"#ff922b")
    return o
para("p-drewno-komin","Drewno przy kominie",kom(True),kom(False),"Odstęp wypełniony niepalną wełną.","Belka dotyka komina. Grozi pożarem.","Wymagany odstęp podają projekt i instrukcja komina. Zmierz go, zanim zakryje go zabudowa.")
# ---------- 13 pokrycie ----------
def memb(ok):
    o=P([(0,200),(296,40),(296,70),(0,230)],"drewno")
    if ok: o+=Ln(0,196,170,104,"#2f86c9",7)+Ln(130,116,296,26,"#74c0fc",7)
    else: o+=Ln(0,186,170,94,"#2f86c9",7)+Ln(130,126,296,36,"#74c0fc",7)+kolo(160,106,26)
    return o+krople([(240,20),(205,40)] if ok else [(230,40),(200,56),(150,140),(156,164)])
para("p-membrana-zaklad","Łączenie membrany na dachu",memb(True)+tx(70,60,"woda spływa"),memb(False)+tx(70,60,"woda wchodzi"),"Górny pas zachodzi na dolny, jak dachówki.","Dolny pas leży na górnym. Woda spływa pod folię.")
def okap(ok):
    o=P([(296,20),(80,150),(80,176),(296,46)],"drewno")+R(200,120,60,100,"mur")+Pa("M30 150 a22 22 0 0 0 44 0","#495057",7)
    if ok: o+=Pa("M296 12 L82 141 L56 150","#2f86c9",6)+krople([(56,156)])
    else: o+=Pa("M296 12 L150 100 L150 132","#2f86c9",6)+krople([(152,140),(160,160),(148,182)])+kolo(152,130,28)
    return o
para("p-okap","Koniec membrany przy rynnie",okap(True)+tx(50,206,"do rynny"),okap(False)+tx(90,206,"do środka"),"Membrana wyprowadza wodę na blachę i do rynny.","Membrana kończy się za krótko. Woda trafia w ocieplenie.")
def obr(ok):
    o=P([(0,196),(296,96),(296,220),(0,220)],"dach")+P([(110,0),(200,0),(200,128),(110,160)],"mur")
    if ok: o+=Pa("M110 90 H94 V166 L40 184","#adb5bd",9)+Pa("M200 62 H216 V122 L260 108","#adb5bd",9)+Ln(110,90,122,90,"#495057",7)+Ln(188,62,200,62,"#495057",7)
    else: o+=Pa("M106 162 q6 -10 10 -2","#fff",10)+Ln(100,166,116,156,"#fff",9)+Ln(196,130,214,122,"#fff",9)+krople([(104,140),(104,176),(206,100),(208,140)])+kolo(108,160,24)+kolo(206,124,22)
    return o
para("p-komin-obrobka","Uszczelnienie komina na dachu",obr(True),obr(False),"Blacha wywinięta na komin i wpuszczona w nacięcie.","Sam silikon na styku. Pęka po kilku latach i przecieka.")
def went(ok):
    o=P([(20,190),(148,60),(276,190),(276,206),(148,78),(20,206)],"dach")+P([(40,206),(148,98),(256,206)],"welna")
    if ok: o+=strz(16,214,60,168)+strz(66,162,132,96)+strz(280,214,236,168)+strz(230,162,164,96)+strz(148,56,148,16)
    else: o+=R(4,192,40,18,"#495057")+R(252,192,40,18,"#495057")+R(128,46,40,20,"#495057")+krople([(100,112),(130,90),(180,104),(210,140),(70,150)])
    return o
para("p-wentylacja-dachu","Powietrze pod pokryciem",went(True),went(False),"Wlot przy rynnie i wylot w kalenicy. Wilgoć ucieka.","Wloty i wylot zatkane. Pod pokryciem skrapla się woda.")
# ---------- 15 okna ----------
def okno(ok):
    o=R(120,120,90,100,"mur")+R(60,120,60,100,"styropian")
    o+=R(126,30,54,76,"#fff","#1d2327",2)+R(144,0,18,40,"#a5d8ff")
    o+=R(126,106,54,14,"#ffe066")
    if ok: o+=Pa("M122 92 V124","#e8590c",7)+Pa("M184 92 V122 H204","#2f86c9",7)
    else: o+=strz(30,112,122,112)+strz(184,112,262,112)+kolo(153,113,34)
    return o+tx(28,24,"dwór","start")+tx(284,24,"pokój","end")
para("p-montaz-okna","Uszczelnienie okna",okno(True),okno(False),"Pianka w środku, taśma od dworu i taśma od pokoju.","Sama pianka. Z czasem przepuszcza wiatr i wilgoć.","Taśma od pokoju zatrzymuje parę, a taśma od dworu zatrzymuje deszcz i wypuszcza wilgoć.")
def parap(ok):
    o=R(130,110,90,110,"mur")+R(70,110,60,110,"styropian")+R(150,10,44,96,"#fff","#1d2327",2)
    if ok: o+=P([(150,96),(48,120),(48,134),(56,134),(56,126),(150,103)],"#868e96")+krople([(48,142),(46,166)])
    else: o+=P([(150,112),(66,98),(66,105),(150,119)],"#868e96")+krople([(140,92),(128,90),(146,126),(140,150)])+kolo(146,108,24)
    return o
para("p-parapet","Parapet zewnętrzny",parap(True),parap(False),"Pochylony na zewnątrz i wysunięty przed ścianę.","Pochylony do okna i za krótki. Woda moczy ścianę.")
# ---------- 16-18 instalacje ----------
def przew(ok):
    o=R(0,0,296,220,"#f3efe6")+R(200,70,70,150,"#c98d52","#5a3a1a",2)
    g=R(40,150,26,26,"#fff","#1d2327",2)+Ci(53,163,6,"#adb5bd")+R(160,110,24,24,"#fff","#1d2327",2)
    p=Pa("M0 26 H172 V110 M53 26 V150","#e03131",5) if ok else Pa("M0 26 L53 150 L172 122 M60 26 L172 110","#e03131",5)+Ci(100,56,9,"#495057")+Ln(100,56,118,38,"#495057",5)+kolo(100,56,26)
    return o+p+g
para("p-przewody","Kable w ścianie",przew(True),przew(False),"Biegną pionowo i poziomo. Łatwo zgadnąć, gdzie są.","Biegną na skos. Wiercenie pod półkę trafia w kabel.")
def bruz(ok):
    o=mur(20,10,256,200,64,30,32)
    return o+(R(140,10,14,200,"#495057")+R(128,150,38,38,"#495057") if ok else R(20,104,256,22,"#495057")+rysa("M60 104 l-6 -30")+rysa("M200 126 l8 34")+strz(148,20,148,96,"#e03131",5))
para("p-bruzdy","Wycinanie rowków w ścianie nośnej",bruz(True),bruz(False),"Wąski rowek pionowy, płytki i zgodny z projektem.","Długi i głęboki rowek poziomy. Osłabia całą ścianę.","Rowek poziomy w ścianie nośnej zawsze najpierw uzgodnij z kierownikiem.")
def kanal(ok):
    o=R(0,150,296,70,"piasek")+R(0,134,296,16,"beton")+R(40,60,14,80,"#f08c00")+R(28,40,40,22,"#fff","#1d2327",2)
    if ok: o+=Pa("M47 140 V156 L296 192","#f08c00",16)+Pa("M70 160 L280 190","#1971c2",5)+strz(230,183,284,190)
    else: o+=Pa("M47 140 V160 L130 186 L210 168 L296 194","#f08c00",16)+Pa("M90 176 Q130 190 172 178","#5c3d1e",8)+kolo(130,184,26)
    return o
para("p-spadek-rury","Spadek kanalizacji",kanal(True),kanal(False),"Równy spadek w stronę wyjścia z domu.","Rura ma dołek. Zbierają się w nim osady i powstaje zator.","Dla rury 110 mm w domu spadek to zwykle ok. 2%, czyli 2 cm na metr. Ustala go projekt.")
def izol(ok):
    o=R(0,0,296,220,"mur")+R(0,60,296,100,"#e9ecef")
    for y,c in((88,"#e03131"),(132,"#1971c2")):
        o+=(R(0,y-19,296,38,"#868e96") if ok else "")+R(0,y-9,296,18,c)
    return o+("" if ok else krople([(60,146),(120,146),(190,146),(240,146)])+strz(150,82,150,40,"#e03131",5))
para("p-otulina-rur","Rury z wodą w ścianie",izol(True),izol(False),"Każda rura w miękkiej otulinie.","Gołe rury. Ciepła stygnie, na zimnej skrapla się woda.")
def wen(ok):
    o=R(0,0,296,24,"beton")
    if ok: o+=R(10,70,276,60,"#dee2e6","#495057",2)+"".join(Ln(x,70,x,130,"#adb5bd",2) for x in range(26,286,14))+"".join(R(x,24,8,46,"#495057") for x in(50,146,242))+strz(40,100,250,100)
    else: o+=Pa("M10 70 Q60 60 90 110 Q100 128 110 112 Q124 90 150 118 Q190 160 230 84 L286 74 V128 L246 136 Q200 210 146 164 Q124 140 112 132 Q100 136 80 134 Q50 116 10 126Z","#495057",2,"#dee2e6")+R(224,24,8,60,"#495057")+kolo(108,122,24)+strz(24,100,70,112)
    return o
para("p-kanal-wentylacja","Miękki kanał wentylacyjny",wen(True),wen(False),"Napięty, krótki i dobrze podwieszony.","Zgnieciony i powyginany. Szumi i słabo wieje.")
def kzim(ok):
    o=R(0,170,296,50,"welna")+(R(40,60,216,100,"welna") if ok else "")+R(60,84,176,52,"#dee2e6","#495057",2)+strz(80,110,220,110,"#e8590c",5)
    return o+("" if ok else krople([(80,138),(120,138),(160,138),(200,138)])+kolo(160,142,24))+tx(148,36,"zimny strych")
para("p-kanal-zimno","Kanał w nieogrzewanym miejscu",kzim(True),kzim(False),"Kanał owinięty grubą warstwą ocieplenia.","Goły kanał. Para skrapla się w środku i cieknie z sufitu.")
# ---------- 20-21 podłoga ----------
def brzeg(ok):
    o=R(0,0,70,220,"mur")+R(70,150,226,40,"styropian")+R(70,190,226,30,"beton")+R(70,96,226,54,"wylewka")+"".join(Ci(x,134,8,"#fff","#d23b2f",4) for x in(120,170,220,270))
    return o+(R(70,70,14,80,"#4dabf7") if ok else rysa("M190 96 l6 18 l-8 14 l6 20")+rysa("M70 110 l-20 -10")+kolo(72,120,26))
para("p-tasma-brzegowa","Wylewka przy ścianie",brzeg(True),brzeg(False),"Miękka taśma na całym obwodzie. Podłoga ma gdzie się rozszerzyć.","Wylewka dotyka ściany. Pęka i przenosi hałas kroków.")
def styr(ok):
    o=R(0,180,296,40,"beton")+R(0,60,296,40,"wylewka")
    if ok: o+=R(0,140,120,40,"styropian")+R(120,140,46,40,"piasek")+R(166,140,130,40,"styropian")+Ci(143,160,13,"#f08c00")+"".join(R(x,100,99,40,"styropian") for x in(-30,69,168,267))
    else: o+=Ci(143,166,13,"#f08c00")+R(0,130,128,40,"styropian","#3b444a",1,'transform="rotate(-6 60 150)"')+R(158,130,140,40,"styropian","#3b444a",1,'transform="rotate(6 226 150)"')+rysa("M146 60 l5 16 l-7 10 l5 14")+kolo(143,140,34)
    return o
para("p-styropian-podloga","Ocieplenie podłogi i rury",styr(True),styr(False),"Rura w dolnej warstwie, puste miejsca wypełnione, druga warstwa równa.","Płyta leży na rurze i się kołysze. Wylewka nad nią pęka.")
def dyl(ok):
    o=R(0,0,296,220,"wylewka")+R(128,0,40,76,"mur")+R(128,144,40,76,"mur")
    return o+(Ln(148,76,148,144,"#1971c2",8) if ok else rysa("M140 76 l20 18 l-26 18 l22 14 l-10 18")+rysa("M168 100 l40 16 l30 -10 l50 20"))+tx(60,36,"pokój A")+tx(236,36,"pokój B")
para("p-dylatacja","Przerwa w wylewce w drzwiach (z góry)",dyl(True),dyl(False),"W progu jest przerwa z elastyczną wkładką.","Brak przerwy. Wylewka pęka tam, gdzie sama chce.","Układ przerw ustala projekt lub wykonawca wylewki, razem z pętlami ogrzewania.")
def wilg(ok):
    o=R(0,140,296,80,"wylewka")
    if ok: o+="".join(R(74*i,118,74,20,"panel","#7a4d1f",2) for i in range(4))+R(92,30,112,66,"#fff","#1d2327",2)+tx(148,58,"pomiar CM",c="m")+Pa("M128 74 l12 12 l24 -22",G,6)
    else: o+=Pa("M0 138 V118 H50 Q100 60 150 118 Q210 64 250 118 H296 V138 H250 Q210 86 150 138 Q100 82 50 138Z","#7a4d1f",2,COL["panel"])+"".join(strz(x,190,x,146) for x in(60,110,190,240))
    return o
para("p-wilgoc-wylewki","Podłoga na wylewce",wilg(True),wilg(False),"Najpierw pomiar wilgotności, potem podłoga.","Podłoga na mokrej wylewce. Wybrzusza się i odkleja.","Dotknięcie ręką nie wystarcza: wierzch schnie szybciej niż środek.")
# ---------- 22 elewacja ----------
def klej(ok):
    o=R(28,16,240,188,"#fbd3dc","#c26a80",2)
    if ok: o+=Pa("M48 36 H248 V184 H48 Z","#868e96",20)+"".join(Ci(x,110,18,"#868e96","#868e96") for x in(100,148,196))
    else: o+="".join(Ci(x,y,16,"#868e96","#868e96") for x,y in((70,60),(226,60),(148,110),(70,160),(226,160)))
    return o
para("p-klej-styropian","Klej na płycie styropianu",klej(True),klej(False),"Ramka na brzegu i placki w środku.","Same placki. Powietrze krąży za płytą, a rogi odstają.","Klej powinien trzymać co najmniej ok. 40% płyty. Poproś ekipę o oderwanie jednej świeżej płyty.")
para("p-uklad-styropianu","Układ płyt na elewacji",mur(20,20,256,180,96,45,48,"#fbd3dc","#c26a80"),mur(20,20,256,180,96,45,0,"#fbd3dc","#c26a80")+kolo(116,110,22)+rysa("M116 20 V200"),"Płyty mijają się w każdym rzędzie.","Styki tworzą krzyże. Tu pęka tynk.")
def okst(ok):
    o=R(10,10,276,200,"#fbd3dc","#c26a80",2)
    if ok: o+=Ln(10,60,286,60,"#c26a80",2)+Ln(10,160,286,160,"#c26a80",2)+Ln(148,10,148,60,"#c26a80",2)+Ln(148,160,148,210,"#c26a80",2)+R(92,82,112,60,"#eaf6fd","#1d2327",2)+"".join(f'<rect x="{x-20}" y="{y-9}" width="40" height="18" fill="#74c0fc" stroke="#1971c2" stroke-width="2" transform="rotate({r} {x} {y})"/>' for x,y,r in((84,74,-45),(212,74,45),(84,150,45),(212,150,-45)))
    else: o+=Ln(92,10,92,210,"#c26a80",2)+Ln(204,10,204,210,"#c26a80",2)+Ln(10,82,286,82,"#c26a80",2)+Ln(10,142,286,142,"#c26a80",2)+R(92,82,112,60,"#eaf6fd","#1d2327",2)+rysa("M92 82 l-24 -28 l-6 -20")+rysa("M204 82 l24 -28 l8 -20")+rysa("M92 142 l-26 30")+rysa("M204 142 l26 30")
    return o+tx(148,118,"okno")
para("p-okno-elewacja","Styropian i siatka przy oknie",okst(True),okst(False),"Płyty wycięte w kształt L, a w rogach ukośne paski siatki.","Styki płyt wychodzą z rogów okna. Tynk pęka na skos.")
def siat(ok):
    o=R(0,0,150,220,"styropian")+R(150,0,60,220,"#ced4da")+R(210,0,34,220,"#f3efe6")
    x=184 if ok else 153
    return o+Pa(f"M{x} 0 V220","#1971c2",6,"none",'stroke-dasharray="10 6"')+("" if ok else kolo(153,110,28))+tx(180,30,"klej")+tx(254,120,"tynk","start")
para("p-siatka","Siatka w warstwie kleju",siat(True),siat(False),"Siatka zatopiona w kleju, bliżej wierzchu.","Siatka leży na styropianie. Niczego nie wzmacnia.","Pasy siatki powinny zachodzić na siebie ok. 10 cm.")
def szcz(ok):
    o=R(0,110,296,110,"bloczek")+R(0,30,134,80,"styropian")+R(162,30,134,80,"styropian")
    return o+(R(134,30,28,80,"#fff3bf") if ok else R(134,30,28,80,"#868e96")+strz(148,150,148,14,"#e03131",6))
para("p-szczelina-styropian","Szczelina między płytami",szcz(True),szcz(False),"Wypełniona paskiem styropianu lub pianką.","Zapchana klejem. Klej przewodzi ciepło i widać go na elewacji.")
# ---------- 23 poddasze ----------
def weln(ok):
    o=R(0,30,296,14,"dach")+"".join(R(x,44,26,120,"drewno") for x in(20,135,250))
    if ok: o+=R(46,44,89,120,"welna")+R(161,44,89,120,"welna")+R(0,164,296,30,"welna")
    else: o+=Pa("M50 50 Q90 60 118 48 V150 Q80 130 50 156Z","#c9a21b",1,F("welna"))+Pa("M175 60 Q210 48 246 80 V160 Q200 150 180 158Z","#c9a21b",1,F("welna"))+strz(126,170,126,52,"#e03131",5)+strz(168,170,168,52,"#e03131",5)
    return o+Ln(0,196,296,196,"#2f86c9",5)
para("p-welna","Wełna między krokwiami",weln(True),weln(False),"Wypełnia całe pole, a druga warstwa zakrywa krokwie.","Szczeliny przy drewnie. Tędy ucieka ciepło.","Wełnę docina się o ok. 1–2 cm szerzej niż pole, żeby sama się trzymała.")
def paro(ok):
    o=R(0,0,80,220,"mur")+P([(80,40),(296,0),(296,60),(80,100)],"welna")
    if ok: o+=Pa("M296 66 L92 104 V140","#2f86c9",6)+R(80,116,12,34,"#2c9c6a")
    else: o+=Pa("M296 66 L120 98 Q100 104 104 128 Q110 140 98 152","#2f86c9",6)+strz(130,180,92,80,"#e8590c",5)+krople([(110,72),(140,66),(176,60)])+kolo(94,116,24)
    return o
para("p-paroizolacja-sciana","Folia paroizolacyjna przy ścianie",paro(True)+tx(200,150,"szczelnie"),paro(False)+tx(210,150,"para z pokoju"),"Folia przyklejona do muru masą i dociśnięta.","Folia wisi luźno. Para wchodzi w wełnę i zostaje w niej woda.")
def gk(ok):
    o="" 
    if ok: o+=R(10,10,110,130,"#fff","#868e96",3)+R(10,140,110,70,"#fff","#868e96",3)+R(120,10,100,70,"#fff","#868e96",3)+R(120,80,100,130,"#fff","#868e96",3)+R(220,10,66,130,"#fff","#868e96",3)+R(220,140,66,70,"#fff","#868e96",3)
    else: o+="".join(R(x,y,w,100,"#fff","#868e96",3) for x,w in((10,110),(120,100),(220,66)) for y in(10,110))+kolo(120,110)+kolo(220,110)+rysa("M120 10 V210")
    return o
para("p-plyty-gk","Układ płyt gipsowych",gk(True),gk(False),"Styki poprzeczne się mijają.","Cztery rogi w jednym punkcie. Tu pojawi się rysa.")
# ---------- 24 pompa ----------
def pompa(ok):
    o=R(0,180,296,40,"ziel")
    u=lambda x,y: R(x,y,110,84,"#f1f3f5","#1d2327",2)+Ci(x+46,y+42,32,"#dee2e6","#495057",2)+Ln(x+20,y+42,x+72,y+42,"#495057",3)+Ln(x+46,y+16,x+46,y+68,"#495057",3)
    if ok: o+=R(0,0,40,180,"mur")+R(76,172,130,14,"beton")+R(90,152,12,20,"#495057")+R(170,152,12,20,"#495057")+u(80,68)+strz(200,110,276,110)+R(120,186,22,34,"zwir")+krople([(130,158)])
    else: o+=R(0,0,60,180,"mur")+R(180,20,50,160,"mur")+R(0,0,230,20,"mur")+u(66,96)+Pa("M176 130 Q172 60 120 50 Q70 50 66 90","#1971c2",5)+kolo(120,56,28)+Pa("M66 180 q20 -12 40 0 q30 -10 70 0Z","#74c0fc",2,"#d0ebff")
    return o
para("p-pompa-miejsce","Miejsce na pompę ciepła",pompa(True),pompa(False),"Stoi na nóżkach, ma wolny wylot powietrza i odpływ wody.","Stoi we wnęce. Wciąga własne zimne powietrze, a woda zamarza.")
# ---------- 25 łazienka ----------
def hyd(ok):
    o=R(0,0,60,220,"mur")+R(60,150,236,70,"wylewka")
    o+=Pa("M64 0 V146 H296","#74c0fc",8)
    if ok: o+=Pa("M64 96 V146 H116","#1971c2",14)
    else: o+=rysa("M58 146 l-14 16 M62 150 l-8 26")+krople([(50,160),(40,182),(66,170)])+kolo(64,146,24)
    return o+R(70,136,226,8,"plytka")+R(68,0,8,136,"plytka")
para("p-hydroizolacja-lazienka","Narożnik pod prysznicem",hyd(True),hyd(False),"W narożniku pod płytkami jest zatopiona elastyczna taśma.","Sama masa bez taśmy. Pęka w rogu i woda wchodzi w ścianę.","Same płytki i fuga nie są wodoszczelne. Zrób zdjęcie, zanim zakryją je płytki.")
def spad(ok):
    a=P([(20,110),(200,140),(200,220),(20,220)] if ok else [(20,140),(200,116),(200,220),(20,220)],"wylewka")+P([(200,140),(230,140),(230,220),(200,220)] if ok else [(200,116),(230,116),(230,220),(200,220)],"#495057")+P([(230,140),(296,130),(296,220),(230,220)] if ok else [(230,116),(296,120),(296,220),(230,220)],"wylewka")
    return a+R(0,0,20,220,"mur")+(strz(50,104,180,126) if ok else P([(20,122),(140,122),(20,138)],"#4dabf7")+strz(180,104,50,122))+Pa("M100 10 H150 V34 M130 34 H170","#868e96",6)+krople([(136,46),(150,50),(164,46)])
para("p-spadek-prysznic","Podłoga pod prysznicem",spad(True),spad(False),"Cała podłoga opada do odpływu.","Woda ucieka od odpływu i stoi przy ścianie.","Zwykle wystarcza 1,5–2%. Wylej wiadro wody przed ułożeniem płytek i po nim.")
def plyt(ok):
    o=R(0,140,296,80,"wylewka")
    if ok: o+=R(10,122,276,18,"#adb5bd")+"".join(R(10+93*i,104,90,18,"plytka","#3b444a",2) for i in range(3))
    else: o+="".join(Pa(f"M{x} 140 q16 -22 32 0Z","#868e96",1,"#adb5bd") for x in(20,64,112,158,206,250))+"".join(R(10+93*i,108,90,18,"plytka","#3b444a",2) for i in range(3))+rysa("M150 108 l5 8 l-5 10")+strz(150,40,150,100,"#495057",5)+tx(150,30,"nacisk")
    return o
para("p-klej-plytki","Klej pod płytkami",plyt(True),plyt(False),"Klej wypełnia całą przestrzeń.","Placki kleju. Płytka brzmi głucho i pęka pod naciskiem.","Opukaj płytki po związaniu kleju. Głuchy dźwięk oznacza pustkę.")
def syl(ok):
    o=R(0,0,60,220,"mur")+R(60,150,236,70,"wylewka")+R(60,0,14,136,"plytka")+R(82,138,214,12,"plytka")
    return o+(Pa("M74 128 Q78 138 88 138 L82 150 H62 V136Z","#1971c2",1,"#74c0fc") if ok else R(60,136,22,14,"#868e96")+rysa("M62 140 l8 6 l6 -5 l6 6")+kolo(72,142,24))
para("p-silikon","Styk ściany z podłogą",syl(True),syl(False),"Elastyczny silikon. Przyjmuje ruch ściany i podłogi.","Twarda fuga. Pęka po pierwszej zimie.","Silikon się zużywa. Sprawdzaj go co roku.")
# ---------- 26-28 ----------
def panele(ok):
    o=R(0,0,60,220,"mur")+R(60,170,236,50,"wylewka")+R(60,162,236,8,"#b2f2bb")
    if ok: o+=R(82,138,214,24,"panel","#7a4d1f",2)+Ln(190,138,190,162,"#7a4d1f",2)+R(60,86,28,52,"#fff","#868e96",2)
    else: o+=Pa("M60 138 H120 Q178 70 236 138 H296 V162 H236 Q178 96 120 162 H60Z","#7a4d1f",2,COL["panel"])+kolo(64,150,24)
    return o
para("p-podloga-szczelina","Podłoga drewniana przy ścianie",panele(True),panele(False),"Zostaje szczelina, którą zakrywa listwa.","Brak szczeliny. Drewno pęcznieje i się wybrzusza.","Zwykle 8–15 mm. Dokładną wartość podaje producent podłogi.")
def drz(ok):
    o=R(0,0,296,220,"#f3efe6")+R(96,14,104,190 if not ok else 176,"#c98d52","#5a3a1a",3)+Ci(184,110,6,"#ffd43b")+R(0,204,296,16,"panel")
    return o+(strz(40,197,120,197)+strz(150,197,256,197) if ok else strz(24,190,86,190)+kolo(148,204,26))
para("p-drzwi-podciecie","Drzwi i wentylacja",drz(True),drz(False),"Szczelina pod drzwiami przepuszcza powietrze do łazienki.","Drzwi bez szczeliny. Wentylacja nie działa, lustro paruje.","Przyjmuje się co najmniej 220 cm² otworów, czyli szczelinę ok. 2,5–3 cm pod całymi drzwiami albo kratkę.")
def teren(ok):
    o=R(196,20,100,162,"mur")+R(180,20,16,162,"styropian")
    if ok: o+=P([(0,190),(180,150),(296,150),(296,220),(0,220)],"ziel")+strz(160,140,40,168)
    else: o+=P([(0,140),(180,176),(296,176),(296,220),(0,220)],"ziel")+P([(110,162),(180,150),(180,176)],"#4dabf7")+strz(30,130,130,150)+krople([(186,150)])+kolo(182,160,28)
    return o
para("p-spadek-terenu","Teren przy domu",teren(True),teren(False),"Grunt opada od ściany. Deszcz odpływa.","Grunt opada do ściany. Woda stoi przy fundamencie.","Wystarczy ok. 2% spadku na pierwszych dwóch metrach.")
def kost(ok):
    o=R(0,190,296,30,"grunt")
    if ok: o+=R(34,110,262,80,"zwir")+R(34,92,262,18,"piasek")+"".join(R(34+44*i,62,42,30,"#adb5bd","#495057",2) for i in range(6))+R(8,56,26,110,"beton")+R(0,150,60,40,"beton")
    else: o+=R(0,150,296,40,"grunt")+Pa("M0 120 Q90 120 130 142 Q170 150 296 120 V150 H0Z","#bf9f52",1,F("piasek"))+"".join(R(x,y,42,30,"#adb5bd","#495057",2,f'transform="rotate({r} {x+21} {y+15})"') for x,y,r in((-10,90,-8),(40,92,4),(86,104,14),(132,114,0),(180,104,-12),(228,92,-5)))+krople([(140,96),(156,98)])
    return o
para("p-kostka","Co jest pod kostką",kost(True),kost(False),"Gruba warstwa ubitego kruszywa, podsypka i krawężnik w betonie.","Kostka na piasku i ziemi. Po zimie robią się koleiny.","Grubość podbudowy zależy od gruntu i od tego, czy wjeżdża samochód.")
def prog(ok):
    o=R(180,140,116,80,"beton")+R(190,0,40,120,"#a5d8ff")+R(184,116,52,24,"#fff","#1d2327",2)
    if ok: o+=R(0,166,140,14,"#c98d52")+R(0,180,140,40,"zwir")+R(140,160,40,30,"#495057")+R(140,190,40,30,"zwir")+strz(40,156,130,158)+krople([(150,144),(166,142)])
    else: o+=R(0,112,180,14,"#c98d52")+R(0,126,180,94,"zwir")+P([(0,100),(180,100),(180,112),(0,112)],"#4dabf7")+krople([(210,140),(240,132)])+strz(130,90,240,128)+kolo(186,112,24)
    return o
para("p-prog-tarasu","Próg wyjścia na taras",prog(True),prog(False),"Taras jest niżej albo przed progiem leży odwodnienie.","Taras równo z ramą. Ulewa i topniejący śnieg wchodzą do domu.")
if __name__=="__main__":
    print(len(NAZ))
