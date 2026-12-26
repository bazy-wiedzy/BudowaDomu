from plansze2 import *
from rys_mierz import dim
_N=set(PL)
def hyd(k):
    o=zie(70)+R(150,0,50,170,"bloczek")
    if k==0: o+=R(138,60,12,110,"#111")+Pa("M138 60 q-26 10 -18 40","#111",12)+Pa("M100 128 q-8 -14 2 -24 q0 8 8 12 q4 6 -2 12Z","#e8590c",1,"#ff922b")
    if k==1: o+=Pa("M150 60 q-14 14 -8 30 q-8 20 0 40 q-6 20 2 40 h6Z","#111",1,"#212529")+R(96,84,44,8,"#868e96")+Ln(96,88,70,70,"#8d5a2b",8)
    if k==2: o+=R(143,60,7,110,"#868e96")+R(96,90,20,30,"#8d5a2b")+Ln(116,105,143,105,"#495057",5)+Ln(96,105,60,90,"#8d5a2b",7)
    if k==3: o+=R(142,60,8,110,"#111")+"".join(Ci(134,y,7,"#495057","#212529") for y in range(66,170,15))+R(122,60,5,110,"#343a40")
    return o
plansza("18-izolacje-przeciwwodne-i-drenaz/material-hydroizolacji","Czym odciąć wodę",[("Papa termozgrzewalna","Arkusze przygrzewane palnikiem.",hyd(0)),("Masa bitumiczna grubowarstwowa","Gęsta czarna masa bez szwów.",hyd(1)),("Szlam mineralny","Szara elastyczna zaprawa z pędzla.",hyd(2)),("Folia kubełkowa","Chroni izolację, ale jej nie zastępuje.",hyd(3))])
def kom3(k):
    o=gr()
    if k==0: o+=dom_(84,130,48,50)
    if k==1: o+=R(170,20,22,60,"mur")+dom_(84,130,48,50)+Pa("M181 16 q-10 -8 2 -14","#868e96",4)
    if k==2: o+=dom_(64,130,48,50)+R(214,14,14,124,"#ced4da","#495057",2)+Pa("M221 10 q10 -6 2 -10","#868e96",4)
    return o
plansza("23-kominy-i-kominek/czy-budowac-komin","Komin",[("Bez komina","Dla domu z pompą ciepła i bez kominka.",kom3(0)),("Jeden komin systemowy","Do kominka lub kotła. Buduje się go ze ścianami.",kom3(1)),("Komin zewnętrzny stalowy","Można dodać później, widać go na elewacji.",kom3(2))])
def ram(k):
    b={0:("#fff",3),1:("drewno",0),2:("drewno",0),3:("#adb5bd",2)}[k]
    o=R(70,50,150,110,b[0],"#1d2327",3)+R(120,0,14,56,"#74c0fc")+R(143,0,14,56,"#74c0fc")+R(166,0,14,56,"#74c0fc")
    if k==0: o+="".join(R(x,y,38,40,"#eef5fa","#495057",2) for x in(80,126,172) for y in(62,110))+R(130,114,30,32,"none","#495057",5)
    if k==2: o+=R(50,46,22,118,"#868e96","#1d2327",2)
    if k==3: o+=R(80,62,46,88,"#eef5fa","#495057",2)+R(164,62,46,88,"#eef5fa","#495057",2)+R(130,62,30,88,"#212529")
    return o+lt(66,24,"dwór")+lt(276,24,"pokój","end")
plansza("22-okna-drzwi-brama/material-okien","Rama okna w przekroju",[("PVC","Komory z powietrzem i stal w środku. Najtańsze.",ram(0)),("Drewno","Ciepłe i ładne, wymaga malowania.",ram(1)),("Drewno i aluminium","Drewno w środku, metal na deszczu.",ram(2)),("Aluminium","Smukłe i mocne, z ciepłą przekładką. Drogie.",ram(3))])
def grb(cm): return R(150,0,60,170,"mur")+R(150-cm*3.4,0,cm*3.4,170,"styropian")+R(210,0,10,170,"#f3efe6")+dim(150-cm*3.4,85,150,85,f"{cm} cm",0,-12)+strz(280,130,220-0,130,CZ,3)+strz(150-cm*3.4,130,max(6,150-cm*3.4-(70-cm*2.2)),130,CZ,max(2,9-cm/4))
plansza("31-elewacja-i-ocieplenie/grubosc-ocieplenia","Grubość ocieplenia",[("Ok. 15 cm","Często za mało dla nowego domu.",grb(15)),("Ok. 20 cm","Dobry wybór dla większości domów.",grb(20)),("25 cm i więcej","Do domów o bardzo niskim zużyciu ciepła.",grb(25))],"Strzałka na zewnątrz pokazuje, ile ciepła ucieka. Każdy kolejny centymetr daje mniejszą oszczędność niż poprzedni.")
def ck(k):
    o=zie(140)+R(150,0,60,170,"mur")
    if k==0: o+=R(90,0,60,94,"styropian")+R(84,0,8,94,"#f3efe6")+R(90,94,60,76,"styropian")+R(82,94,10,50,"zwir")
    if k==1: o+=R(90,0,60,170,"styropian")+R(84,0,8,94,"#f3efe6")+"".join(R(76,94+16*i,16,14,"#c4604a","#5a2417") for i in range(3))
    if k==2: o+=R(90,0,60,94,"styropian")+R(84,0,8,94,"#f3efe6")+R(112,94,38,76,"styropian")+R(106,94,8,50,"#adb5bd")+R(80,90,32,5,"#495057")+krople([(82,100),(80,118)])
    return o
plansza("31-elewacja-i-ocieplenie/cokol","Cokół, czyli dół ściany",[("Tynk mozaikowy","Kolorowe kamyki w żywicy, łatwo umyć.",ck(0)),("Płytki klinkierowe lub kamień","Najtrwalsze i najdroższe.",ck(1)),("Cofnięty cokół z tynkiem","Woda kapie przed ścianą, a nie po niej.",ck(2))])
def elw(k):
    o=gr()+R(60,30,180,108,SC)
    if k==1: o+=mur(60,30,180,108,24,10,12,"#c4604a","#7a2f1c")
    if k==2: o+="".join(R(60+15*i,30,15,108,"drewno","#6b4a1c",1) for i in range(12))
    if k==3: o+="".join(R(60+60*i,30+36*j,60,36,"#868e96","#343a40",2) for i in range(3) for j in range(3))
    if k==4: o+="".join(R(60,30+12*i,180,12,"#b98d5f","#7a5a3a",1) for i in range(9))
    return o+okn(84,56,40,40)+drz_(170,84,30,54)
plansza("31-elewacja-i-ocieplenie/wykonczenie-elewacji","Elewacja",[("Tynk cienkowarstwowy","Najtańszy, dowolny kolor.",elw(0)),("Klinkier lub płytki","Na dziesiątki lat, bez malowania.",elw(1)),("Drewno","Szarzeje albo wymaga olejowania.",elw(2)),("Włóknocement lub blacha","Nowoczesne płyty na ruszcie.",elw(3)),("Imitacje drewna","Wygląd desek bez olejowania.",elw(4))])
def kot(k):
    o=R(0,0,298,170,"#fffdf7","none",0)+R(6,6,286,158,"none","#495057",8)+R(12,12,90,30,"#c98d52")+R(12,42,30,80,"#c98d52")+lt(80,100,"kuchnia")+lt(212,100,"salon")
    if k==1: o+=R(136,10,8,60,"#495057")+R(110,70,34,14,"#c98d52")
    if k==2: o+=R(136,10,8,100,"#495057")+R(136,140,8,24,"#495057")+Ln(140,110,170,134,"#8d5a2b",5)
    if k==3: o+=R(136,10,8,50,"#495057")+Ln(140,60,140,160,"#74c0fc",7)+strz(156,110,156,50,"#868e96",3)
    return o
plansza("09-pomieszczenia/kuchnia-otwarta-czy-zamknieta","Kuchnia i salon z góry",[("Otwarta","Dużo światła, zapachy i hałas razem.",kot(0)),("Półotwarta","Ścianka zasłania zlew i bałagan.",kot(1)),("Zamknięta","Spokój i czysty salon.",kot(2)),("Z przesuwną ścianą","Otwierasz lub zamykasz, kiedy chcesz.",kot(3))])
def wiat(k):
    o=R(0,0,298,170,"#fffdf7","none",0)+R(6,30,286,134,"none","#495057",8)+R(60,26,46,10,"#fffdf7")+strz(83,4,83,46,NI,4)
    if k==0: o+=R(10,96,130,6,"#495057")+R(134,34,6,62,"#495057")+R(70,95,40,8,"#fffdf7")+lt(72,84,"wiatrołap")+lt(210,110,"hol")+R(12,40,30,40,"#c98d52")
    if k==1: o+=lt(150,110,"hol")+strz(100,60,200,70,NI,3)+strz(96,66,170,130,NI,3)+R(12,40,30,60,"#c98d52")
    if k==2: o+=R(140,34,6,130,"#495057")+R(139,110,8,40,"#fffdf7")+lt(74,130,"gospodarcze")+lt(220,100,"dom")+R(12,60,30,40,"#fff","#495057",2)+Ci(27,80,12,"#d0ebff","#495057",2)
    return o
plansza("09-pomieszczenia/wiatrolap","Wejście do domu z góry",[("Zamknięty wiatrołap","Zimno, błoto i buty zostają za drzwiami.",wiat(0)),("Otwarty hol","Przestronnie, ale wieje.",wiat(1)),("Wejście przez pomieszczenie gospodarcze","Drugie wejście: z ogrodu, z psem, z zakupami.",wiat(2))])
def wdzial(w,h,t):
    s=3.1; x,y=149-w*s/2,86-h*s/2
    return R(0,0,298,170,"ziel","none",0)+R(x,y,w*s,h*s,"#dcefcf","#c92a2a",2.5)+R(x+w*s/2-10*s/2,y+5*s,10*s,9*s,"#c4604a","#5a2417",1.5)+lt(149,y+h*s-8,t)
plansza("03-wybor-dzialki/wielkosc-dzialki","Ten sam dom na trzech działkach",[("Do ok. 600 m²","Mały ogród i mało koszenia, sąsiad blisko.",wdzial(20,29,"580 m²")),("Ok. 800–1200 m²","Miejsce na dom, ogród i wiatę.",wdzial(22,45,"990 m²")),("Ponad 1500 m²","Swoboda, ale dużo pracy i drogie ogrodzenie.",wdzial(36,46,"1650 m²"))])
def dro(k):
    o=R(0,0,298,170,"ziel","none",0)+R(0,140,298,30,"#868e96")+lt(149,160,"droga gminna")
    if k==0: o+=R(90,30,118,108,"#dcefcf","#c92a2a",2.5)+R(120,50,50,40,"#c4604a")+R(176,90,20,50,"#ced4da")
    else:
        o+=R(150,10,120,70,"#dcefcf","#c92a2a",2.5)+R(200,24,44,34,"#c4604a")+R(20,86 if k==2 else 10,120 if k==1 else 250,50,"#e9ecef","#495057",1.5)
        o+=(R(144,80,26,60,"#ced4da","#1971c2",2)+lt(222,112,"droga: masz udział")) if k==1 else R(176,80,20,60,"#ced4da","#e8590c",2.5,'stroke-dasharray="6 4"')+lt(90,116,"cudza działka")
    return o
plansza("03-wybor-dzialki/droga-dojazdowa","Dojazd do działki",[("Droga publiczna","Najlepsza sytuacja.",dro(0)),("Udział w drodze prywatnej","Jesteś współwłaścicielem i płacisz za naprawy.",dro(1)),("Służebność przejazdu","Prawo jazdy po cudzym gruncie. Musi być w księdze.",dro(2))])
def gdz(k):
    o=gr()
    if k==0: o+=dom_(20,130,48,46)+jed(184,96)+rura("M184 118 H150",CZ,5)
    if k==1: o+=dom_(6,110,48,46)+jed(226,96)+Pa("M116 130 V152 H246 V138",CZ,5)
    if k==2: o+=R(64,66,170,72,SC)+R(58,56,182,10,"#495057")+jed(130,12)+drz_(140,102)+okn(84,96)+okn(190,96)
    return o
plansza("27-zrodlo-ciepla/gdzie-postawic-jednostke-zewnetrzna","Miejsce jednostki zewnętrznej",[("Przy ścianie technicznej","Krótkie rury. Nie pod oknem sypialni.",gdz(0)),("W ogrodzie","Cicho w domu, dłuższe ocieplone rury w ziemi.",gdz(1)),("Na dachu płaskim","Oszczędza działkę, wymaga tłumienia drgań.",gdz(2))],"Według przepisów z 1 grudnia 2026 r. co najmniej 3 m od granicy działki.")
def lis(k):
    o=R(0,0,80,170,"mur")+R(80,0,12,170,"#f3efe6")+R(92,136,206,34,"wylewka")+R(102,120,196,16,"panel")
    if k==0: o+=R(92,60,16,60,"#fff","#868e96",2)
    if k==1: o+=R(92,70,14,50,"#dee2e6","#868e96",2)+R(92,114,20,7,"#74c0fc")
    if k==2: o=R(0,0,80,170,"mur")+R(80,0,22,66,"#f3efe6")+R(80,70,22,50,"#ced4da","#495057",2)+R(92,136,206,34,"wylewka")+R(102,120,196,16,"panel")
    return o
plansza("35-podlogi-drzwi-malowanie/listwy-przypodlogowe","Listwa przy podłodze",[("Listwa MDF lub drewno","Najprostsza, przykrywa szczelinę.",lis(0)),("Listwa wodoodporna","Do kuchni, holu i łazienki.",lis(1)),("Cokół zlicowany","Równo ze ścianą. Zaplanuj przed tynkami.",lis(2))])
def bat(k):
    o=R(0,0,90,170,"mur")+R(90,0,10,170,"plytka")
    if k==0: o+=R(100,70,34,26,"#adb5bd","#495057",2)+Pa("M116 70 V20 H196 V32","#868e96",7)+Pa("M118 96 V130 q30 20 60 -6","#868e96",4)
    if k==1: o+=R(46,60,44,46,"#ced4da","#495057",2)+Pa("M68 60 V24 H190 V32","#868e96",7)+R(100,74,10,20,"#adb5bd")
    if k==2: o+=R(100,70,70,20,"#adb5bd","#495057",2)+Ci(172,80,13,"#e03131","#495057",2)+Ci(100,80,13,"#1971c2","#495057",2)+Pa("M136 70 V20 H196 V32","#868e96",7)+lt(210,84,"38°","start")
    return o+krople([(184,44),(194,54),(204,44)])
plansza("34-lazienki/baterie","Bateria przy prysznicu",[("Natynkowe","Na wierzchu. Łatwa wymiana.",bat(0)),("Podtynkowe","Ładne, ale serwis w ścianie. Kup przed tynkami.",bat(1)),("Termostatyczne","Stała temperatura, bezpieczne dla dzieci.",bat(2))])
def bas(k):
    if k==0: return gr(120)+R(60,64,180,56,"#4dabf7","#1864ab",3)+"".join(R(x,64,6,56,"#adb5bd") for x in range(60,240,35))+Pa("M250 120 V50 M266 120 V50 M250 66 H266 M250 84 H266 M250 102 H266","#868e96",4)
    if k==1: return zie(60)+Pa("M50 60 V130 Q50 150 80 150 H220 Q250 150 250 130 V60Z","#1864ab",5,"#4dabf7")+R(30,54,24,8,"plytka")+R(246,54,24,8,"plytka")
    if k==2: return zie(60)+P([(36,60),(264,60),(264,166),(36,166)],"beton")+P([(52,64),(248,64),(248,150),(160,150),(110,116),(52,116)],"#4dabf7","#1864ab",2)
    return zie(60)+P([(20,60),(90,100),(130,146),(210,146),(240,100),(284,60)],"#4dabf7")+"".join(Pa(f"M{x} {y} q-6 -30 -2 -50 M{x} {y} q8 -26 8 -44","#2b8a3e",4) for x,y in((50,78),(70,88),(250,88)))+Ci(160,64,10,"#69a84f","#2b8a3e")+Ci(190,66,8,"#69a84f","#2b8a3e")
plansza("39-garaz-i-budynki/basen","Basen",[("Rozporowy lub stelażowy","Na sezon, za ułamek ceny.",bas(0)),("Wkopany z tworzywa lub kompozytu","Gotowa niecka, szybki montaż.",bas(1)),("Betonowy","Dowolny kształt, najdroższy.",bas(2)),("Staw kąpielowy","Wodę czyszczą rośliny. Potrzebuje dużo miejsca.",bas(3))],"Każda woda w ogrodzie wymaga zabezpieczenia przed dziećmi.")
def pdl(k):
    c={0:["#c98d52","#d79c62","#bd8148"],1:["#c98d52","#d6a068","#c08a52"],2:["#b9a48c","#c4b19b","#ad977e"],3:["#8f8478","#9b9085","#847a6e"],4:["#ced4da","#d8dde2","#c4cbd2"]}[k]
    if k==4: return "".join(R(i*75,j*57,74,56,c[(i+j)%3],"#868e96",2) for i in range(4) for j in range(3))
    o="".join(R(i*110-(55 if j%2 else 0),j*17,109,16,c[(i+2*j)%3],"#5a3a1a",.8) for j in range(6) for i in range(4))+R(0,102,298,68,"#eef5fa","none",0)
    L={0:[("#c98d52",34)],1:[("#c98d52",9),("drewno",16),("#d9b98c",9)],2:[("#b9a48c",3),("#a1887f",24),("#8d6e63",3)],3:[("#8f8478",4),("#adb5bd",8),("#495057",4)]}[k]; y=118
    for m,h in L: o+=R(20,y,258,h,m); y+=h
    return o
plansza("35-podlogi-drzwi-malowanie/podloga-w-pokojach","Podłogi: wygląd i przekrój",[("Deska lita","Jeden kawałek drewna. Pracuje z wilgocią.",pdl(0)),("Deska warstwowa","Drewno na wierzchu, stabilny środek.",pdl(1)),("Panele laminowane","Nadruk na płycie. Nie lubi wody.",pdl(2)),("Winyl","Cienki, cichy i wodoodporny.",pdl(3)),("Gres","Najlepszy na podłogówkę, twardy i chłodny.",pdl(4))])
def plk(k):
    if k==0: return "".join(R(i*60,j*34,59,33,"#e7f5ff","#74a9c8",1.5) for i in range(5) for j in range(5))
    if k==1: return "".join(R(i*100,j*86,99,85,"#ced4da","#868e96",2) for i in range(3) for j in range(2))
    if k==2: return R(0,0,190,170,"#dee2e6","#868e96",2)+R(192,0,106,170,"#dee2e6","#868e96",2)+Pa("M10 40 q60 30 90 -6 t120 50 t90 20 M20 130 q80 -40 150 0","#adb5bd",2)
    return "".join(R(i*20,j*20,19,19,["#74c0fc","#a5d8ff","#4dabf7","#d0ebff"][(i*3+j*2+i*j)%4],"#fff",1) for i in range(15) for j in range(9))
plansza("34-lazienki/rozmiar-i-rodzaj-plytek","Rozmiar płytek",[("Glazura ścienna","Lekka, tylko na ściany. Łatwo ciąć.",plk(0)),("Gres średniego formatu","Uniwersalny, na podłogę i ścianę.",plk(1)),("Wielki format","Mało fug. Wymaga idealnego podłoża i dwóch osób.",plk(2)),("Mozaika","Dobra na spadki. Dużo fug do mycia.",plk(3))])
def trw(k):
    o=zie(110)
    if k==0: o+=R(0,104,298,8,"#8a6a45")+"".join(Pa(f"M{x} 104 q-2 -8 -4 -12","#69a84f",2) for x in range(8,298,14))+"".join(Ci(20+k_*37%270,60+(k_*13)%30,2.5,"#e3b877") for k_ in range(12))+R(110,20,60,30,"#adb5bd")
    if k==1: o+=R(0,98,190,14,"ziel")+Ci(204,88,24,"#69a84f","#2b8a3e",3)+Ci(204,88,14,"none","#8a6a45",4)+Ci(204,88,6,"none","#8a6a45",4)
    if k==2: o+="".join(Pa(f"M{x} 110 q{-4+x%9} -30 {x%7-3} -50","#4d8a34",3)+Ci(x+x%7-3,56+x%11,6,["#fa5252","#fab005","#7048e8","#fff"][x//17%4],"#495057",1) for x in range(12,298,17))
    if k==3: o+="".join(Ci(x,100-(x%3)*3,16,"#69a84f","#2b8a3e",1.5) for x in range(10,300,22))+"".join(Ci(x,92,3.5,"#b197fc","#7048e8") for x in range(16,298,31))
    return o
plansza("40-woda-opadowa-i-ogrod/trawnik","Zieleń zamiast błota",[("Z siewu","Tanio, czekasz kilka tygodni.",trw(0)),("Z rolki","Zielono od razu, dużo podlewania na starcie.",trw(1)),("Łąka kwietna","Koszenie raz lub dwa razy w roku.",trw(2)),("Rośliny okrywowe","Na skarpy i do cienia.",trw(3))])
NOWE3=[v[0] for k,v in PL.items() if k not in _N]
# ---- ławy a płyta, wersja na telefon ----
def lp(k):
    g=130; o=R(0,g,298,200,"grunt")
    if k==0: o+=R(60,0,46,112,"mur")+R(30,0,30,232,"styropian")+R(60,112,46,124,"bloczek")+R(36,236,94,34,"beton")+"".join(pret(x,y,4.5) for x in(50,83,116) for y in(245,261))+R(106,148,192,100,"piasek")+R(130,248,168,0,"piasek")+R(106,132,192,16,"beton")+R(106,108,192,24,"styropian")+R(106,94,192,14,"wylewka")
    else: o+=R(60,0,46,86,"mur")+R(30,0,30,120,"styropian")+R(20,154,278,34,"zwir")+R(34,120,264,34,"styropian")+R(60,86,238,34,"beton")+"".join(pret(x,y,3.5) for x in range(72,298,24) for y in(94,112))+R(106,72,192,14,"wylewka")+R(-4,150,60,14,"styropian")
    o+=Pa("M0 226 H26" if k==0 else "M0 184 Q14 186 20 200","#1971c2",4,"none",'stroke-dasharray="8 5"')
    return o
def pn(x,t,b,i): 
    return f'<g transform="translate({x} 50)">'+T(149,20,t,"o b","middle")+f'<clipPath id="lp{i}"><rect y="32" width="298" height="290"/></clipPath><g clip-path="url(#lp{i})"><g transform="translate(0 32)"><rect width="298" height="300" fill="#eef5fa"/>{b}</g></g></g>'
q=lambda n,x,y,nx,ny: Ln(x,y,nx,ny,"#1d2327",1.6)+Ci(x,y,3.5,"#1d2327")+N(nx,ny,n)
a=pn(14,"Ławy i ściany",lp(0)+q(1,84,254,170,272)+q(2,84,180,150,196)+q(3,220,200,250,222)+q(4,250,140,270,166)+q(5,200,120,200,70)+q(6,250,100,250,56)+q(7,20,226,18,196),0)
b=pn(328,"Płyta",lp(1)+q(8,180,104,180,36)+q(5,240,137,262,206)+q(9,120,172,120,222)+q(6,250,78,250,36)+q(10,24,157,24,216),1)
l,y=legenda(392,["ława ze zbrojeniem","ściana fundamentowa","ubity piasek","podkład z chudego betonu","ocieplenie","wylewka z ogrzewaniem","dotąd zamarza grunt","płyta ze zbrojeniem","ubite kruszywo","opaska: zatrzymuje mróz"],2)
zapisz("lawy-a-plyta","Ławy i płyta w przekroju",a+b+l,y+10,"Dwa przekroje: ława poniżej granicy przemarzania ze ścianą fundamentową i podłogą na piasku oraz płyta żelbetowa na ociepleniu")
