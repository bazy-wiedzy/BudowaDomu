from rys_jak import *
import math
# słońce: Polska, ok. 52°N -> lato 61°, zima 15°
def dm(x,lato):
    g=250; o=R(x,g,320,50,"ziel","none",0)+R(x+150,110,150,g-110,"#fff9db","#495057",0)+R(x+288,100,14,g-100,"mur")+R(x+150,96,152,14,"beton")+R(x+90,92,212,10,"dach")+R(x+150,g-6,150,8,"panel")+Ln(x+150,112,x+150,g-6,"#1971c2",5)
    a=math.radians(61 if lato else 15); ca,sa=math.cos(a),math.sin(a)
    if lato:
        for tx_ in (100,125,150): o+=strz(tx_+x-60*ca/sa if False else x+tx_-ca*74,92-sa*74+0,x+tx_,90,"#f08c00",4)
        y=102+(60)*math.tan(a); o+=strz(x+90-ca*40,102-sa*40,x+90+ca*(g-102)/sa,g,"#f08c00",3)
        o+=slon(x+44,28,18)
    else:
        for y0 in (150,185,220):
            L=min(130,(g-8-y0)/math.tan(a)) if y0<240 else 0
            o+=strz(x+20,y0-130*math.tan(a),x+150+L,y0+L*math.tan(a),"#f08c00",4)
        o+=slon(x+30,96,18)
    return o+czl(x+240,g-4)
jeden("jak-slonce","Słońce latem i zimą",R(0,0,640,300,"#eef5fa","none",0)+'<clipPath id="sl0"><rect width="318" height="300"/></clipPath><clipPath id="sl1"><rect x="322" width="318" height="300"/></clipPath><g clip-path="url(#sl0)">'+dm(0,1)+'</g><g clip-path="url(#sl1)">'+dm(322,0)+'</g>'+R(318,0,4,300,"#fff")+lb(200,40,"lato, południe")+lb(530,40,"zima, południe"),
 ["Latem słońce stoi wysoko, ok. 61° nad horyzontem. Okap zasłania okno od południa.","Zimą stoi nisko, ok. 15°. Promienie wpadają pod okapem i ogrzewają pokój.","Od wschodu i zachodu słońce zawsze świeci nisko. Tam okap nie pomoże, potrzebne są rolety lub żaluzje."])
# przepływ powietrza
def pok(x,w,n,c): return R(x,70,w,170,c,"#495057",6)+lb(x+w/2,100,n)
b=pok(20,190,"sypialnia","#e7f5ff")+pok(210,190,"korytarz","#f8f9fa")+pok(400,220,"łazienka","#ffe3e3")
b+=R(207,190,6,50,"#8d5a2b")+R(397,190,6,50,"#8d5a2b")+R(204,228,12,14,"#fff")+R(394,228,12,14,"#fff")
b+=R(100,56,30,16,"#1971c2")+R(500,56,30,16,"#c92a2a")+strz(115,12,115,54,NI,6)+strz(515,54,515,10,CZ,6)+strz(115,120,115,200,NI,5)+strz(120,235,205,235,NI,5)+strz(222,235,390,235,"#7048e8",5)+strz(410,235,500,150,CZ,5)
jeden("jak-przeplyw","Droga powietrza przez dom",b,["Świeże powietrze wchodzi do sypialni i salonu.","Przechodzi szczeliną pod drzwiami na korytarz.","Zużyte wychodzi w łazience, kuchni i pralni, razem z wilgocią i zapachami.","Zamknij jedno przejście, np. uszczelnij drzwi, a wentylacja w obu pokojach osłabnie."],270)
# przemarzanie
b=R(0,90,640,210,"grunt")+R(0,90,640,100,"#a5d8ff","none",0,'opacity=".55"')+Ln(0,190,640,190,NI,3)
b+=R(90,20,50,130,"mur")+R(76,150,78,30,"beton")+rysa("M110 20 l10 34 l-12 30 l10 60")+strz(115,214,115,184,CZ,7)+lb(115,240,"grunt podnosi ławę","middle","m b")
b+=R(310,20,50,210,"mur")+R(296,230,78,30,"beton")+lb(335,284,"poniżej mrozu","middle","m b")
b+=R(500,96,140,30,"beton")+R(486,126,154,26,"styropian")+R(410,140,80,14,"styropian")+R(520,20,40,76,"mur")+Pa("M400 190 Q440 190 480 160 H640","#1971c2",3)+P([(400,190),(440,188),(484,160),(640,160),(640,192),(400,192)],"grunt","none",0)+lb(540,240,"opaska zatrzymuje mróz","middle","m b")+lb(30,120,"zamarza","start","m b")
jeden("jak-przemarzanie","Co mróz robi z fundamentem",b,["Mokry grunt po zamarznięciu rośnie i podnosi zbyt płytką ławę. Ściana pęka.","Ława poniżej strefy mrozu stoi na gruncie, który nigdy nie zamarza. Głębokość zależy od regionu i podaje ją projekt.","Płyta leży płytko, więc ma opaskę z ocieplenia. Mróz nie dochodzi pod dom."])
# dźwięk
def pod(x,ok):
    o=R(x,120,310,50,"beton")+(R(x,96,310,24,"styropian") if ok else "")+R(x,66 if ok else 90,310,30,"wylewka")+R(x+282,0,28,290,"mur")
    if ok: o+=R(x+272,58,10,62,"#4dabf7")
    o+=czl(x+110,66 if ok else 90)
    for r in ((14,24) if ok else (14,28,42,56)): o+=Pa(f"M{x+110-r} {186 if not ok else 186} a{r} {r} 0 0 0 {2*r} 0",CZ,3 if not ok else 1.5)
    return o+czl(x+110,284)
jeden("jak-kroki","Dlaczego słychać kroki z góry",R(0,284,640,16,"panel")+pod(0,0)+R(312,0,16,300,"#fff")+pod(328,1)+lb(210,40,"głośno")+lb(540,40,"cicho"),
 ["Wylewka leży prosto na stropie i dotyka ściany. Każdy krok uderza w cały dom.","Miękka warstwa pod wylewką i taśma przy ścianie oddzielają podłogę od domu. Mówi się na to podłoga pływająca.","Wystarczy jedno sztywne miejsce, np. zaprawa przy ścianie, i efekt znika."])
# drenaż
b=R(0,70,640,230,"grunt")+R(0,230,640,70,"zwir")+R(430,10,60,240,"bloczek")+R(410,250,100,30,"beton")+R(420,60,10,200,"#111")+P([(340,70),(420,70),(420,270),(362,270)],"zwir")+Pa("M340 70 L362 270 H410","#868e96",4,"none",'stroke-dasharray="7 4"')+Ci(390,252,15,"#fff","#1971c2",5)+krople([(376,100),(396,140),(380,180),(398,214)])+strz(372,254,120,268,NI,7)+R(50,150,64,130,"beton")+R(60,240,44,34,"#4dabf7")+R(56,140,52,10,"#495057")+R(490,226,150,24,"beton")
b+=ZN(1,404,120,560,40)+ZN(2,350,150,290,130)+ZN(3,390,252,290,210)+ZN(4,425,90,560,100)+ZN(5,82,200,180,190)
jeden("jak-drenaz","Jak działa drenaż",b,["Żwir: woda szybko spada w nim w dół.","Tkanina: przepuszcza wodę, a zatrzymuje drobną ziemię, która zapchałaby rurę.","Rura z otworami, ułożona ze spadkiem, nie niżej niż spód ławy.","Izolacja ściany. Drenaż jej nie zastępuje.","Studzienka z odpływem. Bez odpływu drenaż tylko zbiera wodę przy domu."])
# PV dzień
X0,W0,Y0=60,540,230
f=lambda h: X0+h*W0/24
pv=[(h,max(0,math.sin((h-5)/15*math.pi))*180 if 5<=h<=20 else 0) for h in [i/2 for i in range(49)]]
zu=[(0,24),(5,24),(6,40),(7,86),(8,60),(9,34),(15,34),(16,60),(18,110),(20,118),(21,90),(22,46),(24,24)]
b=Pa("M"+" L".join(f"{f(h):.0f} {Y0-v:.0f}" for h,v in pv)+"Z","#f08c00",3,"#ffe066")+Pa("M"+" L".join(f"{f(h):.0f} {Y0-v}" for h,v in zu),"#1971c2",5)+Ln(X0,Y0,X0+W0,Y0,"#495057",3)+"".join(T(f(h),Y0+22,f"{h}:00","m","middle") for h in(0,6,12,18,24))+lb(f(12.5),110,"z paneli")+lb(f(21.6),92,"zużycie domu","middle")
jeden("jak-panele","Panele a zużycie prądu w letni dzień",b,["Żółte pole to prąd z paneli. Najwięcej jest go w południe.","Niebieska linia to zużycie. Rośnie rano i wieczorem, gdy wszyscy są w domu.","Część wspólną zużywasz od razu i to się najbardziej opłaca. Resztę oddajesz do sieci lub do magazynu.","Pranie, zmywarkę i grzanie wody przestaw na południe. Zimą żółte pole jest wielokrotnie mniejsze."],260)
# krzywa grzewcza
X=lambda t: 560-(t+20)*12
YY=lambda w: 230-(w-20)*5
b="".join(Ln(90,YY(w),580,YY(w),"#dee2e6",2)+T(80,YY(w)+6,f"{w}°C","m","end") for w in(20,30,40,50))+Ln(X(20),YY(22),X(-20),YY(52),"#adb5bd",4)+Ln(X(20),YY(22),X(-20),YY(36),CZ,6)+"".join(T(X(t),254,(f"{t}°C" if t>=0 else f"−{-t}°C"),"m","middle") for t in(15,0,-15))+lb(300,54,"za stromo: drogo i duszno","middle","m b")+Ln(330,62,410,YY(43)-4,"#495057",1.5)+lb(440,196,"dobrze ustawiona","middle","m b")+T(320,284,"temperatura na dworze","m b","middle")
jeden("jak-krzywa","Krzywa grzewcza: jak ustawić ogrzewanie",b,["Im zimniej na dworze, tym cieplejsza woda płynie w podłodze. Tę zależność nazywa się krzywą grzewczą.","W domu za zimno tylko w mrozy? Ustaw ją trochę bardziej stromo.","Za ciepło przez cały czas? Przesuń całą linię w dół.","Zmieniaj o mały krok i czekaj dwa dni, bo podłoga reaguje powoli. Liczby na osi to przykład."],300)
