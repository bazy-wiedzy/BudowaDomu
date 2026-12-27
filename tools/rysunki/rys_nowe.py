from rys_jak import *
from rys_mierz import jeden,dim
ZI="#2b8a3e"
# 1 pomieszczenie techniczne, widok z góry (2,5 x 2,4 m -> 200 px/m)
b=R(60,20,520,280,"#495057")+R(76,36,488,248,"#fff","none",0)+R(250,284,110,16,"#fff","none",0)+Ln(250,284,250,190,"#c92a2a",4)+Pa("M250 190 A94 94 0 0 1 344 284","#c92a2a",1.5)
b+=Ci(130,92,44,"#ffd8a8","#1d2327",2)+R(196,44,84,50,"#d0ebff","#1d2327",2)+R(300,44,110,60,"#d3f9d8","#1d2327",2)+R(520,60,40,90,"#ffec99","#1d2327",2)+R(520,170,40,60,"#e5dbff","#1d2327",2)+R(80,180,50,90,"#e7f5ff","#1d2327",2)
b+=R(196,112,308,60,"#f1f3f5","none",0)+dim(480,40,480,280,"",0,0)+T(350,150,"wolne miejsce dla serwisanta","m b","middle")+Ci(200,236,12,"#fff","#1d2327",2)+Ln(192,236,208,236)+Ln(200,228,200,244)
b+=N(130,92,1)+N(238,69,2)+N(355,74,3)+N(540,105,4)+N(540,200,5)+N(105,225,6)+N(176,250,7)
b=b.replace(dim(480,40,480,280,"",0,0),"")
jeden("n-pom-techniczne","Pomieszczenie techniczne z góry (przykład)",b,["Zasobnik ciepłej wody. Najcięższy i najwyższy element, sprawdź, czy przejdzie przez drzwi.","Pompa ciepła lub kocioł, na ścianie albo na podłodze.","Rekuperator z dostępem do filtrów.","Rozdzielnica elektryczna, z dala od rur z wodą.","Internet, alarm i falownik fotowoltaiki.","Wejście wody, filtr i zmiękczacz.","Odpływ w podłodze. Uratuje dom, gdy coś pęknie."],310)
# 2 cisza
b=R(0,250,640,50,"grunt")+R(120,20,400,230,"#fffdf5","#495057",6)+R(120,130,400,18,"beton")+R(310,23,12,107,"#adb5bd")+R(310,148,12,102,"#adb5bd")
b+=czl(230,128)+strz(230,152,230,196,CZ,4)+strz(270,190,304,190,CZ,4)+strz(326,190,372,190,"#ffa8a8",3)+R(486,148,14,100,"#e8590c")+strz(480,200,440,200,CZ,4)+auto(20,248)+strz(92,220,150,220,CZ,5)+R(118,176,10,50,"#a5d8ff","#1864ab",2)+R(560,214,56,34,"#dee2e6","#1d2327",2)+Ci(588,231,12,"#fff","#1d2327",2)+strz(556,226,528,226,CZ,4)
b+=N(190,96,1)+N(290,220,2)+N(462,176,3)+N(60,190,4)+N(588,192,5)
jeden("n-cisza","Pięć dróg hałasu w domu",b,["Kroki: przez strop do pokoju niżej. Pomaga podłoga oddzielona od stropu i ścian.","Rozmowy i telewizor: przez cienką ścianę, drzwi i gniazdka po obu stronach.","Woda i ścieki: przez rury w ścianie sypialni.","Ulica: głównie przez okna i szczeliny wokół nich.","Urządzenia: pompa ciepła, wentylacja, pralka. Drgania wędrują po konstrukcji."],300)
# 3 zima
def et(x,k):
    o=R(x,190,140,60,"grunt")+R(x+20,180,12,50,"beton")+R(x+108,180,12,50,"beton")
    if k==0: o+=R(x+14,170,112,10,"#74c0fc")+R(x+4,196,14,40,"#ffc9de")+R(x+122,196,14,40,"#ffc9de")
    if k>=1: o+=R(x+20,110,12,72,"mur")+R(x+108,110,12,72,"mur")
    if k==1: o+=R(x+14,102,112,10,"#74c0fc")
    if k>=2: o+=P([(x+6,112),(x+70,60),(x+134,112)],"dach")+R(x+20,130,12,28,"#e7f5ff" if k==2 else "#a5d8ff","#1864ab",2)
    if k==3: o+=strz(x+44,150,x+86,150,ZI,3)
    return o
b="".join(et(14+156*i,i) for i in range(4))+"".join(T(84+156*i,34,s,"m b","middle") for i,s in enumerate(("stan zero","mury bez dachu","dach, bez okien","zamknięty")))+"".join(R(24+156*i,264,120,12,c,"none",0) for i,c in enumerate(("#fab005","#e03131","#2b8a3e","#2b8a3e")))+"".join(N(84+156*i,220,i+1) for i in range(4))
jeden("n-zima","Na którym etapie przerwać budowę na zimę",b,["Stan zero: można, jeśli fundament jest ocieplony, zaizolowany, obsypany i przykryty.","Mury bez dachu: najgorszy moment. Woda wchodzi w mur od góry i zamarza.","Dach gotowy, otwory osłonięte: zwykle najlepszy moment. Powietrze ma przepływać.","Dom z oknami: też dobrze, ale musi być wietrzony, bo mury oddają wodę."],290)
# 4 bez barier
b=R(40,20,560,270,"#495057")+R(54,34,532,242,"#fff","none",0)+R(230,34,10,150,"#495057")+R(240,174,346,10,"#495057")+Ci(410,104,66,"#d3f9d8",ZI,3)+dim(344,104,476,104,"150",0,-8)+R(270,174,74,10,"#fff","none",0)+dim(270,196,344,196,"90",0,22)
b+=R(500,40,80,124,"#e7f5ff","#1864ab",2)+Ci(540,130,7,"#fff","#1864ab",2)+Ln(576,60,576,120,"#e8590c",6)+R(256,40,44,56,"#fff","#1d2327",2)+Ln(310,44,310,92,"#e8590c",6)+R(100,276,74,14,"#fff","none",0)+dim(100,262,174,262,"90",0,-10)
b+=R(70,60,130,100,"#fff9db","#1d2327",2)+N(136,110,5)+N(74,236,1)+N(220,232,2)+N(410,142,3)+N(526,70,4)
b=b.replace(N(220,232,2),N(376,222,2))
jeden("n-bez-barier","Parter wygodny na lata (cm)",b,["Wejście bez wysokiego progu, o szerokości przejścia 90.","Drzwi do łazienki: 90 w świetle, otwierane na zewnątrz lub przesuwne.","Wolne koło o średnicy 150: miejsce na zawrócenie wózkiem albo na pomocną osobę.","Prysznic bez brodzika. Pomarańczowe kreski: wzmocnienie w ścianie na przyszłe uchwyty.","Pokój na parterze, dziś gabinet, kiedyś sypialnia."],300)
# 5 zwierzęta
b=R(0,240,640,60,"grunt")+dw(190,96,260,76,40)+R(190,96,260,144,"#fff9db","#495057",3)+okn(230,140,44,50)+drz_(350,170,40,70)+R(300,40,20,30,"#adb5bd","#495057",2)+R(186,232,268,10,"#ffc9de")+R(420,130,22,14,"#dee2e6","#1d2327",2)
b+=kolo(160,98,17)+kolo(310,36,17)+kolo(196,238,16)+kolo(431,137,17)+kolo(252,166,34)+Ln(120,98,142,98)+N(106,98,1)+N(352,26,2)+N(140,216,3)+N(486,130,4)+N(214,206,5)+Ci(560,90,30,"#69a84f",ZI,2)+Ln(560,120,560,240,"#8d5a2b",7)+Ln(560,74,456,60,"#8d5a2b",5)+N(520,50,6)
jeden("n-zwierzeta","Którędy zwierzęta wchodzą do domu",b,["Okap: szczeliny pod dachówką i w podbitce. Metalowa siatka lub grzebień.","Kalenica i otwory w dachu.","Dół ocieplenia: bez listwy i siatki mysz wchodzi pod styropian.","Kratki i czerpnie: siatka, która nie dławi powietrza.","Okna: moskitiera. Prowadnice zaplanuj przed elewacją.","Gałąź nad dachem to most dla kuny. Przytnij ją."],300)
# 6 wysokości w łazience i kuchni
b=R(0,270,640,20,"#8a6a45")+"".join(Ln(40,270-y*1.05,620,270-y*1.05,"#e9ecef",1.5)+T(34,274-y*1.05,str(y),"m","end") for y in(50,100,150,200))
def pt(x,h,c): return Ci(x,270-h*1.05,9,c,"#1d2327",2)
b+=R(76,181,90,14,"#fff","#495057",3)+pt(108,55,"#fff")+pt(134,55,CZ)+pt(121,53,"#8d5a2b").replace("9","9")+R(210,220,70,34,"#fff","#495057",3)+pt(245,22,"#8d5a2b")+R(330,60,4,210,"#1864ab")+pt(380,115,CZ)+pt(400,115,NI)+pt(390,2,"#8d5a2b")+R(480,175,120,10,"#495057")+R(480,185,120,85,"#fff3bf","#495057",2)+pt(515,55,CZ)+pt(535,55,NI)+pt(560,42,"#8d5a2b")
b=b.replace(pt(108,55,"#fff"),pt(100,60,CZ)).replace(pt(134,55,CZ),pt(142,60,NI))
b+=N(121,150,1)+N(245,196,2)+N(390,120,3)+N(540,150,4)
jeden("n-wysokosci-wody","Gdzie w ścianie wychodzą rury (cm)",b,["Umywalka: odpływ na wysokości ok. 50–60. Rura 40 mm.","Toaleta: wysokość wyznacza stelaż. Rura 100–110 mm.","Prysznic: bateria ok. 110–130 nad podłogą, odpływ w podłodze. Rura 50 mm.","Zlew: odpływ ok. 35–50, zawory wody 50–60. Rura 50 mm.","Czerwona kropka: ciepła woda, niebieska: zimna, brązowa: odpływ. Licz od gotowej podłogi, a wymiary potwierdź w karcie urządzenia."],290)
# 7 przepływy
b=R(20,20,600,260,"#fff","#495057",5)+Ln(320,20,320,280,"#495057",4)+Ln(320,150,620,150,"#495057",4)+Ln(170,20,170,150,"#495057",4)+Ln(20,150,240,150,"#495057",4)+Ln(470,150,470,280,"#495057",4)
for x,y,n,v,c in ((95,60,"sypialnia","60",NI),(245,60,"pokój","30",NI),(150,190,"salon","60",NI),(470,60,"kuchnia","70",CZ),(395,190,"łazienka","50",CZ),(545,190,"WC","30",CZ)):
    b+=T(x,y,n,"o b","middle")+T(x,y+28,v+" m³/h","o b","middle",f'style="fill:{c}"')+(strz(x,y+72,x,y+38,CZ,6) if c==CZ else strz(x,y+38,x,y+72,NI,6))
jeden("n-przeplywy","Ile powietrza na godzinę",b,["Niebieskie: świeże powietrze do pokoi, po 30 m³ na godzinę na osobę.","Czerwone: zużyte powietrze z kuchni, łazienki i toalety.","Suma ma się zgadzać: tutaj 150 nawiewu i 150 wywiewu. W typowym domu jest to 200–250 m³/h.","Pod drzwiami musi zostać szczelina, inaczej powietrze nie przejdzie."],290)
