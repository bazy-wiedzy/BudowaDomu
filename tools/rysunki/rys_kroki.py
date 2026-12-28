from rys_jak import *
from rys_nowe2 import box
import textwrap
def kroki(naz,tyt,pan,uw=""):
    """pan: [(rysunek w układzie 300x180, podpis)] — sześć kadrów, duże napisy"""
    b="";y=60
    for i in range(0,len(pan),2):
        ile=1
        for j,(g,op) in enumerate(pan[i:i+2]):
            x=8+j*316;k=i+j+1;l=textwrap.wrap(op,31);ile=max(ile,len(l))
            b+=f'<svg x="{x}" y="{y}" width="308" height="184" viewBox="0 0 308 184"><rect width="308" height="184" fill="#eef4fa"/>{g}</svg>'
            b+=f'<rect x="{x}" y="{y}" width="308" height="184" fill="none" stroke="#adb5bd" stroke-width="2" rx="4"/><circle cx="{x+22}" cy="{y+22}" r="16" fill="#1864ab"/><text x="{x+22}" y="{y+29}" text-anchor="middle" style="fill:#fff;font-size:20px;font-weight:bold">{k}</text>'
            for q,s in enumerate(l): b+=f'<text x="{x+2}" y="{y+206+q*22}" style="font-size:18.5px">{esc(s)}</text>'
        y+=184+ile*22+24
    if uw:
        for s in textwrap.wrap(uw,62): b+=f'<text x="12" y="{y+12}" style="font-size:18px;font-weight:bold">{esc(s)}</text>';y+=24
    zapisz(naz,tyt,b,y+8,tyt+". "+" ".join(f"{i+1}. {o}" for i,(g,o) in enumerate(pan)))
CZ="#c92a2a";ZI="#2b8a3e";NB="#1971c2"
# ---- montaż okna (przekrój przez dół okna: dwór z lewej)
mur=R(120,110,90,74,"mur")
nap=T(48,30,"dwór","m b")+T(296,30,"pokój","m b","end")
def rama(x=140): return R(x,58,46,44,"#fff","#1d2327",2.5)+R(x+15,0,16,58,"#a5d8ff","#1864ab",1.5)
kli=R(148,102,30,8,"#e67700","#1d2327",1);pia=R(142,102,42,8,"#ffd43b","#1d2327",1)
tz=Pa("M140 66 H134 V118 H120","#e8590c",6);tw=Pa("M186 66 H192 V118 H208",NB,6)
kroki("k-okno","Montaż okna krok po kroku",[
 (nap+mur+R(116,102,98,8,"#adb5bd","none",0)+strz(250,70,206,100,ZI)+T(230,60,"równo i czysto","o b","middle"),"Wyrównaj i odkurz otwór. Taśma nie przyklei się do pyłu."),
 (nap+mur+rama()+kli+Ln(214,40,214,102,CZ,3)+T(222,76,"pion","o b"),"Ustaw ramę na klinach. Sprawdź poziom i pion."),
 (nap+mur+rama()+kli+Ln(163,80,163,150,"#495057",5)+Ci(163,80,7,"#868e96"),"Przykręć ramę kotwami. Sama pianka jej nie trzyma."),
 (nap+mur+rama()+pia+T(222,110,"pianka","o b"),"Wypełnij szczelinę pianką na całej głębokości."),
 (nap+mur+rama()+pia+tz+tw+T(112,96,"taśma","o b","end")+T(204,96,"taśma","o b"),"Od pokoju taśma szczelna, od dworu taśma, która wypuszcza parę."),
 (nap+mur+rama()+pia+tz+tw+R(66,84,54,100,"styropian")+P([(142,84),(50,74),(50,82),(142,92)],"#495057")+R(192,110,60,8,"#fff","#1d2327",1.5),"Ocieplenie zachodzi na ramę. Potem parapety i regulacja."),
],"Bądź na budowie przy kroku 5. Później taśm już nie zobaczysz.")
# ---- łazienka
def naro(s=""): return R(0,0,40,184,"mur")+R(40,140,268,44,"wylewka")+s
gr=Ln(43,0,43,138,"#74c0fc",5)+Ln(42,137,308,137,"#74c0fc",5)
ts=Pa("M46 92 V134 H92","#e8590c",8)
h1=Ln(48,0,48,132,NB,7)+Ln(46,132,308,132,NB,7)
od=R(210,128,34,56,"#495057")+R(204,124,46,8,"#868e96")
kroki("k-lazienka","Łazienka: co jest pod płytkami",[
 (naro(od)+T(150,70,"sucho i równo","o b","middle")+strz(150,82,150,128,ZI),"Podłoże suche, równe, ze spadkiem do odpływu."),
 (naro(gr+od)+T(150,80,"grunt","o b","middle"),"Odkurz i zagruntuj ściany oraz podłogę."),
 (naro(gr+ts+od+Pa("M196 126 H258","#e8590c",8))+T(150,80,"taśmy i kołnierz","o b","middle"),"Wklej taśmy w narożniki i kołnierz przy odpływie."),
 (naro(h1+ts+od+Pa("M196 124 H258","#e8590c",6))+T(160,80,"dwie warstwy","o b","middle"),"Pomaluj izolacją dwa razy. Druga warstwa po wyschnięciu pierwszej."),
 (naro(h1+od)+R(46,100,262,28,"#74c0fc","none",0,'opacity=".6"')+T(160,80,"24 godziny","o b","middle")+T(160,121,"woda","o b","middle"),"Zatkaj odpływ i zalej podłogę na dobę. Szukaj przecieków."),
 (naro(h1+od)+"".join(R(52,y,10,42,"plytka") for y in(0,44,88))+"".join(R(x,116,44,12,"plytka") for x in(64,110,156))+R(252,116,50,12,"plytka")+Ci(58,128,6,"#2c9c6a"),"Dopiero teraz płytki. W narożniku silikon, a nie fuga."),
],"Zrób zdjęcia kroków 3 i 4. To one chronią dom przed wodą.")
# ---- rekuperacja
def dom(s): return Pa("M20 74 L154 8 L288 74Z","#7a2e12",2,"#e9b59f")+R(36,74,236,104,"#fff","#495057",3)+Ln(36,124,272,124,"#495057",3)+Ln(154,74,154,178,"#495057",2)+s
cen=R(128,40,52,30,"#ffd43b","#1d2327",2)+T(154,61,"R","o b","middle")
kn=Pa("M132 70 V84 H96 M132 84 V134 H96",NB,5);kw=Pa("M176 70 V84 H212 M176 84 V134 H212",CZ,5)
za=Ci(96,84,6,"#2b8a3e")+Ci(96,134,6,"#2b8a3e")+Ci(212,84,6,"#2b8a3e")+Ci(212,134,6,"#2b8a3e")
zc=Ln(128,50,60,50,NB,5)+Ln(180,50,248,50,CZ,5)
kroki("k-rekuperacja","Rekuperacja krok po kroku",[
 (dom(T(95,104,"60 m³","o b","middle")+T(213,104,"50 m³","o b","middle")+T(95,156,"60 m³","o b","middle")+T(213,156,"70 m³","o b","middle")),"Projekt podaje ilość powietrza dla każdego pokoju."),
 (dom(R(126,120,12,8,"#fff","none",0)+R(170,120,12,8,"#fff","none",0)+Ci(132,124,11,"none",CZ,3)+Ci(176,124,11,"none",CZ,3)),"Zostaw otwory w stropie i ścianach, zanim zwiąże beton."),
 (dom(kn+kw),"Ułóż kanały: krótkie, napięte, bez zgnieceń."),
 (dom(kn+kw+za),"Zaślep końce. Pył z tynków i gładzi nie może wejść."),
 (dom(cen+kn+kw+zc),"Zawieś centralę, podłącz czerpnię, wyrzutnię i odpływ skroplin."),
 (dom(cen+kn+kw+zc+strz(96,84,70,100,NB)+strz(96,134,70,156,NB)+strz(236,104,212,86,CZ)+strz(236,160,212,138,CZ)),"Po sprzątaniu: kratki, filtry i pomiar w każdym pokoju."),
],"Niebieski: świeże powietrze. Czerwony: zużyte. Poproś o protokół z kroku 6.")
# ---- elewacja (widok ściany z boku + z przodu)
def pas(s): return R(0,0,308,184,"#fff","none",0)+s
wal=R(0,0,308,184,"mur")
def ply(n=99):
    o="";k=0
    for r in range(4):
        x=-50 if r%2 else 0
        while x<308 and k<n:
            y=138-46*r; o+=R(x,y,100,46,"styropian","#868e96",2);k+=1;x+=100
    return o
okn=R(174,30,84,76,"#a5d8ff","#fff",6)+R(174,30,84,76,"none","#1d2327",2)
kroki("k-elewacja","Ocieplenie ściany krok po kroku",[
 (wal+okn+R(0,166,308,18,"#495057","none",0)+T(80,90,"czysto","t","middle",'stroke="#fff" stroke-width="5" paint-order="stroke"'),"Sprawdź ścianę: czysta, sucha i równa."),
 (wal+ply(7)+okn,"Klej płyty od dołu, z przesunięciem. Bez kleju w szczelinach."),
 (wal+ply()+okn+"".join(Ci(x,y,7,"#fff","#495057",2) for y in(24,70,116,162) for x in(24,76,126,288)),"Po związaniu kleju przykręć kołki według projektu."),
 (R(0,0,308,184,"#ced4da","none",0)+"".join(Ln(x,0,x,184,"#fff",1.5) for x in range(8,308,12))+"".join(Ln(0,y,308,y,"#fff",1.5) for y in range(8,184,12))+okn+"".join(f'<rect x="{x-22}" y="{y-10}" width="44" height="20" fill="#f08c00" opacity=".85" transform="rotate({a} {x} {y})"/>' for x,y,a in((168,24,-45),(264,24,45),(168,112,45),(264,112,-45))),"Zatop siatkę w kleju. Przy rogach okien ukośne łatki."),
 (R(0,0,308,184,"#e9ecef","none",0)+okn+T(84,90,"grunt","t","middle"),"Zagruntuj, gdy klej wyschnie."),
 (R(0,0,308,184,"#fff3bf","none",0)+"".join(Ci((i*37)%308,(i*53)%184,1.6,"#e0c068","none",0) for i in range(150))+okn+R(166,106,100,9,"#495057"),"Nałóż tynk na całą ścianę bez przerwy. Na koniec obróbki."),
],"Najważniejszy odbiór: po kroku 3, zanim siatka zakryje szczeliny.")
# ---- podłoga z ogrzewaniem
def pod(n):
    o=R(0,0,30,184,"mur")+R(30,150,278,34,"beton")
    if n>1: o+=R(30,104,278,46,"styropian")+R(30,40,8,110,"#4dabf7","none",0)
    if n>2: o+=Ln(38,102,308,102,"#1864ab",4)+Ln(40,102,40,50,"#1864ab",3)
    if n>3: o+="".join(Ci(x,92,9,"#fff",CZ,4) for x in range(64,308,46))
    if n==5: o+=Ci(230,44,28,"#fff","#1d2327",3)+Ln(230,44,246,28,CZ,4)+Ln(230,72,230,84,"#1d2327",4)
    if n>5: o+=R(40,56,268,46,"wylewka")+"".join(Ci(x,92,9,"#fff",CZ,4) for x in range(64,308,46))
    return o
kroki("k-podloga","Ciepła podłoga krok po kroku",[
 (pod(1)+T(170,100,"odkurz","o b","middle"),"Sprawdź poziom i odkurz podłoże."),
 (pod(2)+T(170,80,"taśma i styropian","o b","middle")+strz(94,92,44,72,NB),"Taśma przy ścianach, styropian w dwóch warstwach na mijankę."),
 (pod(3)+T(170,80,"folia","o b","middle"),"Folia z zakładami, wywinięta na ściany."),
 (pod(4)+T(170,60,"rury","o b","middle"),"Rozłóż rury według planu. Przy oknach gęściej."),
 (pod(5)+T(110,50,"ciśnienie","o b","middle"),"Napełnij i zostaw pod ciśnieniem. Zrób zdjęcia z miarką."),
 (pod(6),"Wylej wylewkę. Manometr nadal pokazuje ciśnienie."),
],"Grzanie włączaj dopiero według protokołu od producenta wylewki.")
# ---- poddasze
def pd(n):
    kr="".join(R(x,40,22,64,"drewno") for x in(20,132,244)); o=Ln(0,36,308,36,"#495057",5)+kr
    if n>1: o+=R(42,42,90,62,"welna")+R(154,42,90,62,"welna")+R(266,42,42,62,"welna")+R(0,42,20,62,"welna")
    if n>2: o+=R(0,106,308,26,"welna")+"".join(R(x,106,8,26,"#adb5bd","#495057",1) for x in(70,230))
    if n>3: o+=Ln(0,136,308,136,NB,5)
    if n==5: o+=R(120,130,60,12,"#e8590c")+Ci(236,136,12,"#fff","#1d2327",3)+R(224,130,24,12,"#e8590c","none",0)+strz(150,176,150,146,ZI)
    if n>5: o+=R(0,142,308,14,"#fff","#1d2327",2)
    return o
kroki("k-poddasze","Poddasze: od krokwi do płyty",[
 (pd(1)+T(154,150,"poniżej 18% wilgoci","o b","middle"),"Zmierz wilgotność drewna. Mokrego nie zakrywaj."),
 (pd(2)+T(154,140,"wełna między krokwie","o b","middle"),"Włóż wełnę lekko na wcisk, bez szczelin."),
 (pd(3)+T(154,166,"druga warstwa","o b","middle"),"Zamontuj stelaż i drugą warstwę pod krokwiami."),
 (pd(4)+T(154,170,"folia od pokoju","o b","middle"),"Rozłóż folię od strony pokoju, z zakładami."),
 (pd(5),"Zaklej zakłady, kable i styki ze ścianą. Zrób próbę szczelności."),
 (pd(6)+T(154,178,"pokój","o b","middle"),"Dopiero teraz przykręć płyty."),
],"Przyjedź przy kroku 5. To ostatni moment, żeby zakleić dziurę taśmą.")
# ---- kostka
def ko(n):
    o=R(0,150,308,34,"grunt")+R(0,60,26,124,"grunt")
    if n>1: o+=R(26,122,282,28,"#adb5bd","#495057",1)
    if n>2: o+=R(26,94,282,28,"#ced4da","#495057",1)+"".join(Ci((i*31)%276+30,98+(i*17)%46,3,"#868e96","none",0) for i in range(60))
    if n>2: o+=R(26,60,14,74,"beton")+P([(40,134),(40,112),(62,134)],"beton")
    if n>3: o+=R(40,82,268,12,"#ffe8a3","#495057",1)
    if n>4: o+="".join(R(41+i*38,60,36,22,"#868e96","#343a40",2) for i in range(7))
    if n==6: o+=R(170,20,60,34,"#f08c00","#1d2327",2)+R(160,54,80,6,"#1d2327")+Ln(228,28,262,4,"#1d2327",4)
    return o
kroki("k-kostka","Podjazd z kostki krok po kroku",[
 (ko(1)+T(166,110,"wykop i spadek","o b","middle"),"Zdejmij miękką ziemię. Dno od razu ze spadkiem od domu."),
 (ko(2)+T(166,96,"kruszywo","o b","middle"),"Pierwsza warstwa kruszywa, najwyżej 15 cm. Ubij."),
 (ko(3)+T(166,76,"kolejna warstwa","o b","middle"),"Następne warstwy i obrzeża osadzone w betonie."),
 (ko(4)+T(166,66,"podsypka 3–5 cm","o b","middle"),"Równa, cienka podsypka. Po niej już się nie chodzi."),
 (ko(5),"Układaj kostkę z kilku palet naraz."),
 (ko(6),"Zamieć piasek w szczeliny i zagęść płytą z gumą."),
],"Zmierz podbudowę przy kroku 3: pod samochód zwykle 20–40 cm.")
# ---- dach
def da(n):
    o=P([(0,184),(0,166),(60,166),(60,184)],"beton")
    g='<g transform="translate(20 168) rotate(-28)">'
    if n>=2: g+=R(0,-34,330,26,"drewno")
    if n>=3: g+=Ln(-6,-38,330,-38,NB,5)
    if n>=4: g+=R(0,-50,330,9,"#e8b57a","#5c3d1e",1.5)
    if n>=5: g+="".join(R(x,-62,18,12,"#c98d52","#5c3d1e",1.5) for x in range(6,330,52))
    if n>=6: g+="".join(P([(x-10,-66),(x+52,-74),(x+52,-64),(x-10,-56)],"#b5523a","#5c1e10",1.5) for x in range(0,320,52))
    g+='</g>'
    return o+R(16,150,40,20,"drewno")+g if n<2 else o+g+R(16,150,40,20,"drewno")
kroki("k-dach","Dach krok po kroku",[
 (da(1)+T(180,120,"belka na wieńcu","o b","middle")+strz(120,126,62,156,ZI),"Połóż murłatę na izolacji i przykręć ją do wieńca."),
 (da(2)+T(90,50,"krokwie","o b","middle"),"Ustaw krokwie i stężenia. Czas na odbiór kierownika."),
 (da(3)+T(90,50,"membrana","o b","middle"),"Rozwiń membranę od dołu do góry, z zakładami."),
 (da(4)+T(90,40,"kontrłaty","o b","middle"),"Przybij kontrłaty wzdłuż krokwi. Tędy płynie powietrze."),
 (da(5)+T(90,40,"łaty","o b","middle"),"Łaty w poprzek, w rozstawie z instrukcji pokrycia."),
 (da(6),"Ułóż dachówkę od okapu. Na końcu gąsiory i obróbki."),
],"Zrób zdjęcia po kroku 3: wokół komina, okien i w koszach.")
