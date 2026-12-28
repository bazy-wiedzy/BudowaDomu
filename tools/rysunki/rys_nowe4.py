from rys_jak import *
from rys_mierz import jeden,dim
from rys_nowe2 import box
ZI="#2b8a3e"
# transze
b="";x=[16,140,264,388,512]
for i,(n,h,c,k) in enumerate((("stan zero",40,"#ced4da","#495057"),("surowy|otwarty",80,"#ffd8a8","#d9480f"),("surowy|zamknięty",120,"#ffe066","#e67700"),("deweloper-|ski",165,"#b2f2bb",ZI),("wykończenie",200,"#a5d8ff","#1864ab"))):
    b+=box(x[i],226-h,112,h,"",c,k)+"".join(T(x[i]+56,250+j*20,l,"m b","middle") for j,l in enumerate(n.split("|")))
    if i<4: b+=N(x[i]+118,200,"✓") if 0 else Ci(x[i]+118,206,13,ZI)+f'<text x="{x[i]+118}" y="212" text-anchor="middle" class="b" style="fill:#fff;font-size:17px">✓</text>'
b+=T(20,30,"wypłacona część kredytu","m b")+Pa("M30 180 L190 140 L320 98 L440 54 L600 20","#c92a2a",4,"none")+N(134,30+0*1,1) if 0 else b+T(20,30,"wypłacona część rośnie,","m b")+T(20,52,"odsetki razem z nią","m b")
jeden("f-transze","Bank płaci za to, co już stoi",b,["Najpierw etap, potem kontrola (zielony znak), dopiero wtedy następna wypłata.","Między fakturą a przelewem z banku mija czas. Potrzebujesz własnej gotówki na ten okres.","W czasie budowy zwykle płacisz tylko odsetki od wypłaconej części. Pełna rata przychodzi po budowie."],285)
# skarpa
g="M0 40 L170 80 L170 200 L430 200 L430 236 L640 280 V310 H0Z"
b=Pa(g,"#7a5a34",2,"url(#grunt)") if "grunt" in open('rys.py').read() else ""
b+=R(180,196,250,18,"beton")+R(180,96,250,100,"#e7f5ff","#495057",4)+R(180,10,250,86,"#fff","#495057",4)+R(366,120,50,76,"#8a5a2b","#495057",2)+R(210,34,60,40,"#d0ebff","#1864ab",3)+R(330,34,60,40,"#d0ebff","#1864ab",3)
b+=R(170,80,10,116,"#1864ab","none",0)+Ci(158,194,11,"#fff")+Ci(158,194,5,"#1864ab")+strz(60,70,140,150,"#1971c2")+T(24,130,"woda","m b")
b+=R(500,214,18,72,"beton")+strz(560,250,600,264,"#1971c2")
b+=N(286,146,1)+N(200,120,2)+N(130,196,3)+N(509,204,4)+N(90,52,5)
jeden("f-skarpa","Dom wcięty w stok",b,["Dolny poziom: od strony doliny ma normalne drzwi i okna.","Ściana od stoku trzyma ziemię. Musi być policzona i mieć mocną izolację.","Drenaż na dole tej ściany odbiera wodę płynącą po stoku.","Mur oporowy trzyma nasyp lub taras. Też potrzebuje odpływu wody.","Powyżej domu zrób rów lub zagłębienie, które odprowadzi deszcz na boki."],310)
# słaby grunt
b=""
for i,(n) in enumerate(("wymiana gruntu","mocna płyta","pale")):
    X=12+208*i; b+=R(X,96,200,70,"#6b4f2a","#3d2b12",1.5)+R(X,166,200,90,"#d9b36c","#8a5a2b",1.5)+R(X+40,44,120,44,"#fff","#495057",3)+Pa(f"M{X+30} 44 L{X+100} 12 L{X+170} 44Z","#7a2e12",2,"#c0562f")+T(X+100,280,n,"o b","middle")
    if i==0: b+=P([(X+18,96),(X+182,96),(X+160,166),(X+40,166)],"#f1d38a","#8a5a2b",2)+R(X+36,86,128,12,"beton")
    if i==1: b+=R(X+20,86,160,24,"beton")+"".join(strz(X+k,114,X+k,140,"#c92a2a",3) for k in(40,80,120,160))
    if i==2: b+=R(X+34,86,132,14,"beton")+"".join(R(X+k,100,14,104,"beton") for k in(42,93,144))
    b+=N(X+20,60,i+1)
jeden("f-slaby-grunt","Słaby grunt: trzy sposoby",b,["Słabą ziemię wywozi się, a w jej miejsce ubija piasek warstwami. Dobre, gdy słaba warstwa jest płytka.","Gruba, mocno zbrojona płyta rozkłada ciężar domu na dużą powierzchnię.","Pale przechodzą przez słabą warstwę i opierają dom na mocnym gruncie głębiej."],296)
# 70 m2
b=R(0,238,640,40,"grunt")+R(30,70,230,150,"#fff","#1864ab",4)+T(145,140,"parter","o b","middle")+T(145,166,"70 m² obrysu","m","middle")+dim(30,56,260,56,"10 m",0,-6)+dim(278,70,278,220,"7 m",34,4)
b+=R(380,150,200,88,"#fff","#495057",4)+P([(366,150),(480,54),(594,150)],"#ffe8cc","#d9480f",4)+R(430,106,100,44,"#fff3bf","#e67700",2)+T(480,134,"ok. 30–35 m²","m b","middle")+T(480,200,"ok. 55–58 m²","m b","middle")+N(48,92,1)+N(400,172,2)+N(414,130,3)
jeden("f-dom70","70 m² na ziemi to nie 70 m² w środku",b,["Limit liczy się po zewnętrznym obrysie ścian. Taras i okap licz według wyjaśnień projektanta.","Po odjęciu grubości ścian na parterze zostaje mniej niż 60 m².","Poddasze daje dodatkowe pokoje. Liczby są orientacyjne i zależą od skosów."],280)
