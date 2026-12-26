from rys_jak import *
from rys_mierz import jeden,dim
GA,TE,ZI="#fab005","#7048e8","#2b8a3e"
B2="#8d5a2b"
# 1 mapa
b=R(0,0,640,440,"#e6f2dc","none",0)+R(0,356,640,60,"#adb5bd")+Pa("M0 386 H640","#fff",3,"none",'stroke-dasharray="16 12"')+Pa("M110 20 H530 V356 H110 Z","#c92a2a",3,"#dcefcf",'stroke-dasharray="14 5 3 5"')
b+=R(250,110,170,110,"#c4604a","#5a2417",2)+Ln(250,165,420,165,"#5a2417",2)
b+=R(180,220,46,136,"#ced4da")+R(168,356,70,16,"#ced4da")
for i,(x,c) in enumerate(((270,NI),(300,B2),(330,CZ),(360,GA),(390,TE))): b+=Pa(f"M{x} {366+i*9} V220",c,5)+Ci(x,366+i*9,5,c)
b+=R(322,338,18,18,"#fff",CZ,3)+R(352,338,18,18,"#fff",GA,3)+Ci(270,330,9,"#fff",NI,3)+Ci(300,318,9,"#fff",B2,3)
b+=R(440,60,56,56,"#4dabf7","#1864ab",2,'rx="16"')+Pa("M420 130 H450 V112",NI,3,"none",'stroke-dasharray="6 4"')
b+=drzewo(150,110,24)+Ln(20,60,640,10,"#343a40",2)+R(70,40,8,34,"#495057")+R(590,2,8,34,"#495057")+Ci(490,170,7,"#fff","#8a6a45",3)+Ci(235,90,7,"#fff","#8a6a45",3)
b+=N(203,290,1)+N(330,290,2)+N(262,270,3)+N(300,260,4)+N(362,270,5)+N(392,300,6)+N(468,88,7)+N(150,70,8)+N(46,86,9)+Ln(56,78,68,62)+N(110,200,10)+N(510,190,11)+Ln(500,182,494,175)
jeden("dz-mapa","Co trzeba załatwić na pustej działce",b,["Zjazd z drogi i dojazd dla ciężarówek.","Prąd: skrzynka w granicy i kabel do domu.","Woda: przyłącze lub studnia.","Ścieki: kanalizacja, szambo lub oczyszczalnia.","Gaz: tylko jeśli naprawdę go potrzebujesz.","Internet: choćby pusta rura.","Deszczówka: zostaje na Twojej działce.","Drzewa: część wymaga zgłoszenia przed wycinką.","Linia nad działką ogranicza miejsce na dom.","Granice: potwierdza je geodeta, a nie płot.","Badania gruntu w miejscu domu."],440)
# 2 oś czasu
Tm=[("Sprawdzenie działki, plan, księga",0,1.5,"#495057"),("Warunki zabudowy, gdy nie ma planu",1,4,"#c92a2a"),("Badania gruntu i mapa od geodety",1.5,2,"#8a6a45"),("Warunki przyłączenia mediów",1,1.5,NI),("Zgoda na zjazd z drogi",2,1.5,"#868e96"),("Odrolnienie, drzewa, kolizje",4,2.5,ZI),("Projekt domu i działki",4,4,"#7048e8"),("Pozwolenie lub zgłoszenie",8,2.5,"#c92a2a"),("Umowa i budowa przyłącza prądu",3,12,CZ),("Zjazd tymczasowy, ogrodzenie, woda",10.5,1.5,"#868e96"),("Wykopy i fundamenty",12,2,"#5c4a32")]
b="";x0=300;u=22
for m in range(0,16,3): b+=Ln(x0+m*u,16,x0+m*u,22+34*len(Tm),"#dee2e6",2)+T(x0+m*u,14,f"{m}","m","middle")
for i,(n,s,d,c) in enumerate(Tm): b+=T(292,44+34*i,n,"m b","end")+R(x0+s*u,26+34*i,d*u,24,c,c,1,'rx="4"')
b+=T(x0+165,44+34*len(Tm),"miesiące od decyzji o budowie","m","middle")
jeden("dz-czas","Kiedy co załatwiać",b,["Wnioski o media złóż od razu po sprawdzeniu działki. Umowa na prąd potrafi trwać dłużej niż projekt.","To przykład z zapasem. Bez warunków zabudowy i odrolnienia oszczędzasz kilka miesięcy.","Paski zachodzą na siebie: większość spraw da się prowadzić równolegle."],430)
# 3 prąd
def ul(): return R(0,150,640,150,"grunt")+R(0,140,190,12,"#495057")+Pa("M210 40 V300","#c92a2a",3,"none",'stroke-dasharray="14 5 3 5"')+T(218,56,"granica działki","m b")
def domp(x=440): return R(x,60,170,90,SC)+dw(x,60,170,50,16)+okn(x+116,84,30,34)
b=ul()+domp()+Pa("M60 230 H236 V160",CZ,6)+R(222,104,30,56,"#dee2e6","#1d2327",2)+T(237,138,"kWh","n","middle")+Pa("M246 160 V230 H470 V130",CZ,6)+R(456,96,30,36,"#fff","#1d2327",2)+Ln(246,196,470,196,"#1971c2",4)+dim(350,154,350,228,"0,7 m",44,6)
b+=R(20,262,214,28,"#ffe3e3",CZ,1.5)+T(127,281,"robi operator","m b","middle")+R(246,262,364,28,"#e7f5ff",NI,1.5)+T(428,281,"robisz Ty","m b","middle")+N(80,206,1)+N(272,124,2)+N(400,230,3)+N(300,180,4)+N(508,112,5)
jeden("dz-prad","Prąd: od ulicy do domu",b,["Sieć w ulicy i przyłącze. Buduje je operator po podpisaniu umowy.","Skrzynka ze złączem i licznikiem, zwykle w linii ogrodzenia. Musi być dostępna z ulicy.","Kabel od skrzynki do domu, czyli wewnętrzna linia zasilająca. Układa go Twój elektryk.","Niebieska folia nad kablem ostrzega kopiącego.","Rozdzielnica w domu."])
# 4 woda
b=ul()+domp()+Ci(100,250,16,"#fff",NI,6)+Pa("M116 250 H480 V130",NI,7)+R(250,140,66,126,"#ced4da","#1d2327",2)+R(258,132,50,10,"#495057")+Ci(283,250,13,"#fff","#1d2327",2)+Ln(0,212,640,212,"#74c0fc",3)+lb(580,206,"dotąd zamarza","middle","m b")+Ln(160,250,160,150,"#495057",3)+R(150,144,20,8,"#495057")+N(100,216,1)+N(160,120,2)+N(336,180,3)+N(420,250,4)+N(520,240,5)
jeden("dz-woda","Woda: od wodociągu do domu",b,["Rura wodociągu w ulicy.","Zasuwa: zakład może nią zamknąć wodę.","Studzienka z wodomierzem, potrzebna zwłaszcza przy długiej trasie. Czasem licznik jest w domu.","Rura leży poniżej strefy mrozu, z zapasem.","Pod fundamentem przechodzi w tulei."])
# 5 ścieki
b=ul()+domp()+Ci(90,276,18,"#fff",B2,6)+Pa("M480 150 V186 L290 212 L108 268",B2,10)+R(268,138,40,86,"#ced4da","#1d2327",2)+R(260,130,56,10,"#495057")+strz(450,176,330,192,"#fff",3)+Pa("M480 150 V10",B2,6)+N(90,236,1)+N(336,160,2)+N(400,220,3)+N(508,30,4)
jeden("dz-scieki","Ścieki: od domu do kanalizacji",b,["Kanał w ulicy. Zapytaj, jak głęboko leży, zanim ustalisz poziom podłogi.","Studzienka na działce: przez nią czyści się rurę.","Rura opada w stronę ulicy. Jeśli kanał jest za wysoko, potrzebna jest pompa.","Rura nad dach wpuszcza powietrze, dzięki czemu syfony nie są wysysane."])
# 6 wspólny wykop
b=R(0,40,640,290,"grunt")+P([(150,40),(490,40),(470,316),(170,316)],"piasek")+R(150,40,340,26,"#8a6a45")
b+=Ci(420,150,9,CZ,"#1d2327",2)+Ln(380,100,460,100,NI,6)+Ci(300,150,9,GA,"#1d2327",2)+Ln(262,112,338,112,GA,6)+Ci(210,130,10,"#ff922b","#1d2327",2)+Ln(184,96,238,96,"#ff922b",6)+Ci(400,276,14,"#fff",NI,6)+Ci(250,250,24,"#fff",B2,8)
b+=dim(540,44,540,150,"ok. 0,7 m",0,0)+Ln(0,212,640,212,"#74c0fc",3)+lb(80,206,"dotąd zamarza","middle","m b")+N(420,176,1)+N(300,176,2)+N(210,158,3)+N(400,306,4)+N(250,292,5)+N(480,100,6)+Ln(468,100,460,100)
jeden("dz-wykop","Kilka przyłączy w jednym wykopie",b,["Prąd, ok. 70 cm pod ziemią.","Gaz, osobno od prądu.","Rura na internet.","Woda, poniżej strefy mrozu.","Kanalizacja, ze spadkiem.","Kolorowa folia nad każdą trasą ostrzega przed uszkodzeniem.","Odstępy między rurami i kablami podaje projekt i każdy zakład osobno. Każdy z nich odbiera swoją część przed zasypaniem."],330)
# 7 odległości
s=11; ox,oy=120,20
q=lambda x,y:(ox+x*s,oy+y*s)
b=R(0,0,640,400,"#e6f2dc","none",0)+R(ox,oy,36*s,32*s,"#dcefcf","#c92a2a",3)+R(*q(12,17),11*s,9*s,"#c4604a","#5a2417",2)
wx,wy=q(6,6); b+=Ci(wx,wy,11,"#fff",NI,5)
zx,zy=q(24.5,8); b+=R(zx-14,zy-11,28,22,"#868e96","#1d2327",2)
b+=dim(ox,wy,wx-10,wy,"5",0,-8)+dim(wx+12,wy,zx-15,zy-4,"min. 15",0,14)+dim(zx+14,zy,ox+36*s,zy,"min. 2",0,14)+dim(zx-10,zy+12,q(20,17)[0],q(20,17)[1]-2,"5 od okien",-52,4)
b+="".join(Ln(*q(28,20+i*2.2),*q(34,20+i*2.2),B2,5) for i in range(4))+Pa(f"M{zx} {zy+11} L{q(28,20)[0]} {q(28,20)[1]}",B2,4)+Pa(f"M{wx+4} {wy+12} V{q(0,29)[1]} H{q(27.5,0)[0]}",NI,2.5,"none",'stroke-dasharray="6 4"')+lb(q(15,0)[0],q(0,29)[1]-8,"min. 20 do drenażu","middle","m b")
b+=T(wx,wy-18,"studnia","m b","middle")+T(zx,zy-22,"szambo lub osadnik","m b","middle")+T(q(31,29)[0],q(31,29)[1],"drenaż","m b","middle")+T(q(17.5,22)[0],q(17.5,22)[1],"dom","t","middle")
jeden("dz-odleglosci","Studnia i ścieki: wymagane metry",b,["Studnia: 5 m od granicy, 15 m od szamba, 20 m od drenażu ze ściekami oczyszczonymi biologicznie.","Drenaż bez takiego oczyszczania: 70 m od studni.","Szambo do 15 m³ przy domu jednorodzinnym: 5 m od okien i drzwi, 2 m od granicy.","Licz też studnię i szambo sąsiada. Przepisy z 1 grudnia 2026 r., § 25 i 29."],385)
# 8 drzewo
b=R(0,230,640,40,"ziel")+R(0,250,640,30,"grunt")+P([(280,236),(290,60),(350,60),(362,236)],"#8d5a2b","#5a3a1a",2)+Pa("M226 0 H414 Q404 66 320 74 Q236 66 226 0 Z",ZI,2,"#69a84f")+f'<ellipse cx="320" cy="222" rx="44" ry="9" fill="none" stroke="#e8590c" stroke-width="6"/><ellipse cx="319" cy="126" rx="34" ry="7" fill="none" stroke="#1971c2" stroke-width="5"/>'+dim(420,222,420,236,"",0,0)+T(436,226,"5 cm nad ziemią","o b")+T(436,122,"130 cm nad ziemią","o b")+Ln(356,126,430,120,"#1d2327",1.5)+N(250,222,1)+N(264,126,2)
jeden("dz-drzewo","Jak zmierzyć drzewo",b,["Obwód tutaj decyduje, czy trzeba zgłosić wycinkę. Zgłaszasz, gdy przekracza 80 cm dla topoli, wierzby, klonu jesionolistnego i srebrzystego, 65 cm dla kasztanowca, robinii i platana, a 50 cm dla pozostałych.","Obwód tutaj służy urzędowi do liczenia opłat i kar.","Mierz krawiecką taśmą dookoła pnia, a nie w poprzek."],280)
# 9 zjazd
b=R(0,0,640,90,"#868e96")+Pa("M0 45 H640","#fff",3,"none",'stroke-dasharray="16 12"')+R(0,90,640,44,"ziel")+R(0,100,640,24,"#74c0fc","none",0,'opacity=".6"')+R(0,134,640,146,"#dcefcf","none",0)+P([(240,90),(400,90),(372,134),(372,280),(268,280),(268,134)],"#ced4da","#495057",2)+R(232,104,176,16,"#adb5bd","#495057",2)+Pa("M0 150 H264 M376 150 H640","#c92a2a",4)+Pa("M60 90 L320 134 L580 90","#f08c00",2,"none",'stroke-dasharray="6 5"')+N(320,220,1)+N(436,112,2)+N(150,122,3)+N(530,170,4)+dim(268,250,372,250,"szer. z decyzji",0,24)
jeden("dz-zjazd","Zjazd z drogi na działkę",b,["Zjazd: miejsce, szerokość i nawierzchnię określa zgoda zarządcy drogi.","Przepust: rura pod zjazdem, żeby rów dalej prowadził wodę.","Widoczność: krzaki i płot nie mogą zasłaniać drogi.","Brama nie może otwierać się na zewnątrz działki."],280)
# 10 poza siecią
b=R(0,170,640,170,"grunt")+R(0,286,640,54,"#4dabf7","none",0,'opacity=".7"')+R(230,80,180,90,SC)+dw(230,80,180,56,18)+okn(250,104,30,34)+Ln(330,30,408,68,"#1c3d7a",9)+R(372,120,26,40,"#2b8a3e","#1d2327",2)+R(80,150,24,170,"#dee2e6","#495057",2)+Pa("M92 306 V190 H250 V160",NI,5)+R(82,300,20,22,"#343a40")+R(450,190,64,50,"beton")+Pa("M400 170 V200 H450",B2,6)+Pa("M514 206 H630",B2,6)+krople([(540,216),(570,216),(600,216)])+R(160,196,50,36,"#4dabf7","#1864ab",2,'rx="10"')+Pa("M224 90 V196 H210","#495057",3)+R(540,96,60,70,"#c92a2a","#1d2327",2)+R(562,60,14,36,"#343a40")+slon(520,36,18)+N(370,24,1)+N(420,140,2)+N(56,240,3)+N(482,262,4)+N(184,250,5)+N(616,120,6)
jeden("dz-poza-siecia","Dom bez sieci",b,["Panele na dachu: latem prądu jest dużo, zimą bardzo mało.","Akumulatory i falownik, a do tego agregat na grudzień.","Studnia z pompą. Bez prądu nie ma wody.","Oczyszczalnia lub szambo.","Zbiornik na deszczówkę do ogrodu.","Ciepło: piec na drewno lub pellet zamiast samej pompy ciepła."],340)
def ter(ok):
    o=R(170,60,90,110,"mur") if 0 else ""
    if ok: o+=P([(0,170),(60,170),(90,120),(230,120),(296,170),(296,220),(0,220)],"grunt")+dom_(110,90,40,32,okna=False,y=120)+R(40,164,22,20,"#4dabf7")+strz(88,116,60,150)+Ln(20,60,20,220,"#c92a2a",3)
    else: o+=P([(0,190),(44,190),(48,110),(296,110),(296,220),(0,220)],"grunt")+dom_(130,90,40,32,okna=False,y=110)+strz(110,96,30,170)+R(0,178,44,14,"#4dabf7")+Ln(46,40,46,220,"#c92a2a",3)+kolo(26,180,24)
    return o
para("p-podniesienie-terenu","Podniesienie działki",ter(True),ter(False),"Skarpa i rowek kończą się na Twojej działce. Woda wsiąka u Ciebie.","Nasyp przy samej granicy. Woda zalewa sąsiada.","Zakazuje tego art. 234 Prawa wodnego. Gmina może nakazać przywrócenie poprzedniego stanu.")
