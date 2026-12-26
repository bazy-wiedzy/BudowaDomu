from rys_plansze import *
from rys_mierz import jeden,dim
CZ,NI,PO="#e03131","#1971c2","#e8590c"
def lb(x,y,s,a="middle",c="o b",f=""): return f'<text x="{x}" y="{y}" class="{c}" text-anchor="{a}" stroke="#f4f7f9" stroke-width="5" paint-order="stroke" stroke-linejoin="round" {f}>{esc(s)}</text>'
ZN=lambda n,x,y,nx,ny: Ln(x,y,nx,ny,"#1d2327",1.6)+Ci(x,y,4,"#1d2327")+N(nx,ny,n)
# ---- jak to działa ----
jeden("jak-pompa-ciepla","Jak działa pompa ciepła",
 R(0,0,250,300,"#e7f5ff","none",0)+R(390,0,250,300,"#fff4e6","none",0)+lb(110,30,"dwór: 0°C")+lb(530,30,"dom: 21°C")+
 Pa("M200 70 H440 V230 H200 Z","#2b8a3e",9)+R(176,90,48,120,"#d0ebff","#1864ab",2)+"".join(Pa(f"M184 {y} h32","#1864ab",3) for y in range(104,206,14))+R(416,90,48,120,"#ffe3e3","#c92a2a",2)+"".join(Pa(f"M424 {y} h32","#c92a2a",3) for y in range(104,206,14))+
 Ci(320,70,26,"#fff","#1d2327",3)+Pa("M324 52 l-12 20 h12 l-8 18","#f08c00",4)+P([(300,216),(300,244),(320,230),(340,216),(340,244)],"#fff","#1d2327",3)+
 strz(20,150,166,150,NI,12)+lb(92,130,"3 kWh z powietrza")+strz(474,150,622,150,CZ,16)+lb(550,124,"4 kWh ciepła")+strz(320,8,320,40,"#f08c00",7)+lb(332,22,"1 kWh prądu","start")+N(200,232,1)+N(360,44,2)+N(440,232,3)+N(320,268,4),
 ["Zimny płyn w rurkach jest chłodniejszy od powietrza, więc zabiera z niego ciepło i paruje.","Sprężarka ściska parę. Ściśnięty gaz robi się gorący.","Gorący gaz oddaje ciepło wodzie w domu i znów staje się płynem.","Zawór rozpręża płyn, ten się ochładza i obieg się powtarza.","Liczby to przykład. Im chłodniejsza woda w grzejnikach, tym mniej prądu, dlatego pompa lubi podłogówkę."])
jeden("jak-rekuperator","Jak działa rekuperator",
 R(0,0,200,300,"#e7f5ff","none",0)+R(440,0,200,300,"#fff4e6","none",0)+lb(90,30,"dwór")+lb(550,30,"dom")+
 P([(320,40),(440,150),(320,260),(200,150)],"#f1f3f5","#1d2327",3)+"".join(Ln(212+22*i,139-20*i,332+22*i,249-20*i,"#adb5bd",2) for i in range(1,5))+
 Pa("M20 70 H190 L440 226 H560",NI,10,"none")+strz(540,226,622,226,"#ff922b",10)+Pa("M620 70 H440 L200 226 H90",CZ,10)+strz(120,226,20,226,"#74c0fc",10)+
 lb(100,56,"świeże 0°C")+lb(536,212,"świeże 18°C")+lb(536,56,"zużyte 21°C")+lb(100,212,"zużyte 3°C")+lb(320,290,"cienkie ścianki","middle","m b"),
 ["Dwa strumienie mijają się po dwóch stronach cienkich ścianek. Powietrze się nie miesza, przechodzi tylko ciepło.","Świeże powietrze wchodzi do pokoju już ogrzane.","Zużyte wychodzi prawie zimne, więc ciepło zostaje w domu.","Liczby to przykład. Filtry trzeba regularnie wymieniać, bo zapchane dławią przepływ."])
jeden("jak-punkt-rosy","Skąd woda i pleśń w rogu pokoju",
 R(0,0,640,300,"#eef5fa","none",0)+R(0,0,70,300,"mur")+R(0,230,640,70,"beton")+R(70,0,250,230,"#fff9db","none",0)+R(320,0,70,300,"mur")+R(390,0,250,230,"#fff9db","none",0)+R(0,0,30,300,"styropian")+
 lb(196,30,"ocieplona ściana")+lb(516,30,"zimny róg")+lb(150,130,"17°C","middle")+strz(110,124,74,124,"#2b8a3e",3)+lb(196,190,"sucho")+
 lb(476,150,"11°C","middle")+strz(446,156,396,206,NI,3)+krople([(398,150),(400,176),(412,212),(436,216),(396,120)])+"".join(Ci(394+k*9%60,226-(k*13)%46 if k<8 else 226,3.5,"#364a2a") for k in range(18))+lb(560,130,"powietrze","middle","m b")+lb(560,152,"20°C, 60%","middle","o b"),
 ["Ciepłe powietrze niesie parę wodną, której nie widać.","Przy 20°C i wilgotności 60% para zamienia się w wodę na wszystkim, co ma ok. 12°C lub mniej.","Zimny róg zostaje mokry i rośnie na nim pleśń. Może się pojawić już przy nieco cieplejszej ścianie.","Pomagają: ciągłe ocieplenie, sprawna wentylacja, ogrzewanie i odsunięcie szafy od ściany."])
jeden("jak-mostek","Mostek cieplny: ucieczka przez balkon",
 R(110,0,40,120,"styropian")+R(150,0,50,120,"mur")+R(110,170,40,130,"styropian")+R(150,170,50,130,"mur")+R(20,120,280,50,"beton")+strz(270,145,30,145,CZ,12)+krople([(210,186),(224,190),(212,106)])+lb(160,290,"","middle")+
 R(430,0,40,120,"styropian")+R(470,0,50,120,"mur")+R(430,170,40,130,"styropian")+R(470,170,50,130,"mur")+R(340,120,90,50,"beton")+R(430,120,40,50,"#ffd43b","#1d2327",2)+R(470,120,160,50,"beton")+Ln(360,132,600,132,"#7b2d12",4)+strz(600,150,486,150,CZ,8)+lb(250,40,"ucieka")+lb(566,40,"zostaje")+lb(450,232,"łącznik","middle","m b")+Ln(450,214,450,172,"#1d2327",2),
 ["Płyta balkonu przebija ocieplenie i działa jak żeberko grzejnika na dworze.","Podłoga i sufit przy ścianie są zimne, więc osiada na nich woda.","Łącznik termiczny ma ocieplenie w środku, a pręty nadal trzymają balkon.","Takie miejsca są też przy oknach, wieńcu i cokole."])
MA=[("styropian grafitowy",15,"#868e96"),("wełna mineralna",17,"#ffe066"),("styropian biały",19,"#fbd3dc"),("beton komórkowy",48,"#ced4da")]
b=""
for i,(n,g,c) in enumerate(MA): b+=R(200,28+48*i,g*5,34,c,"#1d2327",1.5)+T(190,51+48*i,n,"o","end")+T(208+g*5,51+48*i,f"{g} cm","o b")
b+=R(200,220,420,34,"beton","#1d2327",1.5)+T(190,243,"beton","o","end")+P([(596,214),(640,214),(640,260),(584,260),(600,248),(586,236)],"#f4f7f9","none",0)+T(420,243,"prawie 10 metrów","o b","middle",'stroke="#fff" stroke-width="5" paint-order="stroke"')
jeden("jak-lambda","Ta sama ochrona przed zimnem, różna grubość",b,["Każdy pasek zatrzymuje tyle samo ciepła.","Decyduje lambda: im mniejsza liczba na etykiecie, tym cieńsza warstwa wystarczy.","Dlatego ściana nośna trzyma dom, a przed zimnem chroni ocieplenie."],270)
jeden("jak-ciezar","Którędy ciężar domu schodzi do ziemi",
 R(0,230,640,70,"grunt")+dw(170,96,300,76,24)+R(170,96,22,134,"mur")+R(448,96,22,134,"mur")+R(309,96,22,134,"mur")+R(192,150,256,16,"beton")+R(240,166,8,64,"#ced4da")+R(150,228,62,24,"beton")+R(289,228,62,24,"beton")+R(428,228,62,24,"beton")+
 strz(320,34,196,86,CZ,7)+strz(320,34,444,86,CZ,7)+"".join(strz(x,100,x,222,CZ,7) for x in(181,320,459))+"".join(strz(x,252,x+d,288,CZ,5) for x in(181,320,459) for d in(-22,0,22))+strz(244,140,196,140,PO,5)+strz(400,140,444,140,PO,5)+lb(560,120,"ściana nośna")+Ln(556,128,474,150,"#1d2327",1.5)+lb(80,196,"ściana")+lb(80,216,"działowa")+Ln(116,200,238,200,"#1d2327",1.5),
 ["Dach i strop opierają się na ścianach nośnych.","Ściany nośne przekazują ciężar na fundament, a on rozkłada go na grunt.","Ściana działowa nic nie niesie. Można ją przesunąć, nośnej nie wolno bez projektu.","Każda przerwa na tej drodze, np. duży otwór, wymaga belki."])
jeden("jak-podciaganie","Dlaczego mur ciągnie wodę z ziemi",
 R(0,190,640,110,"grunt")+R(0,262,640,38,"#4dabf7","none",0,'opacity=".6"')+R(120,20,90,270,"mur")+Pa("M124 290 V96 q20 -20 40 0 t42 -4 V290 Z","none",0,"#1971c2",'opacity=".45"')+"".join(strz(x,270,x,130,NI,5) for x in(145,185))+lb(165,14,"","middle")+
 R(430,20,90,162,"mur")+R(430,190,90,100,"mur")+Pa("M430 290 V192 H520 V290 Z","none",0,"#1971c2",'opacity=".45"')+R(420,182,110,9,"#111")+"".join(strz(x,270,x,206,NI,5) for x in(455,495))+lb(300,110,"mokry mur")+lb(590,80,"sucho")+lb(584,176,"izolacja"),
 ["Mur ma cienkie kanaliki, które wciągają wodę jak ręcznik zanurzony w wannie.","Bez przegrody wilgoć wchodzi na wysokość metra i więcej. Farba odpada, a dom trudniej ogrzać.","Pozioma izolacja przecina drogę wodzie. Leży na całej szerokości muru, bez przerw."])
jeden("jak-odpowietrzenie","Dlaczego zlew bulgocze i śmierdzi",
 R(0,0,640,300,"#fbf8f1","none",0)+R(480,0,16,276,"#f08c00","#a85d00",1.5)+Pa("M488 270 H640","#f08c00",16)+Pa("M456 24 l32 -20 l32 20","#5a2417",7)+
 R(100,110,120,14,"#fff","#1d2327",2)+Pa("M108 124 Q160 160 212 124","#1d2327",2,"#e7f5ff")+Pa("M160 142 V196 q0 26 26 26 q26 0 26 -26 v-4 q0 -14 16 -14 H480","#868e96",14)+Pa("M160 186 V196 q0 26 26 26 q26 0 26 -26 v-8",NI,9)+ZN(1,186,222,130,250)+ZN(2,488,120,560,120)+ZN(3,488,8,570,40)+strz(488,40,488,96,"#2b8a3e",4)+lb(420,230,"spadek","middle","m b"),
 ["Syfon: zakręt pełen wody. Woda jest korkiem, który zatrzymuje zapach.","Pion: rura, którą ścieki spadają w dół.","Wywiewka na dachu wpuszcza powietrze. Bez niej spadająca woda wysysa syfony.","Rzadko używany odpływ wysycha. Co kilka tygodni wlej do niego wodę."])
# ---- czytanie projektu ----
def sc(x,y,w,h,gr=1): return R(x,y,w,h,"#343a40" if gr else "#adb5bd","none",0)
rz=sc(60,40,520,16)+sc(60,264,520,16)+sc(60,40,16,240)+sc(564,40,16,240)+sc(330,40,14,240)+sc(344,160,220,7,0)
rz+=R(130,38,100,20,"#fff","#1971c2",2)+Ln(130,48,230,48,"#1971c2",2)+R(400,262,90,20,"#fff","#1971c2",2)+Ln(400,272,490,272,"#1971c2",2)
rz+=R(330,190,14,56,"#fff","none",0)+Ln(344,190,400,190,"#c92a2a",4)+Pa("M400 190 A56 56 0 0 1 344 246","#c92a2a",1.5)
rz+=R(320,70,34,34,"#ced4da","#343a40",2)+Ln(320,70,354,104,"#343a40",1.5)+Ln(354,70,320,104,"#343a40",1.5)
rz+=T(200,130,"1. salon","o b","middle")+T(200,152,"28,40 m²","o","middle")+T(460,104,"2. kuchnia","o b","middle")+T(460,126,"11,20 m²","o","middle")+T(456,206,"3. łazienka","o b","middle")+T(456,228,"6,10 m²","o","middle")
rz+=T(180,84,"150/140","m b","middle")+T(180,102,"hp=85","m","middle")+dim(60,18,330,18,"485",0,-1,"#495057")+dim(344,18,580,18,"420",0,-1,"#495057")
rz+=P([(190,196),(200,186),(210,196)],"#2b8a3e")+T(218,198,"±0,00","o b")+Pa("M10 236 H50 M590 236 H630","#7048e8",4)+T(30,226,"A","t","middle")+T(610,226,"A","t","middle")
rz+=N(100,226,1)+Ln(88,226,72,226)+N(520,184,2)+Ln(520,172,520,166)+N(252,72,3)+Ln(240,66,226,56)+N(280,228,4)+Ln(292,226,346,222)+N(290,94,5)+Ln(303,92,320,90)+N(296,192,6)+Ln(283,192,270,192)+N(30,262,7)
jeden("plan-rzut","Jak czytać rzut, czyli dom z góry",rz,["Gruba ciemna ściana jest nośna.","Cienka jasna ściana jest działowa.","Okno: 150 cm szerokości na 140 cm wysokości. „hp” to wysokość parapetu nad podłogą.","Drzwi: łuk pokazuje, w którą stronę się otwierają.","Prostokąt z krzyżykiem to komin lub szacht na rury.","Poziom podłogi. ±0,00 to parter, wszystko inne mierzy się od niego.","Linia A–A: w tym miejscu dom „przecięto”, żeby narysować przekrój."],310)
pk=R(0,232,640,78,"grunt")+dw(170,120,300,84,30)+P([(190,118),(320,44),(450,118)],"#fbf8f1")+R(170,118,24,114,"mur")+R(446,118,24,114,"mur")+R(150,118,20,140,"styropian")+R(470,118,20,140,"styropian")+R(170,106,300,14,"beton")+R(194,222,252,10,"wylewka")+R(158,232,48,34,"beton")+R(434,232,48,34,"beton")+R(172,150,20,50,"#a5d8ff")
def rzed(x,y,s,k=1): return Ln(x-34,y,x+34,y,"#495057",1.5)+P([(x,y),(x-8,y-10),(x+8,y-10)],"#2b8a3e")+T(x+(12 if k else -12),y-7,s,"o b","start" if k else "end")
pk+=rzed(540,222,"±0,00")+rzed(540,120,"+2,75")+rzed(540,36,"+5,00")+rzed(540,262,"−1,10")+rzed(90,234,"−0,30",0)+Ln(124,88,208,96,"#7048e8",2)+lb(104,92,"35°")
pk+=N(560,206,1) if False else ""
pk+=N(620,212,1)+N(620,110,2)+N(620,26,3)+N(620,254,4)+N(54,198,5)+N(70,86,6)
jeden("plan-przekroj","Jak czytać przekrój, czyli dom z boku",pk,["Podłoga parteru: poziom zero.","Spód stropu, czyli wysokość pokoju 2,75 m.","Kalenica: najwyższy punkt. Jego wysokość ogranicza plan miejscowy.","Spód ław. Leżą poniżej granicy przemarzania, zależnej od regionu.","Teren przy domu: 30 cm niżej niż podłoga.","Kąt nachylenia dachu."],310)
dz=R(0,0,640,340,"#ced4da","none",0)+R(0,0,640,296,"#e6f2dc","none",0)+R(70,20,480,250,"#dcefcf","none",0)+Pa("M70 20 H550 V270 H70 Z","#c92a2a",3,"none",'stroke-dasharray="14 5 3 5"')+R(210,90,190,110,"#c4604a","#5a2417",3)+T(305,150,"dom","t","middle")+Pa("M90 246 H530","#7048e8",3,"none",'stroke-dasharray="10 6"')+R(420,200,60,96,"#adb5bd")
dz+=dim(74,140,206,140,"8,0 m",0,-10)+dim(305,24,305,86,"4,0 m",42,6)+dim(404,120,546,120,"8,8 m",0,-10)
dz+=Ln(260,90,340,90,"#a5d8ff",7)+Pa("M240 340 V200","#1971c2",4)+T(232,322,"w","o b","end")+Pa("M280 340 V200","#8d5a2b",4)+T(274,322,"ks","o b","end")+Pa("M330 340 V200","#e03131",4)+T(324,322,"e","o b","end")
dz+=R(130,170,34,26,"#fff","#1d2327",2)+Ci(144,183,9,"#dee2e6","#495057",2)+Ci(600,50,24,"#fff","#1d2327",2)+P([(600,30),(610,58),(600,52),(590,58)],"#1d2327")+T(600,92,"N","o b","middle")+T(600,326,"droga","m b","middle")
dz+=N(560,200,1)+N(170,254,2) +Ln(170,241,170,246)+N(236,60,3)+Ln(247,68,264,86)+N(306,232,4)+N(116,214,5)+Ln(126,206,136,197)+N(500,228,6)+Ln(487,228,480,228)
jeden("plan-dzialka","Jak czytać plan działki",dz,["Granica działki.","Linia zabudowy z planu miejscowego. Dom nie może jej przekroczyć w stronę drogi.","Ściana z oknem stoi co najmniej 4 m od granicy. Ściana bez okien: co najmniej 3 m.","Przyłącza: w to woda, ks to kanalizacja, e to prąd.","Pompa ciepła. Według przepisów z 1 grudnia 2026 r. co najmniej 3 m od granicy.","Wjazd i miejsce postojowe."],340)
# ---- etykiety ----
def etyk(naz,tyt,mat,linie,opis,h=250):
    b=R(40,24,560,h-48,"#fff","#1d2327",3,'rx="10"')+R(40,24,560,44,mat,"#1d2327",2)+T(320,54,linie[0],"t","middle",'style="fill:#fff"' if mat.startswith("#") else 'stroke="#fff" stroke-width="5" paint-order="stroke"')
    for i,l in enumerate(linie[1:]): y=100+34*i; b+=N(76,y-6,i+1)+T(104,y,l,"o b")
    jeden(naz,tyt,b,opis,h)
etyk("et-styropian","Etykieta styropianu","styropian",["EPS 100-036 PODŁOGA","EPS 100","λ = 0,036 W/(m·K)","grubość 100 mm","R = 2,75 (m²·K)/W"],["Wytrzymałość na ściskanie: 100 kPa. Na podłogę zwykle 80–100, pod płytę fundamentową tyle, ile każe projekt.","Lambda. Im mniejsza, tym cieplej. To najważniejsza liczba.","Zmierz płytę miarką, bo bywają cieńsze.","Opór cieplny: grubość w metrach podzielona przez lambdę. Większy jest lepszy."])
etyk("et-bloczek","Etykieta bloczka ściennego","bloczek",["BETON KOMÓRKOWY","klasa gęstości 600","wytrzymałość 4 N/mm²","wymiary 24 × 24 × 59 cm","λ = 0,16 W/(m·K)"],["Kilogramy na metr sześcienny. Lżejszy jest cieplejszy, cięższy mocniejszy i cichszy.","Ile zniesie nacisku. Musi się zgadzać z projektem.","Grubość ściany, wysokość i długość bloczka.","Liczby to przykład. Bloczki o tym samym wyglądzie mogą mieć różne klasy, więc czytaj każdą paletę."])
etyk("et-beton","Dokument z betoniarki","#495057",["DOWÓD DOSTAWY BETONU","C25/30","XC2","W8","S3","godzina załadunku 9:40"],["Klasa wytrzymałości. Większa liczba to mocniejszy beton.","Warunki, w jakich będzie pracował. XC2 oznacza beton mokry, rzadko suchy, np. fundament.","Wodoszczelność. Podawana, gdy wymaga jej projekt.","Gęstość mieszanki, od S1 do S5. Zamiast dolewać wody, zamawia się wyższą.","Beton szybko tężeje. Zapisz godzinę przyjazdu i końca wylewania."],290)
etyk("et-okno","Oferta na okno","#1864ab",["OKNO 1500 × 1400","Uw = 0,8 W/(m²·K)","Ug = 0,5 W/(m²·K)","g = 50%","Rw = 34 dB","okucia RC2"],["Ile ciepła ucieka przez całe okno razem z ramą. To tę liczbę porównuj.","To samo, ale dla samej szyby. Zawsze wygląda lepiej, więc sprzedawcy chętnie ją podają.","Ile ciepła słonecznego wpada do środka.","Jak dobrze tłumi hałas. Więcej to ciszej.","Odporność na włamanie. RC2 powinno dotyczyć całego okna, a nie samych zaczepów."],290)
etyk("et-drewno","Znak na drewnie konstrukcyjnym","drewno",["DREWNO KONSTRUKCYJNE","C24","KVH","wilgotność 15% ± 3%","oznaczenie CE"],["Klasa wytrzymałości. C24 to najczęstszy wybór na więźbę.","Drewno suszone, strugane i łączone na długość. Mniej się wykrzywia.","Mokre drewno po ułożeniu pęka i się skręca. Poproś o pomiar przy dostawie.","Dostawca powinien dać deklarację właściwości użytkowych."])
