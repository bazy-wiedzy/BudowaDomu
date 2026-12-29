"""Dom chłodny latem, wymiary wygodnego domu, rok rachunków."""
from rys_auto import *
from rys_slowa import slowa,g,G,H,HS
def slonce(x,y,r=20): return Ci(x,y,r,"#ffd43b","#f08c00",3)
# słońce
b=R(0,236,640,34,"#d3f9d8","none",0)+P([(190,90),(320,30),(450,90)],"#c0562f","#7a2e12",2)+R(210,90,220,146,"#fff",SZ,3)
b+=R(205,120,10,80,"#a5d8ff",NB,2)+R(425,120,10,80,"#a5d8ff",NB,2)+P([(190,90),(130,90),(130,98),(190,98)],"#c9a27a","#5c3d1e",2)
b+=slonce(96,34)+strz(104,54,140,88,"#f08c00",6)+slonce(610,150)+strz(588,152,440,160,"#f08c00",6)+Pa("M425 162 L240 174","#f08c00",5)
b+=T(70,130,"południe","o b","middle")+T(70,154,"okap daje cień","n","middle")+T(556,196,"zachód","o b","middle")+T(540,218,"słońce wchodzi nisko","n","middle")
jeden("f-slonce-latem","Skąd latem bierze się gorąco",b,["Od południa słońce stoi wysoko. Zatrzyma je okap lub balkon.","Od zachodu świeci nisko i prosto w okno. Okap nic nie da.","Osłona z zewnątrz zatrzymuje ciepło, zanim przejdzie przez szybę."],270)
b=""
for i,(a,z,c,s,t,o) in enumerate([(0,8,"#74c0fc",NB,"22–8","otwórz okna|na dole i u góry"),(8,20,"#ffe066","#f08c00","8–20","zamknij okna,|opuść osłony"),(20,24,"#b197fc","#6741d9","20–22","sprawdź, czy|na dworze chłodniej")]):
    x=[10,220,430][i]; b+=R(x,16,200,120,c,s,3)+T(x+100,50,t,"t","middle")+"".join(T(x+100,84+26*k,q,"o","middle") for k,q in enumerate(o.split("|")))
jeden("f-dzien-upalu","Dzień upału w domu",b,["Wietrz tylko wtedy, gdy na dworze jest chłodniej niż w środku.","Dwa otwarte okna na różnych piętrach działają lepiej niż pięć na jednym.","W dzień wyłącz piekarnik i suszarkę, bo też grzeją."],150)
# wymiary
def wym(x1,y1,x2,y2,t):
    m=((x1+x2)/2,(y1+y2)/2)
    return Ln(x1,y1,x2,y2,HS,3)+(Ln(x1,y1-7,x1,y1+7,HS,3)+Ln(x2,y2-7,x2,y2+7,HS,3) if y1==y2 else Ln(x1-7,y1,x1+7,y1,HS,3)+Ln(x2-7,y2,x2+7,y2,HS,3))+(T(m[0],m[1]-9,t,"o b","middle") if y1==y2 else T(m[0]+10,m[1]+6,t,"o b"))
def m(x,y,w,h,c="#e9d8a6"): return R(x,y,w,h,c,SZ,2)
kr=lambda x,y:R(x,y,30,26,"#ced4da",SZ,2)
slowa("f-wymiary-1","Wymiary z góry: ile zostawić miejsca",[
("Stół",m(20,50,150,76)+"".join(kr(36+45*i,22)+kr(36+45*i,128) for i in range(3))+R(284,0,24,170,G,SZ,2)+wym(170,88,284,88,"90 cm"),"od blatu do ściany 90 cm, na osobę 60 cm blatu"),
("Łóżko",m(80,16,130,130,"#d0ebff")+m(88,22,50,28,"#fff")+m(152,22,50,28,"#fff")+R(284,0,24,170,G,SZ,2)+R(0,0,14,170,G,SZ,2)+wym(210,96,284,96,"70 cm")+wym(14,96,80,96,"70 cm"),"po 70 cm z obu stron, wtedy nikt nie przechodzi po nikim"),
("Kuchnia dwurzędowa",m(0,0,308,46)+m(0,126,308,46)+R(40,8,46,30,"#adb5bd",SZ,2)+Ci(220,150,12,"#fff",SZ,2)+Ci(252,150,12,"#fff",SZ,2)+wym(150,46,150,126,"120 cm"),"120 cm między szafkami, żeby minąć otwartą zmywarkę"),
("Sofa i stolik",m(20,20,60,130,"#ffd8a8")+m(134,50,50,70)+R(290,40,10,90,"#212529")+wym(80,86,134,86,"45")+wym(80,146,290,146,"200–300 cm"),"stolik 45 cm od sofy, telewizor 2–3 metry"),
("Szafa",m(0,20,86,130)+Ln(86,20,146,20,SZ,3)+m(236,20,72,130,"#d0ebff")+wym(86,100,236,100,"90 cm"),"głębokość 60 cm i 90 cm przed drzwiami"),
("Korytarz",R(0,0,308,30,G,SZ,2)+R(0,140,308,30,G,SZ,2)+Ci(110,84,20,"#74c0fc",SZ,2)+Ci(180,84,20,"#b2f2bb",SZ,2)+wym(250,30,250,140,"120"),"120 cm, wtedy dwie osoby miną się bez zatrzymania"),
])
S="#868e96"; pd=Ln(0,160,308,160,SZ,4)
slowa("f-wymiary-2","Wymiary w pionie: na jakiej wysokości",[
("Blat kuchenny",pd+m(20,86,130,74)+R(14,78,142,10,"#5c3d1e")+m(20,0,130,34)+wym(180,82,180,160,"90 cm")+wym(180,34,180,78,"60"),"10–15 cm pod zgiętym łokciem"),
("Stół i lampa",pd+R(30,96,160,8,"#5c3d1e")+Ln(50,104,50,160,"#5c3d1e",6)+Ln(170,104,170,160,"#5c3d1e",6)+Ln(110,0,110,30,SZ,3)+P([(90,48),(100,28),(120,28),(130,48)],"#ffd43b","#f08c00",2)+wym(220,100,220,160,"75 cm")+wym(150,48,150,96,"75"),"lampa 75–90 cm nad blatem, nie świeci w oczy"),
("Umywalka i lustro",pd+m(40,92,90,16,"#fff")+R(50,8,70,60,"#d0ebff",NB,2)+wym(160,92,160,160,"85–90")+wym(250,36,250,160,"160"),"środek lustra na wysokości oczu"),
("Włącznik i gniazdo",pd+R(40,70,22,22,"#fff",SZ,2)+R(180,132,30,18,"#fff",SZ,2)+wym(80,82,80,160,"100")+T(222,148,"30 cm","o b"),"wszystkie w domu na tej samej wysokości"),
("Wieszaki",pd+Ln(20,20,150,20,SZ,6)+m(40,24,36,70,"#ffd8a8")+m(90,24,36,110,"#b2f2bb")+wym(180,20,180,160,"160–180"),"płaszcze i sukienki potrzebują 150 cm wolnego pod drążkiem"),
("Poręcz",pd+P([(10,160),(10,138),(60,138),(60,116),(110,116),(110,94),(160,94),(160,160)],G,S,2)+Pa("M34 60 L136 16 H210",HS,8)+wym(200,20,200,94,"90 cm"),"90 cm nad stopniem, dla dzieci druga niżej"),
])

# rok rachunków
Z=[("prąd i ogrzewanie",6500,"#a5d8ff",NB),("fundusz napraw",5000,"#e9ecef","#868e96"),("woda i ścieki",1800,"#99e9f2","#0c8599"),("ubezpieczenie",1200,JZ,ZI),("przeglądy i filtry",1100,"#ffd8a8",ZO),("śmieci",1000,"#fff3bf","#f08c00"),("podatek",850,"#ffe3e3",CZ)]
b=""
for i,(t,k,c,q) in enumerate(Z):
    y=10+i*40; b+=R(210,y,k*.052,30,c,q,2)+T(200,y+21,t,"n","end")+T(216+k*.052,y+21,f"{k:,}".replace(","," ")+" zł","n")
b+=T(320,312,"razem ok. 17 450 zł na rok, ok. 1 450 zł na miesiąc","o b","middle")
jeden("f-rok-rachunkow","Rok życia w domu 122 m²",b,["Przykład: cztery osoby, pompa ciepła, bez paneli.","Fundusz napraw to pieniądze odkładane na później, a nie rachunek.","Bez raty kredytu, internetu i ogrodnika."],324)
