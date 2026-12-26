from plansze1 import *
def jed(x,y,s=1): return R(x,y,54*s,42*s,"#f1f3f5","#1d2327",2)+Ci(x+22*s,y+21*s,15*s,"#dee2e6","#495057",2)+Ln(x+10*s,y+21*s,x+34*s,y+21*s,"#495057",2)+Ln(x+22*s,y+9*s,x+22*s,y+33*s,"#495057",2)
CZ,NI="#e03131","#1971c2"
def pc(k):
    o=zie(100)+dom_(20,110,40,36,y=100)
    if k==0: o+=jed(196,58)+rura("M196 80 H130",CZ,5)+strz(290,80,254,80)
    if k==1: o+=Pa("M100 100 V112 H190 V166 M204 166 V100",NI,5)+Pa("M240 100 V166 M254 166 V100",NI,5)+Ln(204,112,240,112,NI,4)+lt(222,92,"50–150 m")
    if k==2: o+=Pa("M100 100 V126 H150 V148 H180 V126 H210 V148 H240 V126 H270 V148",NI,5)+lt(222,92,"duży ogród")
    if k==3: o+=jed(196,58)+R(84,66,38,12,"#fff","#1d2327",2)+rura("M196 74 H122",NI,4)+strz(96,82,84,94,CZ,3)
    return o
plansza("27-zrodlo-ciepla/rodzaj-pompy-ciepla","Skąd pompa bierze ciepło",[("Powietrze–woda","Z powietrza. Najczęstszy wybór.",pc(0)),("Gruntowa z odwiertami","Z głębi ziemi. Droga i oszczędna.",pc(1)),("Gruntowa z kolektorem poziomym","Rury płytko pod dużym ogrodem.",pc(2)),("Powietrze–powietrze","Grzeje nawiewem, wody nie ogrzeje.",pc(3))])
def ms(k):
    o=gr()+R(0,20,20,118,SC)+R(20,20,14,118,"styropian")+R(34,0,0.1,0.1,"#fff"); o=gr()+R(130,0,16,138,"styropian")+R(146,0,24,138,"mur")+R(170,0,128,138,"#fbf8f1","none",0)+R(170,132,128,38,"panel")+jed(34,88,1.1)
    if k==0: o+=rura("M94 104 H200",CZ,7)+rura("M94 120 H200",NI,7)+lt(66,72,"cały układ")+lt(240,60,"woda")+R(200,84,60,48,"#dee2e6","#495057",2)
    else: o+=rura("M94 108 H200","#2b8a3e",5)+rura("M94 118 H200","#2b8a3e",4)+R(200,56,60,76,"#fff","#1d2327",2)+lt(230,42,"moduł w domu")+lt(66,72,"połowa układu")
    return o
plansza("27-zrodlo-ciepla/pompa-monoblok-czy-split","Monoblok czy split",[("Monoblok","Do domu wchodzi woda. Trzeba ją chronić przed mrozem.",ms(0)),("Split","Do domu wchodzi czynnik chłodniczy. Montuje go uprawniona osoba.",ms(1))])
def czo(k):
    o=R(0,140,298,30,"panel")
    if k==0: o+=gr()+dom_(20,110,44,40)+jed(196,96)
    if k==1: o+=R(96,20,100,90,"#fff","#1d2327",2)+Pa("M146 92 q-16 -24 4 -44 q0 16 14 22 q8 14 -2 22Z",NI,1,"#4dabf7")+rura("M120 110 V140","#fab005",7)+rura("M172 110 V140",CZ,7)+R(134,0,24,20,"#868e96")
    if k==2: o+=R(150,40,76,100,"#c92a2a","#1d2327",2)+R(60,54,90,16,"#868e96")+P([(30,20),(100,20),(80,54),(50,54)],"#e3b877","#6b4a1c",2)+"".join(Ci(44+i*8,26+(i%2)*6,3,"#8d5a2b") for i in range(6))+R(176,0,20,40,"#343a40")+R(164,96,46,30,"#212529")+Pa("M186 124 q-10 -14 2 -22 q0 8 8 12 q4 6 0 10Z","#e8590c",1,"#ff922b")
    if k==3: o+=R(0,96,298,44,"wylewka")+Pa("M20 118 "+" ".join(f"Q{x+10} {104 if i%2 else 132} {x+20} 118" for i,x in enumerate(range(20,270,20))),"#e8590c",4)+Pa("M150 20 l-18 34 h16 l-8 28 l30 -40 h-16 l12 -22Z","#f08c00",2,"#ffd43b")
    return o
plansza("27-zrodlo-ciepla/czym-ogrzewac-dom","Źródło ciepła",[("Pompa ciepła","Prąd i ciepło z otoczenia. Bez komina.",czo(0)),("Kocioł gazowy kondensacyjny","Mały i wygodny, wymaga przyłącza gazu.",czo(1)),("Kocioł na pellet","Potrzebuje kotłowni, komina i miejsca na worki.",czo(2)),("Ogrzewanie elektryczne bezpośrednie","Tani montaż, najdroższa eksploatacja.",czo(3))])
def cie(k):
    o=R(0,0,20,170,"mur")+R(20,140,278,30,"wylewka")
    po="".join(Ci(x,156,6,"#fff",CZ,3) for x in range(40,290,28))
    if k==0: o+=po+"".join(strz(x,130,x,96,CZ,4) for x in(80,160,240))
    if k==1: o+=R(24,76,14,56,"#fff","#1d2327",2)+R(40,20,34,50,"#a5d8ff","#495057",2) if False else R(60,72,96,58,"#fff","#1d2327",2)+"".join(Ln(x,72,x,130,"#adb5bd",3) for x in range(72,152,12))+R(70,14,76,46,"#a5d8ff","#495057",2)+strz(176,110,176,50,CZ,4)
    if k==2: o=R(0,0,20,170,"mur")+R(20,72,278,14,"beton")+R(20,144,278,26,"wylewka")+"".join(Ci(x,157,6,"#fff",CZ,3) for x in range(40,290,28))+R(60,30,70,38,"#fff","#1d2327",2)+"".join(Ln(x,30,x,68,"#adb5bd",3) for x in range(70,128,11))+"".join(strz(x,136,x,108,CZ,4) for x in(90,170,250))
    if k==3: o+=R(20,0,278,20,"#fff")+"".join(Ci(x,11,5,"#fff",CZ,3) for x in range(40,290,28))+"".join(strz(x,26,x,60,CZ,4) for x in(90,170,250))+R(20,20,18,120,"#f3efe6")+"".join(Ci(29,y,5,"#fff",CZ,3) for y in range(36,136,24))
    return o+czl(214,140)
plansza("28-ogrzewanie-i-chlodzenie/jak-rozprowadzic-cieplo","Jak ciepło trafia do pokoju",[("Ogrzewanie podłogowe","Równe ciepło, niska temperatura wody.",cie(0)),("Grzejniki","Szybkie i tanie, zajmują ściany.",cie(1)),("Podłogówka na dole, grzejniki na górze","Szybsza zmiana temperatury w sypialniach.",cie(2)),("Ogrzewanie ścienne lub sufitowe","Dobre także do chłodzenia.",cie(3))])
def chl(k):
    o=R(0,146,298,24,"panel")
    if k==0: o+=R(20,30,70,80,"#a5d8ff","#495057",3)+"".join(Ln(20,40+12*i,90,40+12*i,"#495057",3) for i in range(4))+Pa("M150 30 a26 26 0 1 0 20 44 a22 22 0 0 1 -20 -44Z","#495057",1.5,"#ffe066")+strz(100,96,170,96)
    if k==1: o+=R(90,30,110,30,"#fff","#1d2327",2)+Ln(100,52,190,52,"#adb5bd",3)+"".join(strz(x,68,x-14,104) for x in(110,146,182))
    if k==2: o+=R(0,0,298,44,"#e9ecef")+R(20,10,190,22,"#dee2e6","#495057",2)+R(210,6,60,30,"#fff","#1d2327",2)+"".join(R(x,40,34,6,"#495057")+strz(x+17,52,x+17,88) for x in(40,140))
    if k==3: o+=R(0,116,298,34,"wylewka")+"".join(Ci(x,134,6,"#fff",NI,3) for x in range(20,290,26))+"".join(strz(x,64,x,108,CZ,4) for x in(70,150,230))
    if k==4: o+=R(80,88,130,52,"#fff","#1d2327",2)+"".join(Ln(x,96,x,104,"#495057",3) for x in range(92,204,10))+"".join(strz(x,82,x+10,44) for x in(100,140,180))+rura("M210 126 H298",NI,5)
    return o
plansza("28-ogrzewanie-i-chlodzenie/chlodzenie-domu","Jak schłodzić dom",[("Zacienienie i nocne wietrzenie","Pierwszy krok, prawie za darmo.",chl(0)),("Klimatyzacja split","Skuteczna w jednym pokoju.",chl(1)),("Klimatyzacja kanałowa","Ukryta w suficie. Planuj przed stropem.",chl(2)),("Chłodzenie podłogowe","Ciche i łagodne, wymaga kontroli wilgoci.",chl(3)),("Klimakonwektory","Grzeją i chłodzą wodą z pompy ciepła.",chl(4))])
def wnt(k):
    o=gr()+R(54,76,190,62,SC)+dw(54,76,190,56)+Ln(149,76,149,138,"#868e96",4)
    if k==0: o+=R(196,10,20,66,"mur")+strz(206,120,206,6,CZ,5)+strz(20,110,84,110)
    if k==1: o+=R(196,14,18,40,"#868e96")+Ci(205,48,11,"#fff","#1d2327",2)+lt(205,53,"W")+strz(205,120,205,64,CZ,5)+strz(20,110,84,110)
    if k==2: o+=R(122,42,54,30,"#fff","#1d2327",2)+Ln(122,42,176,72,"#495057",2)+Ln(176,42,122,72,"#495057",2)+strz(20,50,120,50)+strz(178,64,282,64,CZ)+strz(130,74,96,118)+strz(200,118,168,76,CZ)
    if k==3: o+=R(46,98,20,18,"#fff","#1d2327",2)+R(232,98,20,18,"#fff","#1d2327",2)+strz(14,100,92,100)+strz(92,116,14,116,CZ)+strz(284,100,206,100)+strz(206,116,284,116,CZ)
    return o
plansza("29-wentylacja/rodzaj-wentylacji","Jak dom oddycha",[("Grawitacyjna","Sam ciąg w kominie. Latem słabnie.",wnt(0)),("Mechaniczna wywiewna","Wentylator wyciąga, nawiew przez okna.",wnt(1)),("Nawiewno-wywiewna z odzyskiem","Rekuperacja: świeże powietrze ogrzane zużytym.",wnt(2)),("Rekuperatory ścienne","Bez kanałów, po sztuce na pokój.",wnt(3))],"Niebieski: świeże powietrze. Czerwony: zużyte.")
def kan(k):
    o=R(0,0,298,22,"beton")
    if k==0: o+=R(14,60,44,70,"#adb5bd","#495057",2)+"".join(Pa(f"M58 {70+i*13} C{110+i*8} {70+i*13} {130} {50+i*24} 298 {44+i*26}",["#1971c2","#339af0","#4dabf7","#74c0fc","#228be6"][i],8) for i in range(5))
    if k==1: o+=R(0,60,298,42,"#ced4da","#495057",2)+"".join(Ln(x,60,x+16,102,"#868e96",2) for x in range(0,298,20))+R(196,102,30,68,"#ced4da","#495057",2)+R(60,102,24,68,"#ced4da","#495057",2)
    if k==2: o=R(0,0,298,60,"#fbf8f1","none",0)+R(0,60,298,34,"wylewka")+R(0,94,298,42,"styropian")+R(0,136,298,34,"beton")+R(70,100,150,30,"#ced4da","#495057",2)+"".join(Ln(x,100,x,130,"#868e96",2) for x in(100,130,160,190))+strz(80,115,210,115)
    return o
plansza("29-wentylacja/kanaly-wentylacyjne","Kanały rekuperacji",[("Rozdzielacz i rury tworzywowe","Osobna rura do każdego pokoju. Ciche.",kan(0)),("Stalowe kanały spiro","Trwałe, potrzebują miejsca pod sufitem.",kan(1)),("Kanały płaskie","Mieszczą się w ociepleniu podłogi.",kan(2))])
def wod(k):
    o=R(0,0,298,170,"#fbf8f1","none",0); pt=[(250,30),(250,85),(250,140)]
    ik="".join(Ci(x,y,13,"#fff","#1d2327",2)+Pa(f"M{x} {y-7} q-6 8 0 11 q6 -3 0 -11Z",NI,1,"#4dabf7") for x,y in pt)
    if k==0: o+=rura("M20 150 V85 H150 M150 30 V140 M150 30 H240 M150 85 H240 M150 140 H240",NI,6)
    if k==1: o+=R(50,40,20,92,"#868e96")+rura("M0 85 H50",NI,8)+rura("M70 56 H160 V30 H240 M70 85 H240 M70 116 H160 V140 H240",NI,5)
    if k==2: o+=rura("M0 85 H60 V30 H250 V140 H60 V85",NI,6)
    return o+ik
plansza("24-woda-i-kanalizacja/uklad-instalacji-wodnej","Jak rozprowadzić wodę",[("Trójnikowy","Jedna rura z odgałęzieniami. Najmniej rur.",wod(0)),("Rozdzielaczowy","Osobna rura do każdego kranu. Brak złączek w podłodze.",wod(1)),("Pętlowy","Woda krąży i nie stoi w rurach.",wod(2))])
def cw(k):
    o=R(0,140,298,30,"panel"); z=R(50,40,60,100,"#fff","#1d2327",2)+R(52,42,56,40,"#ffa8a8","none",0)+R(52,82,56,56,"#a5d8ff","none",0); kr=Pa("M232 60 h30 v16","#868e96",6)+krople([(262,84),(260,100)])
    if k==0: o+=z+rura("M110 54 H232 V60",CZ,6)+kr+lt(170,38,"chwila czekania")
    if k==1: o+=z+rura("M110 54 H232 V60",CZ,6)+rura("M222 54 V112 H110","#e8590c",4)+Ci(160,112,10,"#fff","#1d2327",2)+kr+lt(170,38,"ciepła od razu")
    if k==2: o+=R(210,20,50,30,"#fff","#1d2327",2)+Pa("M238 24 l-8 12 h8 l-4 10","#f08c00",3)+rura("M60 120 H190 V36 H210",NI,5)+kr
    if k==3: o+=z+Ci(80,24,18,"#dee2e6","#495057",2)+Ln(68,24,92,24,"#495057",2)+Ln(80,12,80,36,"#495057",2)+rura("M110 54 H232 V60",CZ,6)+kr+lt(196,30,"pompa na zbiorniku")
    return o
plansza("24-woda-i-kanalizacja/ciepla-woda","Ciepła woda",[("Zasobnik bez cyrkulacji","Prosty. Przy długiej rurze trzeba poczekać.",cw(0)),("Zasobnik z cyrkulacją","Pompka krąży wodą w pętli.",cw(1)),("Ogrzewacze przepływowe","Bez zbiornika, wymagają dużej mocy prądu.",cw(2)),("Osobna pompa ciepła do wody","Niezależna od ogrzewania domu.",cw(3))])
def prz(k):
    o=R(0,0,298,18,"beton")+R(0,18,30,130,"mur")+R(0,148,298,22,"wylewka")+R(268,18,30,130,"mur"); g=R(30,112,9,20,"#fff","#1d2327",1.5)+R(259,112,9,20,"#fff","#1d2327",1.5)
    if k==0: o+=Pa("M26 122 V30 H272 V122",CZ,5)
    if k==1: o+=Pa("M26 122 V160 H272 V122",CZ,5)+Pa("M34 160 H264","#f08c00",11,"none",'opacity=".5"')
    if k==2: o+=R(30,50,238,7,"#fff")+"".join(Ln(x,18,x,50,"#868e96",3) for x in(80,150,220))+Pa("M26 122 V36 H272 V122",CZ,5)+Ci(110,54,6,"#ffd43b")+Ci(190,54,6,"#ffd43b")
    return o+g
plansza("25-instalacja-elektryczna/gdzie-poprowadzic-przewody","Trasy kabli",[("W ścianach pod tynkiem","Najtaniej, zmiany wymagają kucia.",prz(0)),("W podłodze w rurach","Krótkie trasy. Dokładnie sfotografuj.",prz(1)),("Nad sufitem podwieszanym","Łatwe zmiany, niższy pokój.",prz(2))])
def uz(k):
    o=zie(70)+R(80,30,138,40,SC)+R(76,70,146,14,"beton"); s="#2b8a3e"
    if k==0: o+=R(76,84,20,40,"beton")+R(202,84,20,40,"beton")+R(66,120,166,20,"beton")+Ln(72,130,226,130,s,6)+Ln(86,130,86,40,s,4)
    if k==1: o+=R(76,84,20,30,"beton")+R(202,84,20,30,"beton")+Pa("M40 124 H258",s,6)+Pa("M40 124 V60 H80",s,4)+lt(149,150,"taśma wokół domu")
    if k==2: o+=R(76,84,20,30,"beton")+R(202,84,20,30,"beton")+Ln(48,76,48,164,s,6)+Pa("M48 80 V56 H80",s,4)+lt(110,158,"długi pręt")
    return o
plansza("25-instalacja-elektryczna/uziom","Uziom",[("Fundamentowy","Taśma w betonie. Trzeba o nim pamiętać przed zalaniem.",uz(0)),("Otokowy","Taśma w ziemi dookoła domu.",uz(1)),("Pionowy","Pręty wbite w grunt, także w gotowym domu.",uz(2))])
def pv(k):
    p=lambda x,y,r=0: f'<g transform="translate({x} {y}) rotate({r})">'+R(0,-4,58,8,"#1c3d7a","#0b1f42",1.5)+'</g>'
    if k==0: return gr()+R(84,84,130,54,SC)+dw(84,84,130,56)+p(154,38,35)+p(94,72,-35)+slon(262,30)
    if k==1: return gr()+R(64,74,170,64,SC)+R(58,64,182,10,"#495057")+"".join(p(x,58,-18)+Ln(x+50,44,x+50,64,"#495057",3) for x in(70,140))+slon(262,26)
    if k==2: return gr()+dom_(14,96,42,38)+"".join(p(x,130,-30)+Ln(x+46,106,x+46,138,"#495057",3) for x in(150,218))+slon(262,30)
    return gr()+R(80,72,7,66,"drewno")+R(212,72,7,66,"drewno")+p(74,72,-3)+p(134,69,-3)+p(192,66,-3)+auto(114,132)+slon(262,24)
plansza("30-fotowoltaika-i-magazyn/gdzie-zamontowac-panele","Gdzie panele",[("Dach skośny","Najprostszy montaż, gdy połać ma słońce.",pv(0)),("Dach płaski","Na stelażach z obciążeniem.",pv(1)),("Grunt","Idealny kąt, zajmuje ogród.",pv(2)),("Wiata lub pergola","Panele są jednocześnie zadaszeniem.",pv(3))])
# łazienka
def pry(k):
    o=R(0,0,40,170,"mur")+R(40,0,8,130,"plytka")+R(40,130,258,40,"wylewka")+Pa("M48 20 H110 V32 M92 32 H128","#868e96",5)+krople([(98,44),(110,50),(122,44)])+Ln(200,20,200,130,"#74c0fc",5)
    if k==0: o+=R(48,106,152,24,"#fff","#1d2327",2)+R(56,106,136,10,"#e7f5ff")+Ci(120,112,6,"#495057")+R(200,122,98,8,"plytka")
    if k==1: o+=P([(48,122),(168,130),(168,138),(48,130)],"plytka")+R(168,128,18,26,"#495057")+R(186,122,112,8,"plytka")
    if k==2: o+=P([(48,120),(116,130),(116,138),(48,128)],"plytka")+P([(134,130),(200,120),(200,128),(134,138)],"plytka")+R(116,128,18,26,"#495057")+R(200,122,98,8,"plytka")
    if k==3: o+=R(48,122,152,10,"#fff","#1d2327",2)+Ci(120,127,5,"#495057")+R(200,122,98,8,"plytka")
    return o
plansza("34-lazienki/prysznic","Odpływ pod prysznicem",[("Brodzik","Gotowa taca z progiem. Najprostszy.",pry(0)),("Odpływ liniowy","Spadek w jedną stronę, duże płytki.",pry(1)),("Odpływ punktowy","Spadek z czterech stron, trzeba ciąć płytki.",pry(2)),("Płaski brodzik zlicowany","Bez progu i bez fug w środku.",pry(3))])
def toa(k):
    o=R(0,140,298,30,"plytka")+R(0,0,30,140,"mur")
    if k==0: o+=R(30,30,44,110,"#f3efe6","#495057",2)+R(44,44,16,60,"#ced4da")+R(74,52,4,18,"#495057")+Pa("M74 86 H150 Q150 122 100 122 H74Z","#1d2327",2,"#fff")+R(74,80,78,8,"#e9ecef")
    if k==1: o+=R(30,44,34,46,"#fff","#1d2327",2)+Pa("M34 92 H132 Q132 118 100 122 V140 H48 V122Z","#1d2327",2,"#fff")+R(50,86,82,8,"#e9ecef")
    if k==2: o+=R(30,30,44,110,"#f3efe6","#495057",2)+Pa("M74 76 H156 Q156 122 100 122 H74Z","#1d2327",2,"#fff")+R(74,68,86,12,"#e9ecef")+Pa("M96 100 Q112 60 126 52",NI,3)+krople([(126,44),(136,50)])+Pa("M44 60 l-6 12 h8 l-4 12","#f08c00",3)
    return o
plansza("34-lazienki/toaleta","Toaleta",[("Podwieszana","Zbiornik w ścianie, łatwo umyć podłogę.",toa(0)),("Stojąca kompaktowa","Najtańsza i najłatwiejsza w naprawie.",toa(1)),("Myjąca","Potrzebuje gniazdka i wody obok.",toa(2))])
def wan(k):
    o=R(0,0,298,170,"#e7f5ff","none",0)+R(6,6,286,158,"none","#495057",8)
    pr=lambda x,y,w=70,h=70: R(x,y,w,h,"#d0ebff","#1971c2",2)+Ci(x+w/2,y+h/2,6,"#495057")
    wa=lambda x,y: R(x,y,130,56,"#fff","#1d2327",2,'rx="8"')+R(x+8,y+8,114,40,"#d0ebff","#74c0fc",1.5,'rx="16"')
    um=R(220,120,54,34,"#fff","#1d2327",2)+Ci(247,138,8,"#d0ebff","#1971c2")
    if k==0: o+=pr(42,14,110,80)+um
    if k==1: o+=wa(42,14)+um
    if k==2: o+=wa(42,14)+pr(208,14,76,76)+um
    if k==3: o+=f'<ellipse cx="120" cy="86" rx="72" ry="36" fill="#fff" stroke="#1d2327" stroke-width="2"/><ellipse cx="120" cy="86" rx="56" ry="24" fill="#d0ebff" stroke="#74c0fc"/>'+Ci(202,86,6,"#868e96")+um
    return o
plansza("34-lazienki/wanna-czy-prysznic","Wanna i prysznic z góry",[("Tylko prysznic","Wystarczy mała łazienka.",wan(0)),("Tylko wanna","Dobra dla małych dzieci.",wan(1)),("Wanna i prysznic","Najwygodniej, potrzeba miejsca.",wan(2)),("Wanna wolnostojąca","Ozdoba. Zostaw miejsce na sprzątanie.",wan(3))])
def drw(k):
    o=R(0,0,298,170,"#fbf8f1","none",0)+R(0,60,90,50,"mur")+R(208,60,90,50,"mur"); c="#c98d52"
    if k==0: o+=R(82,54,16,62,"#fff","#1d2327",2)+R(200,54,16,62,"#fff","#1d2327",2)+P([(92,48),(206,48),(206,58),(200,58),(200,72),(98,72),(98,58),(92,58)],c,"#5a3a1a",2)
    if k==1: o+=R(82,54,16,62,"#fff","#1d2327",2)+R(200,54,16,62,"#fff","#1d2327",2)+R(99,54,100,20,c,"#5a3a1a",2)
    if k==2: o+=R(86,60,8,50,"#495057")+R(204,60,8,50,"#495057")+R(95,60,108,20,c,"#5a3a1a",2)
    if k==3: o+=R(208,76,90,18,"#fbf8f1","#495057",1.5)+R(150,78,110,14,c,"#5a3a1a",2)+strz(140,85,102,85,"#868e96",3)
    return o
plansza("35-podlogi-drzwi-malowanie/drzwi-wewnetrzne","Drzwi w przekroju z góry",[("Przylgowe","Brzeg skrzydła zachodzi na ramę.",drw(0)),("Bezprzylgowe","Skrzydło równo z ramą.",drw(1)),("Z ukrytą ościeżnicą","Ramy nie widać. Zamów przed tynkami.",drw(2)),("Przesuwne w ścianie","Chowają się w kasecie w murze.",drw(3))])
def kuch(k):
    o=R(0,0,298,170,"#fbf8f1","none",0)+R(6,6,286,158,"none","#495057",8); c="#c98d52"; 
    a=R(40,12,246,36,c,"#5a3a1a",2)
    if k==0: o+=a; f=[(70,30),(160,30),(250,30)]
    if k==1: o+=a+R(250,48,36,100,c,"#5a3a1a",2); f=[(70,30),(170,30),(268,110)]
    if k==2: o+=a+R(250,48,36,100,c,"#5a3a1a",2)+R(12,48,36,100,c,"#5a3a1a",2)+R(12,34,40,14,c,"#5a3a1a",2); f=[(30,110),(149,30),(268,110)]
    if k==3: o+=a+R(84,96,140,42,c,"#5a3a1a",2); f=[(70,30),(220,30),(154,117)]
    o+=(P(f,"none","#1971c2",3,'stroke-dasharray="7 5"') if k else Pa("M70 60 H250",NI,3,"none",'stroke-dasharray="7 5"'))
    for (x,y),n in zip(f,("lodówka","zlew","płyta")): o+=Ci(x,y,11,"#fff","#1d2327",2)+T(x,y+5,n[0].upper(),"n","middle")
    return o
plansza("36-kuchnia-i-zabudowa/uklad-kuchni","Układ kuchni z góry",[("Jednorzędowa","Do małych i wąskich kuchni.",kuch(0)),("W kształcie L","Wygodna, zostaje miejsce na stół.",kuch(1)),("W kształcie U","Najwięcej blatu.",kuch(2)),("Z wyspą","Wymaga dużego pokoju i instalacji w podłodze.",kuch(3))],"L: lodówka, Z: zlew, P: płyta. Linia pokazuje codzienne trasy: im krótsze, tym lepiej.")
def okk(k):
    o=R(0,0,298,14,"beton")+R(60,120,178,50,"#c98d52","#5a3a1a",2)+R(54,112,190,9,"#495057")+R(120,92,50,20,"#adb5bd","#495057",2)
    st=lambda x: Pa(f"M{x} 90 q-8 -10 0 -20 q8 -10 0 -20","#868e96",3)
    if k<2: o+=P([(100,54),(190,54),(166,34),(124,34)],"#ced4da","#495057",2)+st(134).replace("-20 q8 -10 0 -20","-20")+st(156).replace("-20 q8 -10 0 -20","-20")
    if k==0: o+=R(134,20,22,14,"#ced4da")+strz(160,26,220,26,"#868e96")+strz(130,26,70,26,"#868e96")
    if k==1: o+=R(134,18,150,18,"#ced4da")+R(284,0,14,170,"mur")+R(262,18,36,18,"#ced4da","none",0)+strz(170,27,294,27)
    if k==2: o+=R(182,108,24,14,"#1d2327")+Pa("M150 88 Q160 60 192 104","#868e96",3)+strz(194,110,194,160,"#868e96")
    return o
plansza("36-kuchnia-i-zabudowa/okap","Okap",[("Pochłaniacz","Filtruje i oddaje powietrze. Wymieniaj filtr.",okk(0)),("Wyciąg na zewnątrz","Najskuteczniejszy, wymaga dopływu powietrza.",okk(1)),("Okap w płycie","Wciąga w dół. Nic nie wisi nad wyspą.",okk(2))])
def swi(k):
    o=R(0,0,298,170,"#495057","none",0)+R(0,140,298,30,"#6b4a1c","none",0)+R(40,104,110,36,"#868e96")+R(180,110,60,30,"#adb5bd")
    s=lambda x,y,w,h,a=.5: P([(x,y),(x-w,y+h),(x+w,y+h)],"#ffe066","none",0,f'opacity="{a}"')
    if k==0: o+=Ln(149,0,149,24,"#fff",3)+Ci(149,30,9,"#ffe066")+s(149,36,110,104,.35)
    if k==1: o+=Ln(210,0,210,40,"#fff",3)+Ci(210,46,9,"#ffe066")+s(210,52,44,58,.6)+R(24,60,4,80,"#fff")+Ci(26,56,11,"#ffe066")+s(26,60,40,80,.5)+R(60,30,80,6,"#ffe066")
    if k==2: o=R(0,0,298,170,"#fbf8f1","none",0)+R(30,20,238,130,"none","#495057",6)+"".join(Ci(x,y,8,"#ffd43b","#f08c00",2) for x in(80,149,218) for y in(54,112))+Pa("M80 54 H218 M80 112 H218 M218 54 V150","#1971c2",2,"none",'stroke-dasharray="5 4"')+R(210,142,16,14,"#fff","#1d2327",2)
    return o
plansza("37-oswietlenie/plan-oswietlenia","Światło w pokoju",[("Jeden punkt na środku","Tanio. Ciemne kąty i ostre cienie.",swi(0)),("Kilka warstw","Ogólne, do pracy i nastrojowe.",swi(1)),("Projekt oświetlenia","Rysunek punktów i włączników.",swi(2))])
def opr(k):
    o=R(0,0,298,40,"#fff","#adb5bd")+R(0,40,298,130,"#5c636a","none",0); s=lambda x,y,w,h: P([(x,y),(x-w,y+h),(x+w,y+h)],"#ffe066","none",0,'opacity=".55"')
    if k==0: o+="".join(R(x-14,24,28,16,"#495057")+s(x,40,30,120) for x in(80,149,218))
    if k==1: o+=R(30,40,238,8,"#111")+"".join(R(x-8,48,16,22,"#111")+s(x,70,28,96) for x in(80,160,230))
    if k==2: o+=Ln(100,40,100,80,"#111",3)+Pa("M76 106 Q100 60 124 106Z","#111",1,"#111")+s(100,106,40,60)+R(190,40,60,16,"#f8f9fa","#495057")+s(220,56,50,110)
    if k==3: o+=R(40,40,218,8,"#ffe066")+R(40,48,218,40,"#ffe066","none",0,'opacity=".4"')+R(40,120,218,12,"#c98d52")+R(40,132,218,5,"#ffe066")+R(40,137,218,24,"#ffe066","none",0,'opacity=".4"')
    return o
plansza("37-oswietlenie/rodzaj-opraw","Rodzaje lamp",[("Oprawy wpuszczane","Gładki sufit. Wymagają miejsca nad płytą.",opr(0)),("Szynoprzewody","Lampy przesuwasz, kiedy chcesz.",opr(1)),("Natynkowe i wiszące","Bez obniżania sufitu.",opr(2)),("Taśmy LED w profilach","Światło pośrednie i pod szafkami.",opr(3))])
# otoczenie
def bwj(k):
    o=R(0,110,298,60,"#ced4da","none",0)+gr(150) if False else R(0,0,298,170,"ziel","none",0)+R(94,0,110,170,"#ced4da")+R(0,80,94,10,"#495057")+R(204,80,94,10,"#495057")
    if k==0: o+=R(94,92,112,8,"#1971c2")+strz(180,116,280,116)
    if k==1: o+=Ln(96,85,96,34,NI,8)+Ln(202,85,202,34,NI,8)+Pa("M96 34 A51 51 0 0 1 147 85 M202 34 A51 51 0 0 0 151 85","#fff",2,"none",'stroke-dasharray="5 5"')
    if k==2: o+=strz(149,160,149,20,"#868e96")
    return o
plansza("38-podjazd-taras-ogrodzenie/brama-wjazdowa","Brama wjazdowa z góry",[("Przesuwna","Potrzebuje wolnego pasa wzdłuż płotu.",bwj(0)),("Dwuskrzydłowa","Tańsza, potrzebuje miejsca na podjeździe.",bwj(1)),("Bez bramy","Najtaniej. Sam szlaban lub nic.",bwj(2))])
def ogr(k):
    o=gr(130); s="".join(R(x,40,6,90,"#495057") for x in(20,146,272))
    if k==0: o+='<clipPath id="siat"><rect x="22" y="44" width="254" height="80"/></clipPath><g clip-path="url(#siat)">'+"".join(Ln(i*12-60,44,i*12+20,124,"#2b8a3e",1.5)+Ln(i*12+20,44,i*12-60,124,"#2b8a3e",1.5) for i in range(0,30))+'</g>'+s
    if k==1: o+=s+"".join(Ln(x,44,x,126,"#495057",2) for x in range(30,272,9))+"".join(Ln(22,y,276,y,"#495057",3) for y in(50,86,122))
    if k==2: o+=R(14,30,16,100,"beton")+R(141,30,16,100,"beton")+R(268,30,16,100,"beton")+"".join(R(x,44+12*i,111,8,"#343a40") for x in(30,157) for i in range(7))
    if k==3: o+=mur(14,44,130,86,26,14,13,"#e0a184","#a8603f")+R(150,44,134,86,"zwir","#495057",2)+"".join(Ln(x,44,x,130,"#495057",1.5) for x in range(164,284,14))
    if k==4: o+=R(14,58,270,8,"drewno")+R(14,108,270,8,"drewno")+"".join(P([(x,130),(x,50),(x+9,40),(x+18,50),(x+18,130)],"drewno","#6b4a1c",1.5) for x in range(16,280,24))
    return o
plansza("38-podjazd-taras-ogrodzenie/ogrodzenie","Ogrodzenie",[("Siatka","Najtańsza, dobra pod pnącza.",ogr(0)),("Panele","Sztywne i szybkie w montażu.",ogr(1)),("Przęsła metalowe lub aluminiowe","Elegancki front i mało pracy.",ogr(2)),("Murowane lub gabiony","Trwałe i drogie, wymagają fundamentu.",ogr(3)),("Drewno","Ciepły wygląd, regularne malowanie.",ogr(4))])
def zad(k):
    o=gr()+R(0,20,60,118,SC)+okn(20,70,26,68)+R(60,132,238,6,"panel")+slon(270,20)
    if k==0: o+=R(58,34,16,14,"#495057")+P([(72,38),(230,72),(230,82),(72,46)],"#e8590c")+Ln(66,60,150,60,"#495057",3)
    if k==1: o+=R(60,40,190,10,"#495057")+R(240,50,9,82,"#495057")+"".join(Ln(72+20*i,56,84+20*i,48,"#adb5bd",5) for i in range(8))
    if k==2: o+=P([(60,30),(260,54),(260,64),(60,40)],"dach")+R(240,62,9,70,"drewno")+rura("M262 62 V132","#495057",4)
    if k==3: o+=Pa("M60 34 Q150 76 262 40 L200 70 Q130 82 60 34Z","#ced4da",1.5,"#fff3bf")+R(258,36,7,96,"#495057")
    return o
plansza("38-podjazd-taras-ogrodzenie/zadaszenie-tarasu","Cień na tarasie",[("Markiza","Zwijana, wrażliwa na wiatr.",zad(0)),("Pergola bioklimatyczna","Ruchome lamele, droga.",zad(1)),("Stały dach","Chroni też przed deszczem, przyciemnia salon.",zad(2)),("Żagiel lub parasol","Tanio, zdejmowany na zimę.",zad(3))])
def wdz(k):
    o=zie(100)+R(0,40,70,60,SC)+P([(-10,42),(-10,10),(84,42)],"dach")+rura("M78 44 V98","#495057",6)
    if k==0: o+=R(84,56,50,44,"#2b8a3e","#1d2327",2)+rura("M78 60 H90","#495057",5)
    if k==1: o+=rura("M78 98 V116 H130","#495057",6)+R(130,108,120,50,"#2b8a3e","#1d2327",2,'rx="16"')+R(134,130,112,24,"#4dabf7","none",0)+R(180,96,20,14,"#495057")+rura("M190 150 V84 H230","#1971c2",4)+krople([(236,78),(246,74)])
    if k==2: o+=rura("M78 98 V120 H130","#495057",6)+"".join(R(130+30*i,110+18*j,28,16,"#dee2e6","#495057",1.5) for i in range(4) for j in range(2))+krople([(150,150),(190,152),(230,150)])
    if k==3: o+=Pa("M78 98 H130","#495057",6)+P([(120,100),(150,122),(240,122),(274,100)],"#4dabf7")+"".join(Pa(f"M{x} 116 q-6 -24 -2 -40 M{x} 116 q6 -20 8 -34","#2b8a3e",4) for x in(158,188,218,240))
    if k==4: o+=rura("M78 98 V126 L270 140","#495057",6)+Ci(272,142,18,"#868e96")+R(240,94,58,8,"#495057")+lt(268,86,"ulica")
    return o
plansza("40-woda-opadowa-i-ogrod/woda-z-dachu","Dokąd z deszczówką",[("Zbiornik naziemny","Tani, na podlewanie grządek.",wdz(0)),("Zbiornik podziemny","Duży zapas z pompą.",wdz(1)),("Skrzynki lub studnia chłonna","Woda wsiąka. Wymaga przepuszczalnego gruntu.",wdz(2)),("Ogród deszczowy","Zagłębienie z roślinami, ładne i proste.",wdz(3)),("Kanalizacja deszczowa","Tylko tam, gdzie sieć istnieje i gmina się zgadza.",wdz(4))])
def osn(k):
    o=gr()+czl(40,138); e="#2f7d32"
    if k==0: o+="".join(R(x,54,34,84,"#69a84f",e,2,'rx="12"') for x in(110,142,174,206,238))
    if k==1: o+="".join(R(x,50,5,88,"#495057") for x in(110,190,270))+"".join(Ln(110,y,274,y,"#868e96",1.5) for y in range(56,138,14))+"".join(Ci(x,y,9,"#69a84f",e,1) for x,y in((124,120),(130,100),(146,86),(160,110),(176,70),(196,118),(206,90),(222,72),(238,104),(256,84),(150,126),(232,126)))
    if k==2: o+="".join(R(108+44*i,50,42,88,"drewno","#6b4a1c",2) for i in range(4))
    if k==3: o+=drzewo(130,138,24).replace("","")+drzewo(196,138,28)+drzewo(256,138,24)
    return o
plansza("40-woda-opadowa-i-ogrod/oslona-od-sasiadow","Osłona od sąsiadów",[("Żywopłot zimozielony","Zielony cały rok, rośnie kilka lat.",osn(0)),("Pnącza na siatce","Zajmują mało miejsca.",osn(1)),("Panele osłonowe","Działają od razu.",osn(2)),("Drzewa","Zasłaniają okna na piętrze.",osn(3))])
def pod(k):
    o=zie(110)+R(0,100,298,12,"ziel")
    if k==0: o+=czl(60,100)+Pa("M66 74 Q100 60 120 70","#2b8a3e",5)+krople([(130,64),(146,68),(160,76),(174,86)])
    if k==1: o+=rura("M0 134 H250",NI,6)+"".join(rura(f"M{x} 134 V96","#495057",5)+Pa(f"M{x} 92 Q{x-30} 50 {x-52} 90 M{x} 92 Q{x+30} 50 {x+52} 90","#4dabf7",2.5,"none",'stroke-dasharray="4 4"') for x in(80,200))
    if k==2: o+=rura("M20 104 H280","#6b4a1c",5)+"".join(Pa(f"M{x} 100 q-14 -24 -4 -44 M{x} 100 q12 -22 8 -40","#2b8a3e",5)+krople([(x,112),(x,126)]) for x in(70,130,190,250))
    return o
plansza("40-woda-opadowa-i-ogrod/podlewanie-ogrodu","Podlewanie",[("Wąż","Zero instalacji, codzienna praca.",pod(0)),("Automatyczne zraszacze","Do trawnika. Rury układa się przed siewem.",pod(1)),("Linia kroplująca","Do rabat i żywopłotu. Najmniej wody.",pod(2))])
def tars(k):
    o=zie(120)
    if k==0: o+=R(20,96,258,30,"beton")+R(20,88,258,8,"#adb5bd")+"".join(R(20+52*i,76,50,12,"plytka","#3b444a",1.5) for i in range(5))
    if k==1: o+=R(20,104,258,22,"beton")+"".join(R(x,84,14,20,"#343a40") for x in(20,68,120,172,224,262))+"".join(R(20+52*i,70,50,14,"plytka","#3b444a",1.5) for i in range(5))
    if k in(2,3):
        o+="".join(R(x,106,20,20,"beton") for x in(30,140,248))+R(20,88,258,18,"drewno" if k==2 else "#868e96")+"".join(R(20+22*i,76,18,12,"#c98d52" if k==2 else "#8a7f78","#3b2a1a",1.2) for i in range(12))
    if k==4: o+=R(20,96,258,40,"zwir")+R(20,88,258,10,"piasek")+"".join(R(20+37*i,72,35,16,"#adb5bd","#495057",1.5) for i in range(7))
    return o
plansza("38-podjazd-taras-ogrodzenie/taras","Taras w przekroju",[("Płytki klejone na betonie","Ładne, wrażliwe na wodę i mróz.",tars(0)),("Gres 2 cm na podsypce lub wspornikach","Woda spływa pod płyty. Łatwa naprawa.",tars(1)),("Deska drewniana","Ciepła pod stopą, wymaga olejowania.",tars(2)),("Deska kompozytowa","Mniej pracy, mocno się nagrzewa.",tars(3)),("Kostka lub płyty betonowe","Najtaniej, bez płyty betonowej.",tars(4))])
def pdj(k):
    o=R(0,0,298,170,"#ced4da","none",0)
    if k==0: o+="".join(R(i*42-(21 if j%2 else 0),j*22,41,21,["#adb5bd","#9aa3ab","#b9c0c7"][(i+j)%3],"#6c757d",1.5) for j in range(8) for i in range(9))
    if k==1: o+="".join(R(4+98*i,4+84*j,94,80,"#dee2e6","#868e96",2) for i in range(4) for j in range(2))
    if k==2: o=R(0,0,298,170,"zwir","none",0)+"".join(Pa(f"M{x} {y} l12 -7 l12 7 v14 l-12 7 l-12 -7Z","#fff",2) for j,y in enumerate(range(0,180,21)) for x in range(-12+(12 if j%2 else 0),298,24))
    if k==3: o+="".join(R(6+49*i,6+41*j,28,26,"ziel","#868e96",2,'rx="6"') for i in range(6) for j in range(4))
    if k==4: o=R(0,0,298,170,"beton","none",0)+Ln(149,0,149,170,"#495057",3)+Ln(0,85,298,85,"#495057",3)
    return o
plansza("38-podjazd-taras-ogrodzenie/nawierzchnia-podjazdu","Podjazd z góry",[("Kostka betonowa","Trwała i łatwa w naprawie.",pdj(0)),("Płyty wielkoformatowe","Nowoczesne, wymagają mocnej podbudowy.",pdj(1)),("Żwir w kratce","Woda wsiąka, trudniej odśnieżać.",pdj(2)),("Płyty ażurowe z trawą","Zielono i przepuszczalnie.",pdj(3)),("Beton lany","Gładki. Z czasem może popękać.",pdj(4))])
