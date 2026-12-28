"""Umowa, płatności, porównanie ofert, ilości materiału na dom i zagadki „znajdź błąd”."""
from rys_auto import *
from rys_slowa import slowa,g,o,G,H,HS,ZM,okno
WE="#ffec99";WS="#f08c00"
# 1. umowa
L=["1  Zakres: lista robót","2  Czego nie ma w cenie","3  Cena: netto czy brutto","4  Daty, a nie „wiosną”","5  Płatność po odbiorze","6  Kaucja na usterki","7  Kary po obu stronach","8  Zmiany tylko na piśmie"]
b=R(20,10,600,300,"#fff",SZ,3)+T(320,40,"UMOWA","t","middle")
for i,t in enumerate(L):
    x=36+(i%2)*292;y=56+(i//2)*60; b+=R(x,y,276,48,JZ,ZI,2)+T(x+12,y+30,t,"o b")
jeden("f-umowa","Osiem rzeczy, które muszą być w umowie",b,["Projekt i lista robót to załączniki. Podpisujecie także je.","Brakuje któregoś punktu? Poproś o dopisanie, zanim podpiszesz.","Podpisy obu stron na każdej stronie, po jednym egzemplarzu."],318)
# 2. płatności
b=""
for k,(x0,t,c,pr,za) in enumerate([(10,"Dobrze",ZI,[20,35,55,80,100],[0,20,35,55,80]),(330,"Źle",CZ,[5,20,40,55,70],[40,60,75,90,100])]):
    b+=T(x0+150,28,t,"t","middle")+Ln(x0+20,250,x0+296,250,SZ,3)
    for i in range(5):
        x=x0+28+i*54; b+=R(x,250-pr[i]*2,22,pr[i]*2,"#adb5bd",SZ,1.5)+R(x+22,250-max(za[i]*2,2),22,max(za[i]*2,2),H if k==0 else "#ff8787",HS if k==0 else CZ,1.5)+T(x+22,272,str(i+1),"n","middle")
b+=R(120,288,20,18,"#adb5bd",SZ,1.5)+T(148,303,"co już stoi","o")+R(330,288,20,18,H,HS,1.5)+T(358,303,"ile zapłacono","o")
jeden("f-platnosci","Pieniądze nie mogą wyprzedzać budowy",b,["Dobrze: słupek pieniędzy jest zawsze niższy niż słupek pracy.","Źle: gdy firma zniknie, tracisz to, co wpłaciłeś na zapas.","Cyfry 1–5 to kolejne etapy budowy."],316)
# 3. oferty
sk=1.35;b=""
def slup(x,seg,tot,naz):
    s="";y=330
    for v,c,st,t in seg:
        h=v*0.72; y-=h; s+=R(x,y,150,h,c,st,2)+(T(x+75,y+h/2+6,t,"n","middle") if h>15 else "")
    return s+T(x+75,y-10,tot,"t","middle")+T(x+75,356,naz,"o b","middle")
b+=slup(90,[(318,"#a5d8ff",NB,"cena z kartki 318"),(25,WE,WS,"VAT 25"),(39,"#ff8787",CZ,"braki 39")],"382 tys. zł","Oferta A")
b+=slup(390,[(356,"#a5d8ff",NB,"cena z kartki 356"),(9,"#ff8787",CZ,"")],"365 tys. zł","Oferta B")
b+=T(552,72,"braki 9","n")
jeden("f-oferty","Dwie oferty: tańsza okazała się droższa",b,["Na kartce oferta A była tańsza o 38 tys. zł.","A podała cenę bez VAT i pominęła pięć prac.","Po wyrównaniu tańsza jest oferta B, o około 17 tys. zł."],368)
# 4. ilości
def bet(x,y): return R(x,y+14,26,20,"#74c0fc",NB,1.5)+P([(x+28,y+30),(x+34,y+4),(x+58,y),(x+72,y+12),(x+70,y+30)],G,SZ,1.5)+Ci(x+14,y+36,6,SZ)+Ci(x+48,y+36,6,SZ)+Ci(x+62,y+36,6,SZ)
def pal(x,y,c,s): return R(x,y,26,22,c,s,1.5)+R(x-1,y+22,28,5,"#c9a27a","#5c3d1e",1)
def wor(x,y): return R(x,y,14,22,"#f1f3f5",SZ,1.5)
rz=[("Beton: ok. 42 m³","<g transform='translate(250 4) scale(.8)'>"+"".join(bet(i*78,0) for i in range(6))+"</g>"),("Bloczki: ok. 1 100 sztuk","".join(pal(250+(i%12)*31,(i//12)*32-8,"#e9ecef","#868e96") for i in range(23))),("Dachówka: ok. 1 800 sztuk","".join(pal(250+i*34,8,"#e8590c","#7a2e12") for i in range(8))),("Drewno na dach: ok. 7 m³","".join(R(250+(i%2)*160,4+(i//2)*11,150,8,"#c9a27a","#5c3d1e",1) for i in range(8))),("Styropian na ściany: 31 m³","".join(R(250+i*24,2,20,44,WE,WS,1.5) for i in range(15))),("Tynk: ok. 4 tony","".join(wor(250+(i%20)*18,(i//20)*25) for i in range(40))),("Podłogówka: ok. 900 m rury",Pa("M250 6 H610 V20 H250 V34 H610 V48 H250",CZ,5))]
b=""
for i,(t,s) in enumerate(rz):
    y=8+i*66; b+=R(4,y-2,632,60,"#f8f9fa" if i%2 else "#fff","#dee2e6",1)+T(12,y+34,t,"n")+f'<g transform="translate(6,{y+6})">{s}</g>'
jeden("f-ilosci","Ile materiału idzie na dom 122 m²",b,["Każdy samochód to około 7 m³ betonu, każda paleta to jeden kwadrat.","To skala, a nie lista zakupów. Dokładne ilości są w projekcie."],478)
# 5. zagadki
gr=R(0,120,308,50,ZM,"none",0)
slowa("z-zagadki","Znajdź błąd: sześć zagadek",[
("Zagadka 1",g(50,40,208,100)+gr+R(50,40,208,100,"none","#868e96",2)+Pa("M62 136 H246",SZ,7)+Pa("M62 60 H246",SZ,7)+Pa("M76 60 V136 M154 60 V136 M232 60 V136",SZ,3),"Ława przed betonem. Co jest nie tak z prętami?"),
("Zagadka 2",g(20,14,40,142)+R(60,14,110,142,WE,WS,2)+R(54,14,7,142,"#4dabf7",NB,2)+R(170,14,14,142,"#fff","#868e96",2)+T(236,60,"pokój","m b","middle")+T(246,106,"folia jest","n","middle")+T(246,126,"niebieska","n","middle"),"Poddasze. Czy folia paroszczelna jest z dobrej strony?"),
("Zagadka 3",g(20,20,268,14)+Pa("M40 96 L262 76",SZ,20)+Pa("M40 40 V96",SZ,20)+R(252,60,20,100,G,SZ,2)+T(74,140,"od umywalki","m b","middle")+T(214,140,"pion","m b","middle"),"Rura kanalizacyjna. Dokąd popłynie woda?"),
("Zagadka 4",g(20,10,268,150)+okno+g(104,44,100,20,"#868e96")+Pa("M104 44 H204 V64 H104 Z",SZ,2),"Nadproże nad oknem. Czego mu brakuje po bokach?"),
("Zagadka 5",g(20,110,268,50)+R(20,86,268,24,WE,WS,2)+R(34,62,240,24,G,"#868e96",2)+g(10,20,24,150)+g(274,20,24,150)+T(154,46,"wylewka","m b","middle"),"Wylewka przylega do ścian. Czego zabrakło na brzegach?"),
("Zagadka 6",g(110,20,60,96,"#fff")+R(170,20,40,96,WE,WS,2)+R(0,116,308,54,ZM,"none",0)+g(110,116,60,54)+strz(250,150,176,100,CZ,6)+T(258,40,"zimno","m b","middle"),"Ocieplenie kończy się na ziemi. Którędy ucieka ciepło?"),
])
