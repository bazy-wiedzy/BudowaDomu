"""Rysunki do działów 68-73: automatyka domu."""
from rys_jak import *
from rys_mierz import jeden,dim
ZI,CZ,NB,ZO,SZ="#2b8a3e","#c92a2a","#1971c2","#e8590c","#495057"
JZ,JN,JO,JP="#d3f9d8","#d0ebff","#ffe8cc","#e5dbff"
def kar(x,y,w,h,s,c="#fff",st=SZ,k="o b"):
    L=s.split("|");y0=y+h/2+6-11*(len(L)-1)
    return R(x,y,w,h,c,st,2)+"".join(T(x+w/2,y0+22*i,l,k,"middle") for i,l in enumerate(L))
# 1. jak działa
b=kar(20,30,170,52,"przycisk",JN)+kar(20,104,170,52,"czujnik",JN)+kar(20,178,170,52,"telefon",JN)
b+=kar(246,88,148,84,"centrala|(mózg)",'#fff3bf')
b+=kar(450,30,170,52,"światło",JZ)+kar(450,104,170,52,"rolety",JZ)+kar(450,178,170,52,"ogrzewanie",JZ)
for y in(56,130,204): b+=strz(192,y,242,130+(y-130)*.35,NB,4)+strz(398,130+(y-130)*.35,446,y,ZI,4)
b+=Pa("M105 26 C200 -4 440 -4 535 26",CZ,3,"none",'stroke-dasharray="8 6"')
b+=N(200,30,1)+N(320,72,2)+N(436,30,3)+N(320,18,4)
jeden("a-jak-dziala","Z czego składa się automatyka",b,["Wejścia: coś zauważa zmianę albo Ty naciskasz przycisk.","Centrala sprawdza zasadę: „jeśli jest ciemno i ktoś idzie, włącz lampę”.","Wyjścia: małe przekaźniki włączają światło, roletę lub zawór.","Najważniejsza droga: zwykły przycisk działa także bez centrali."],250)
# 2. warto / wygoda / hobby
def kol(x,c,st,t,l): return R(x,14,200,316,c,st,3)+T(x+100,44,t,"t","middle")+"".join(T(x+100,78+27*i,s,"o","middle") for i,s in enumerate(l))
b=kol(12,JZ,ZI,"Warto mieć",["czujki dymu i czadu","czujniki zalania","zawór wody","rolety na słońce","„wyłącz wszystko”","światło w korytarzu","brama z telefonu","ciepło pokojami","kable na przyszłość"])
b+=kol(220,JN,NB,"Wygoda",["sceny świetlne","ściemnianie","zamek na kod","czujnik obecności","wideodomofon","pomiar prądu","podlewanie ogrodu","sterowanie głosem","jedna aplikacja"])
b+=kol(428,JP,"#7048e8","Hobby",["własny serwer","tablety na ścianach","własne czujniki","wykresy wszystkiego","światła w kolorach","głos bez chmury","muzyka w strefach","sztuczna inteligencja","ceny prądu na żywo"])
jeden("a-warto-wygoda-hobby","Co warto mieć, a co jest hobby",b,["Zielone: chroni dom albo oszczędza czas każdemu domownikowi.","Niebieskie: miłe na co dzień, można dodać po przeprowadzce.","Fioletowe: dla osoby, która lubi to ustawiać i naprawiać."],344)
# 3. koszty
W0=[("kable i puszki na przyszłość",2,6,JZ,ZI),("rozsądny zestaw bez kucia",4,8,JZ,ZI),("bezprzewodowo, cały dom",8,25,JN,NB),("Loxone, 150 m²",20,60,JO,ZO),("Grenton, 130 m²",43,60,JO,ZO),("KNX, 150 m²",35,110,JO,ZO)]
b="".join(Ln(230+3.5*v,20,230+3.5*v,286,"#ced4da",1.5)+T(230+3.5*v,306,str(v),"m","middle") for v in(0,20,40,60,80,100))
for i,(n,a,z,c,s) in enumerate(W0): b+=T(220,48+44*i,n,"m b","end")+R(230+3.5*a,28+44*i,3.5*(z-a),30,c,s,2.5)+(T(236+3.5*z,49+44*i,f"{a}–{z}","o b") if z<100 else T(230+3.5*(a+z)/2,49+44*i,f"{a}–{z}","o b","middle"))
jeden("a-koszty","Ile kosztuje automatyka, tys. zł",b,["Pomarańczowe i niebieski: widełki z ofert i poradników. Zielone: nasz szacunek.","Szeroki pasek oznacza, że o cenie decyduje zakres, a nie marka."],320)
# 4. trzy budowy systemu
b=""
for x,t in((8,"przewodowy"),(219,"bezprzewodowy"),(430,"mieszany")): b+=R(x,14,202,226,"#fff",SZ,2)+T(x+101,38,t,"o b","middle")
def cen(x,y): return R(x-24,y-16,48,32,'#fff3bf',SZ,2)+T(x,y+6,"C","o b","middle")
def pk(x,y,c=JN): return Ci(x,y,13,c,SZ,2)
for (x,y) in((36,90),(36,150),(36,210),(182,90),(182,150),(182,210)): b+=Pa(f"M109 {130} L{x} {y}",ZO,3)+pk(x,y)
b+=cen(109,130)
def fala(x1,y1,x2,y2): return Ln(x1,y1,x2,y2,NB,2.5,'stroke-dasharray="4 6"')
pp=[(250,80),(300,190),(248,200),(390,80),(396,150),(370,214)]
b+=fala(320,130,250,80)+fala(320,130,300,190)+fala(300,190,248,200)+fala(320,130,390,80)+fala(390,80,396,150)+fala(300,190,370,214)+"".join(pk(*q) for q in pp)+cen(320,130)
for (x,y) in((458,90),(458,150),(458,210)): b+=Ln(531,130,x,y,ZO,3)+pk(x,y)
for (x,y) in((604,90),(604,150),(604,210)): b+=fala(531,130,x,y)+pk(x,y)
b+=cen(531,130)+N(150,60,1)+N(284,66,2)+N(500,64,3)
jeden("a-trzy-budowy","Trzy sposoby połączenia urządzeń",b,["Kabel od każdego punktu do rozdzielnicy. Najpewniej, ale tylko przed tynkami.","Radio. Urządzenia na prądzie podają sygnał dalej, bateryjne nie.","Kable tam, gdzie liczy się pewność, radio tam, gdzie coś dojdzie później."],250)
# 5. gwiazda a tradycyjnie
b=R(8,10,306,240,"#fff",SZ,2)+T(161,36,"zwykła instalacja","o b","middle")+R(326,10,306,240,"#fff",SZ,2)+T(479,36,"pod automatykę","o b","middle")
def lam(x,y): return Ci(x,y,13,"#ffe066",SZ,2)
def lac(x,y): return R(x-12,y-14,24,28,"#fff",SZ,2)+Ln(x,y-7,x,y+7,SZ,3)
b+=R(24,150,44,80,"#dee2e6",SZ,2)+T(46,246 if 0 else 142,"tablica","m b","middle")
b+=Pa("M68 190 H280 M130 190 V110 M210 190 V110 M280 190 V110 M130 96 V72 M210 96 V72 M280 96 V72",ZO,4)+"".join(lac(x,110)+lam(x,64) for x in(130,210,280))
b+=R(342,110,64,124,"#dee2e6",SZ,2)+T(374,102,"tablica","m b","middle")+"".join(R(350,120+27*i,48,20,JO,ZO,1.5) for i in range(4))
for i,x in enumerate((452,524,596)): b+=Pa(f"M398 {130+27*i} H{428+22*i-6*i} V{186 if 0 else 78+0*i} H{x-14}",ZO,3) if 0 else Pa(f"M398 {130+20*i} H{x} V78",ZO,3)+lam(x,64)
for i,x in enumerate((452,524,596)): b+=Pa(f"M398 {198+8*i} H{x+16} V{190}","none",0)+lac(x,222)
b+=Pa("M398 200 H596 M452 200 V208 M524 200 V208 M596 200 V208",NB,3)
b+=N(168,222,1)+N(424,112,2)+N(424,182,3)+N(374,222,4)
jeden("a-dwa-okablowania","Dwa sposoby prowadzenia przewodów",b,["Prąd idzie z łącznika prosto do lampy. Tanio, a moduł zmieści się w puszce.","Każda lampa ma własny przewód aż do rozdzielnicy.","Łączniki tylko wysyłają sygnał cienkim kablem.","Sterowniki stoją razem w dużej rozdzielnicy. Łatwo je wymienić."],260)
# 6. puszka
b=R(0,0,230,270,"mur")+R(230,0,18,270,"#e9ecef",SZ,1.5)+R(110,70,138,130,"#fff",NB,4)
b+=R(130,92,62,86,"#343a40","#1d2327",2)+T(161,140,"moduł","m b","middle",'style="fill:#fff"')+R(204,82,40,106,"#dee2e6",SZ,2)+R(248,66,14,138,"#fff",SZ,2)
for i,(c,t) in enumerate((("#7b4a1e","L"),(NB,"N"),("#66a80f","PE"),("#212529","do lampy"))): b+=Pa(f"M{20+22*i} 0 V{100+16*i} H130",c,5)
b+=dim(112,226,246,226,"min. 60 mm",0,26)
b+=T(290,50,"brązowy: faza (L)","o")+R(420+160,36,40,10,"#7b4a1e","none",0)+T(290,84,"niebieski: neutralny (N)","o")+R(580,70,40,10,NB,"none",0)+T(290,118,"zielono-żółty: ochronny","o")+R(580,104,40,10,"#66a80f","none",0)+T(290,152,"czarny: do lampy","o")+R(580,138,40,10,"#212529","none",0)
b+=kar(290,180,330,66,"Podłącza elektryk|przy wyłączonym prądzie",'#ffe3e3',CZ)
b+=N(161,56,1)+N(74,226,2)+N(224,214 if 0 else 56,3)
jeden("a-puszka","Puszka gotowa na automatykę",b,["Mały moduł chowa się za zwykłym łącznikiem.","Bez niebieskiego przewodu N większość modułów nie ruszy. Dołóż go wszędzie.","Głęboka puszka mieści łącznik, moduł i złączki."],270)
# 7. co działa przy awarii
K=[("brak internetu",["tak","tak","tak","nie"]),("awaria centrali",["tak","nie","nie","nie"]),("brak prądu",["nie","nie","nie","nie"])]
b="".join(T(252+104*i,34,t,"m b","middle") for i,t in enumerate(("łącznik","sceny","czujniki","telefon")))
for j,(n,v) in enumerate(K):
    y=52+62*j; b+=T(18,y+34,n,"o b")
    for i,s in enumerate(v): b+=R(204+104*i,y,96,52,JZ if s=="tak" else "#ffe3e3",ZI if s=="tak" else CZ,2)+T(252+104*i,y+33,s,"o b","middle")
jeden("a-awaria","Co ma działać, gdy coś się zepsuje",b,["Tak wygląda dobrze zrobiony dom z lokalną centralą.","Jeśli bez internetu gaśnie światło, system jest źle dobrany.","Bez prądu brama, zamek i drzwi muszą dać się otworzyć ręcznie."],248)
# 8. dzień
G=[("6.30","rolety w górę,|cieplej w łazience"),("8.00","„wychodzę”:|wszystko gaśnie"),("13.00","rolety od południa|w dół, gdy upał"),("18.00","powrót: brama|i światło podjazdu"),("22.30","„dobranoc”:|drzwi, brama, ciszej"),("3.00","słabe światło|w drodze do łazienki")]
b=""
for i,(g,t) in enumerate(G):
    x=10+210*(i%3);y=12+136*(i//3);c=['#fff3bf',JZ,'#ffe8cc',JN,JP,'#dbe4ff'][i]
    b+=R(x,y,200,124,c,SZ,2)+T(x+100,y+42,g,"t","middle")+"".join(T(x+100,y+76+24*k,s,"o","middle") for k,s in enumerate(t.split("|")))
jeden("a-dzien","Jeden dzień w domu z automatyką",b,["Sześć prostych zasad daje większość wygody.","Każdą z nich można wyłączyć zwykłym przyciskiem."],284)
# 9. czujnik ruchu a obecności
b=R(8,10,306,220,"#fff",SZ,2)+R(326,10,306,220,"#fff",SZ,2)+T(161,38,"czujnik ruchu","o b","middle")+T(479,38,"czujnik obecności","o b","middle")
def czl(x,y,c): return Ci(x,y,12,c,SZ,2)+R(x-12,y+13,24,42,c,SZ,2)+R(x-12,y+50,38,12,c,SZ,2)+R(x+16,y+56,10,34,c,SZ,2)
for x0,c,sw in((8,"#ced4da",0),(326,"#74c0fc",1)):
    b+=P([(x0+34,62),(x0+270,120),(x0+270,226),(x0+90,226)],"#e7f5ff" if not sw else "#d3f9d8","none",0)+R(x0+20,50,26,22,"#343a40")+czl(x0+170,120,c)+R(x0+152,184,30,36,"#c9a27a",SZ,1.5)+Ci(x0+264,74,15,"#868e96" if not sw else "#ffe066",SZ,2)
b+=T(272,112,"gaśnie","o b","middle")+T(590,112,"świeci","o b","middle")+N(70,56,1)+N(388,56,2)
jeden("a-ruch-obecnosc","Dlaczego światło gaśnie, gdy siedzisz",b,["Widzi tylko ruch. Dobry do korytarza, garderoby i na schody.","Radar wyczuwa nawet oddech. Dobry do łazienki, biura i salonu."],240)
# 10. energia
b=kar(20,20,150,60,"panele",'#fff3bf')+kar(20,170,150,60,"sieć",'#dee2e6')+kar(245,86,150,78,"sterownik|energii",JP,"#7048e8")
b+=kar(470,10,156,48,"1. dom",JZ,ZI)+kar(470,70,156,48,"2. ciepła woda",JZ,ZI)+kar(470,130,156,48,"3. magazyn",JN,NB)+kar(470,190,156,48,"4. samochód",JN,NB)
b+=strz(172,56,241,106,ZO,5)+strz(172,196,241,146,SZ,5)+"".join(strz(399,125+(y-125)*.3,466,y,ZI,4) for y in(34,94,154,214))
b+=N(206,60,1)+N(206,196,2)+N(320,70,3)
jeden("a-energia","Kto dostaje prąd jako pierwszy",b,["W południe prąd z dachu idzie najpierw na bieżące potrzeby domu.","Gdy słońca brakuje, dom kupuje prąd, najlepiej w tańszych godzinach.","Sterownik pilnuje kolejności i nie pozwala włączyć wszystkiego naraz."],250)
# 11. hobby: serwer
b=R(8,10,624,250,"#fff",SZ,2)+kar(236,96,168,76,"mały komputer|w domu",'#fff3bf')
b+=kar(24,28,150,52,"router",'#dee2e6')+kar(24,108,150,52,"kopia danych",JZ,ZI)+kar(24,188,150,52,"zasilacz UPS",JZ,ZI)
b+=kar(466,28,150,52,"czujniki radiowe",JN,NB,"m b")+kar(466,108,150,52,"moduły ścienne",JN,NB,"m b")+kar(466,188,150,52,"pompa, falownik",JN,NB,"m b")
b+="".join(Ln(176,y,234,134+(y-134)*.4,SZ,3) for y in(54,134,214))+"".join(Ln(406,134+(y-134)*.4,464,y,NB,3,'stroke-dasharray="5 5"') for y in(54,134,214))
b+=N(320,82,1)+N(200,30,2)+N(190,108,3)+N(190,236,4)+N(440,30,5)
jeden("a-serwer","Domowy serwer automatyki",b,["Na komputerze działa darmowy program, na przykład Home Assistant.","Podłącz go kablem do routera, nie przez Wi-Fi.","Kopia zapasowa trafia poza ten komputer, codziennie i sama.","Zasilacz awaryjny chroni dysk przy zaniku prądu.","Do urządzeń radiowych potrzebny jest odbiornik USB za ok. 100–200 zł."],270)
# 12. rozmieszczenie w domu
b=Pa("M60 90 L320 6 L580 90Z","#7a2e12",3,"#c0562f")+R(84,90,472,170,"#fff",SZ,5)+R(84,172,472,10,"beton")+Ln(300,90,300,172,SZ,4)+Ln(220,182,220,260,SZ,4)+Ln(430,182,430,260,SZ,4)+R(0,260,640,20,"grunt")
b+=T(190,140,"sypialnia","o","middle")+T(470,140,"łazienka","o","middle")+T(120,226,"technika","m","start")+T(300,232,"salon","o","middle")+T(490,232,"garaż","o","middle")
b+=R(562,196,8,62,"#495057")
b+=N(250,104,1)+N(520,156,2)+N(110,200,3)+N(112,246,4)+N(326,104,5)+N(404,200,6)+N(560,180,7)+N(320,50,8)
jeden("a-gdzie-co","Gdzie co zamontować",b,["Czujka dymu na suficie, przy drodze do sypialni.","Czujnik zalania przy pralce, brodziku i toalecie.","Rozdzielnica i centrala razem, z internetem po kablu.","Zawór wody z siłownikiem zaraz za wodomierzem.","Czujnik wilgotności, który włącza wentylację.","Czujnik temperatury na ścianie wewnętrznej, z dala od słońca.","Brama: napęd, czujnik zamknięcia i ręczne odblokowanie.","Pogodynka na dachu: słońce, wiatr, deszcz."],280)
