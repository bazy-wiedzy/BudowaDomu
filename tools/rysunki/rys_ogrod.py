"""Rysunki do działów 76-77: ogród, biuro, warsztat."""
from rys_auto import *
from rys_kroki import kroki
TR="#69db7c";ZM="#8d6e4a"
def dom(x=20,y=60): return Pa(f"M{x-8} {y} L{x+34} {y-28} L{x+76} {y}Z","#7a2e12",2,"#c0562f")+R(x,y,68,74,"#fff",SZ,2)
def ziem(c=ZM,y=134): return R(0,y,308,50,c,"none",0)
def drz(x,y,r=22): return R(x-4,y-26,8,28,"#5c3d1e","none",0)+Ci(x,y-26-r*.7,r,"#40a85a",ZI,2)
kroki("k-ogrod","Ogród krok po kroku",[
 (ziem()+dom(56)+P([(170,134),(196,104),(230,134)],"#adb5bd",SZ,2)+R(236,100,56,34,"#e8590c","#7a2e12",2)+T(264,122,"gruz","m b","middle"),"Zabierz gruz i folię. Zostaw i ochroń zdrowe drzewa."),
 (P([(0,126),(308,150),(308,184),(0,184)],ZM,"none",0)+dom(20,54)+strz(120,112,280,130,NB,6)+T(210,100,"woda od domu","m b","middle"),"Ustal spadek od domu. Spulchnij ubitą ziemię."),
 (ziem()+dom()+Pa("M88 156 H290 M150 156 V134 M220 156 V134 M284 156 V134",NB,5)+Pa("M88 170 H290",ZO,5)+T(190,120,"rury i kable","o b","middle"),"Połóż rury, kable i puste przepusty. Zrób zdjęcia."),
 (ziem()+dom()+R(88,126,70,10,"beton")+R(186,126,110,10,"beton")+T(124,114,"taras","m b","middle")+T(240,114,"ścieżka","m b","middle"),"Zrób taras, ścieżki i obrzeża. Potem ciężki sprzęt nie wjedzie."),
 (ziem()+dom()+R(110,122,190,14,"#5c3d1e","none",0)+drz(170,124)+drz(262,124,28)+Ci(212,118,11,TR,ZI,2),"Dosyp dobrą ziemię. Posadź drzewa, potem krzewy."),
 (ziem()+dom()+drz(170,124)+drz(262,124,28)+R(90,122,218,14,TR,ZI,1.5),"Trawnik na samym końcu: kwiecień, maj albo wrzesień."),
],"Jeśli brakuje pieniędzy, zrób kroki 1–4, a resztę rozłóż na kilka lat.")
b=R(0,220,640,80,"grunt")+dom(30,130)+R(30,130,68,90,"#fff",SZ,2)+Pa("M22 130 L64 96 L106 130Z","#7a2e12",2,"#c0562f")+R(600,150,8,70,SZ)+T(604,140,"granica","m b","middle")
b+=Ci(562,204,16,TR,ZI,2)+R(448,170,8,50,"#5c3d1e","none",0)+Ci(452,150,36,"#40a85a",ZI,2)+R(290,130,14,90,"#5c3d1e","none",0)+Ci(297,82,64,"#2f8f4a",ZI,2)
b+=dim(562,236,604,236,"1 m",0,20)+dim(452,276,604,276,"2–3 m",0,20)+dim(100,240,297,240,"min. 5 m, duże dalej",0,24)
b+=N(562,176,1)+N(452,150,2)+N(297,82,3)+N(150,200,4)

jeden("o-drzewa","Ile miejsca zostawić drzewom",b,["Krzewy i żywopłot: co najmniej 1 m od granicy, żeby dało się je przyciąć.","Małe drzewa ozdobne i owocowe: 2–3 m od granicy.","Wysokie drzewa: 4–6 m od granicy i daleko od domu. Licz szerokość za 30 lat.","Przy domu krzewy i trawy, a nie drzewa. Korzenie szukają wody w drenażu i rurach."],304)
b=R(20,14,360,244,"#fff",SZ,5)+R(20,70,8,130,"#a5d8ff","#1864ab",2)+R(330,254,46,8,"drewno")
b+="".join(strz(34,86+40*i,104,86+40*i,"#f59f00",5) for i in range(3))
b+=R(130,30,150,64,"drewno")+R(180,36,50,8,"#343a40")+Ci(205,122,18,JN,SZ,2)+R(292,30,76,22,"#c9a27a","#5c3d1e",2)+Ci(270,44,9,"#ffe066",SZ,2)
b+=R(262,150,100,60,"#e7f5ff",NB,2)+T(312,186,"regał","m b","middle")
b+=N(48,54,1)+N(150,62,2)+N(205,122,3)+N(270,72,4)+N(312,226,5)
b+=T(510,60,"biurko bokiem","o b","middle")+T(510,84,"do okna","o b","middle")+R(420,110,180,26,JZ,ZI,2)+T(510,129,"okno z boku: dobrze","m b","middle")+R(420,146,180,26,"#ffe3e3",CZ,2)+T(510,165,"za ekranem: razi","m b","middle")+R(420,182,180,26,"#ffe3e3",CZ,2)+T(510,201,"za plecami: odbija się","m b","middle")
jeden("o-biuro","Pokój do pracy widziany z góry",b,["Światło dzienne pada z boku.","Biurko 140–160 cm. Przy nim cztery do sześciu gniazd i kabel internetu.","Za krzesłem zostaw co najmniej 90 cm.","Lampa po stronie drugiej ręki. Na biurku ok. 500 luksów.","Regał i zasłona za Tobą dają tło do rozmów i wyciszają pokój."],272)
b=R(20,14,600,244,"#f8f9fa",SZ,6)+R(20,80,8,120,"#ced4da",SZ,2)+T(44,146,"brama","m b","start")
b+=R(200,22,300,46,"drewno")+T(350,52,"blat 60–70 cm, wysokość 90 cm","m b","middle")+"".join(R(214+56*i,72,20,10,ZO,"none",0) for i in range(5))
b+=R(300,136,120,60,"#ced4da",SZ,2)+T(360,172,"maszyna","m b","middle")+R(286,122,148,88,"none",NB,2,'stroke-dasharray="7 5"')
b+=R(552,100,58,70,"#adb5bd",SZ,2)+T(581,140,"filtr","m b","middle")+Pa("M420 166 H550",SZ,8)
b+=R(552,196,58,52,"#ffe3e3",CZ,2)+T(581,228,"farby","m b","middle")+Ci(120,226,14,CZ,SZ,2)+R(500,14,60,6,"#a5d8ff","none",0)
b+=strz(530,44,530,4,NB,5)
b+=N(186,46,1)+N(214,96,2)+N(286,200,3)+N(490,148,4)+N(536,222,5)+N(146,226,6)+N(556,42,7)
jeden("o-warsztat","Warsztat w garażu widziany z góry",b,["Blat przy ścianie, z dobrym światłem: 300–500 luksów.","Gniazda nad blatem, 110–120 cm od podłogi. Jedno na 400 V.","Wokół maszyny min. 80–100 cm wolnego miejsca.","Odciąg pyłu tuż przy narzędziu.","Farby i rozpuszczalniki w metalowej szafie, z dala od iskier i pieca.","Gaśnica przy wyjściu, a nie w głębi.","Wentylacja na zewnątrz, nigdy do domu."],272)
