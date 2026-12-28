"""Obrazkowy słowniczek, część druga (okna, elewacja, łazienka, ogrzewanie, działka) i rozmowy z ekipą."""
import textwrap
from rys_auto import *
from rys_slowa import slowa,g,o,po,ln,G,H,HS,ZM
from rys import zapisz
SZY="#d0ebff";WE="#ffec99";WS="#f08c00"
def W(x,y,w,h): return R(x,y,w,h,WE,WS,2)
def szyba(x,y,w,h): return R(x,y,w,h,SZY,"#1864ab",2)
def ram(x,y,w,h,s=12): return o(x,y,w,s)+o(x,y+h-s,w,s)+o(x,y+s,s,h-2*s)+o(x+w-s,y+s,s,h-2*s)
slowa("s-okna","Słowa: okna i drzwi",[
("Ościeżnica",ram(84,14,140,142)+g(100,30,108,110,"#fff")+szyba(112,42,84,86),"rama przykręcona do ściany, nie rusza się"),
("Skrzydło",g(84,14,140,142,"#fff")+ram(98,28,112,114)+szyba(110,40,88,90),"ruchoma część okna, ta z klamką"),
("Słupek stały",g(54,14,200,142,"#fff")+szyba(66,26,80,118)+szyba(162,26,80,118)+o(146,14,16,142),"pionowa listwa na środku, zostaje po otwarciu okna"),
("Podokiennik",g(100,96,60,74)+g(122,10,18,72,"#fff")+szyba(127,16,8,60)+P([(122,84),(122,92),(70,108),(70,100)],H,HS,3),"blaszany parapet od zewnątrz, odprowadza deszcz"),
("Taśmy okienne",g(20,14,90,142)+g(150,60,34,50,"#fff")+szyba(184,78,100,14)+W(110,62,40,46)+o(98,50,74,9)+o(98,111,74,9)+T(236,40,"dwór","m b","middle")+T(236,144,"pokój","m b","middle"),"uszczelniają pianę: z dworu przed deszczem, z pokoju przed parą"),
("Szpaleta",g(40,20,60,130)+szyba(100,60,140,14)+P([(100,74),(100,150),(112,150),(112,74)],H,HS,3)+T(180,130,"pokój","m b","middle"),"boczny pasek ściany przy oknie, inaczej ościeże lub glif"),
])
def sc(x=60): return g(x,10,60,150)
slowa("s-elewacja","Słowa: elewacja",[
("Kołek",sc(30)+W(90,10,110,150)+o(200,70,10,40)+o(70,84,130,12),"długi plastikowy bolec, trzyma ocieplenie w ścianie"),
("Siatka",W(40,14,228,142)+"".join(Ln(56+24*i,20,56+24*i,150,HS,2.5) for i in range(9))+"".join(Ln(46,30+22*i,262,30+22*i,HS,2.5) for i in range(6)),"tkanina zatopiona w kleju, chroni tynk przed pękaniem"),
("Listwa startowa",sc(60)+W(120,10,90,120)+o(112,130,104,8)+o(210,118,8,20),"metalowa podstawa pod pierwszym rzędem ocieplenia"),
("Cokół",g(60,0,120,96,"#fff")+o(60,96,120,44)+R(0,140,308,30,ZM,"none",0),"dolny pas ściany tuż nad ziemią, odporny na wodę"),
("Kapinos",g(20,60,190,40)+P([(210,60),(222,60),(222,118),(210,118)],H,HS,3)+"".join(Ci(216,132+14*i,4,NB) for i in range(3)),"krawędź, z której woda kapie, zamiast płynąć po ścianie"),
("Boniowanie",g(30,14,248,142,"#fff")+"".join(o(30,44+38*i,248,8) for i in range(3)),"ozdobne rowki w tynku"),
])
pl="".join(R(20+45*i,20+45*j,44,44,"#e7f5ff","#74a9cf",1) for i in range(6) for j in range(3))
slowa("s-lazienka","Słowa: łazienka",[
("Stelaż podtynkowy",ram(94,10,120,150,9)+o(110,26,88,44)+R(118,96,72,30,"#fff",SZ,2)+T(154,53,"zbiornik","m b","middle"),"rama w ścianie, na niej wisi toaleta"),
("Odpływ liniowy",pl+o(40,128,228,16)+"".join(Ln(56+20*i,132,56+20*i,140,"#fff",3) for i in range(11)),"długa kratka w podłodze prysznica"),
("Syfon",Pa("M100 0 V96 C100 160 180 160 180 96 V60 H290",HS,30)+Pa("M100 0 V96 C100 160 180 160 180 96 V60 H290",H,22)+Pa("M100 84 V96 C100 160 180 160 180 96 V84",NB,14),"zgięta rura z wodą w środku, zatrzymuje zapach"),
("Hydroizolacja podpłytkowa",g(20,110,268,50)+o(20,94,268,16)+g(20,82,268,12,"#adb5bd")+"".join(R(20+67*i,64,64,18,"#e7f5ff","#74a9cf",1.5) for i in range(4))+"".join(Ci(60+60*i,44,5,NB) for i in range(4)),"szczelna warstwa pod płytkami, bo fuga przepuszcza wodę"),
("Bateria podtynkowa",g(60,10,60,150)+o(74,60,46,50)+g(120,74,14,22,"#868e96")+Pa("M97 60 V10",CZ,5)+Pa("M97 110 V160",NB,5),"kran schowany w ścianie, widać tylko uchwyt"),
("Fuga",R(30,20,248,130,H,HS,2)+"".join(R(38+81*i,28+60*j,74,52,"#e7f5ff","#74a9cf",1.5) for i in range(3) for j in range(2)),"wypełnienie szczelin między płytkami"),
])
slowa("s-cieplo","Słowa: ogrzewanie i wentylacja",[
("Jednostka zewnętrzna",R(0,140,308,30,ZM,"none",0)+g(76,126,156,14)+o(76,30,156,96)+Ci(140,78,36,"#fff",HS,3)+Pa("M140 78 L140 46 M140 78 L168 94 M140 78 L112 94",SZ,5),"część pompy ciepła przed domem, pobiera ciepło z powietrza"),
("Zasobnik",o(104,12,100,146)+Pa("M118 40 H190 V62 H118 V84 H190 V106 H118 V128 H190",CZ,6)+T(272,35,"kran","m b","middle")+strz(206,30,246,30,CZ,4),"zbiornik ciepłej wody do mycia"),
("Bufor",o(110,30,88,128)+Pa("M30 60 H110 M198 60 H278",CZ,7)+Pa("M30 130 H110 M198 130 H278",NB,7)+T(50,48,"pompa","m b","middle")+T(258,48,"podłoga","m b","middle"),"zbiornik wody grzewczej, łagodzi pracę pompy"),
("Pętla",g(20,10,268,150,"#f8f9fa")+Pa("M40 160 V26 H266 V52 H70 V78 H266 V104 H70 V130 H266 V148 H60 V160",HS,7),"jedna ciągła rura podłogówki, od rozdzielacza i z powrotem"),
("Anemostat",g(20,20,268,26)+g(130,0,48,46,"#adb5bd")+o(112,46,84,12)+o(130,64,48,10)+strz(110,80,70,120,NB,4)+strz(198,80,238,120,NB,4),"okrągła kratka w suficie, nią płynie powietrze"),
("Czerpnia",g(170,10,40,150)+o(150,60,20,50)+"".join(Ln(152,70+10*i,168,76+10*i,"#fff",3) for i in range(4))+strz(60,85,142,85,NB,6)+strz(212,85,280,85,NB,6)+T(90,64,"świeże","m b","middle"),"otwór w ścianie, którym wchodzi świeże powietrze"),
])
dz=R(20,40,268,110,"#d3f9d8","#2b8a3e",2);dr=R(0,150,308,20,"#868e96","none",0);dm=g(110,60,80,50)
slowa("s-dzialka","Słowa: działka i mapa (widok z góry)",[
("Granica",dr+R(20,30,268,118,"#d3f9d8",HS,6)+dm,"linia z map, a nie stary płot"),
("Linia zabudowy",dr+dz+dm+Pa("M20 118 H288",HS,7),"dom nie może jej przekroczyć w stronę drogi"),
("Pas drogowy",R(20,14,268,96,"#d3f9d8","#2b8a3e",2)+g(110,30,80,50)+o(0,112,308,56)+R(0,128,308,24,"#868e96","none",0),"droga razem z rowem i poboczem, nie jest Twój"),
("Zjazd",R(20,14,268,96,"#d3f9d8","#2b8a3e",2)+g(110,30,80,50)+R(0,140,308,30,"#868e96","none",0)+o(216,108,36,34),"przejazd z drogi na działkę, wymaga zgody"),
("Służebność",dr+R(20,96,268,52,"#d3f9d8","#2b8a3e",2)+R(20,10,268,84,"#d3f9d8","#2b8a3e",2)+g(90,24,70,44)+o(236,90,24,58)+T(80,128,"sąsiad","m b","middle"),"prawo przejazdu przez cudzą działkę"),
("Powierzchnia zabudowy",dr+dz+o(110,56,80,56)+T(150,90,"dom","m b","middle"),"obrys domu widziany z góry"),
])
# rozmowy
def czl(x,c,kask): return Ci(x,96,17,"#ffd8a8",SZ,2)+(Pa(f"M{x-19} 92 C{x-17} 68 {x+17} 68 {x+19} 92 Z",HS,2)+P([(x-20,92),(x-13,76),(x,70),(x+13,76),(x+20,92)],"#ffd43b","#f08c00",2) if kask else "")+P([(x-24,170),(x-20,122),(x+20,122),(x+24,170)],c,SZ,2)
def dym(x,y,w,t,c,s):
    l=t.split("|"); h=14+20*len(l)
    return R(x,y,w,h,c,s,2)+"".join(T(x+w/2,y+22+20*i,q,"m b","middle") for i,q in enumerate(l))
def scena(a,b): return czl(34,"#74c0fc",True)+czl(274,"#b2f2bb",False)+dym(8,6,184,a,"#fff4e6",HS)+dym(66,100,176,b,"#ebfbee","#2b8a3e")
slowa("o-rozmowa","Rozmowa z ekipą: sześć scen",[
("Skrót",scena("Zawsze tak|robimy","Gdzie to jest|w instrukcji?"),"prosisz o dokument, nie podważasz umiejętności"),
("Pośpiech",scena("Beton już jedzie","Kierownik widział|zbrojenie?"),"bez odbioru nie lejecie, nawet gdy gruszka czeka"),
("Zakrycie",scena("Tego nie będzie|widać","Dlatego robię|zdjęcie teraz"),"zdjęcie z miarką, zanim ktoś to zasłoni"),
("Zamiennik",scena("Dam coś|lepszego","Proszę o nazwę|i kartę"),"porównujesz z projektem, zgoda na piśmie"),
("Dopłata",scena("To będzie|dodatkowo","Najpierw kwota,|potem praca"),"zakres, cena i termin w wiadomości"),
("Zaliczka",scena("Potrzebuję|na materiał","Płacę, gdy leży|na działce"),"nie płacisz z góry za coś, czego nie ma"),
])
