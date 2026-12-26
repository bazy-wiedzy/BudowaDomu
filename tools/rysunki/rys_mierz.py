from rys_pary import *
def jeden(naz,tyt,body,kroki,h=300):
    b,y=legenda(h+72,kroki,1,60); zapisz(naz,tyt,f'<g transform="translate(0 52)"><rect width="{W}" height="{h}" fill="#f4f7f9"/>{body}</g>'+b,y+6,tyt+". "+" ".join(kroki))
def dim(x1,y1,x2,y2,s,dx=0,dy=0,c="#1971c2"): return strz((x1+x2)/2,(y1+y2)/2,x1,y1,c,3)+strz((x1+x2)/2,(y1+y2)/2,x2,y2,c,3)+f'<text x="{(x1+x2)/2+dx}" y="{(y1+y2)/2+dy}" class="o b" text-anchor="middle" stroke="#f4f7f9" stroke-width="6" paint-order="stroke">{s}</text>'
kl=lambda x,y,n: N(x,y,n)
jeden("m-przekatne","Czy pomieszczenie ma kąty proste",
 R(90,30,460,240,"#fff","#495057",16)+dim(100,40,540,260,"A = 7,07 m",-110,-66)+dim(100,260,540,40,"B = 7,07 m",-110,82,"#e8590c"),
 ["Zmierz odległość między przeciwległymi rogami.","Zmierz drugą parę rogów.","Obie liczby takie same? Kąty są proste. Różnica pokazuje, o ile pokój jest skoszony."])
jeden("m-kat-prosty","Kąt prosty bez kątownika",
 R(110,20,24,260,"#adb5bd")+R(110,256,460,24,"#adb5bd")+Ci(134,96,7,"#c92a2a")+Ci(347,256,7,"#c92a2a")+dim(150,250,150,100,"60 cm",44,30)+dim(140,240,344,240,"80 cm",30,-10)+dim(138,98,344,250,"100 cm",52,-14,"#2b8a3e"),
 ["Od rogu odmierz 60 cm na jednej ścianie i zaznacz punkt.","Odmierz 80 cm na drugiej.","Między punktami powinno być dokładnie 100 cm. Większa liczba to kąt rozwarty, mniejsza to ostry."])
jeden("m-lata","Czy ściana jest równa",
 P([(0,0),(150,0),(146,60),(138,120),(134,150),(138,190),(146,250),(150,300),(0,300)],"mur")+R(150,20,22,260,"#ced4da","#495057",2)+P([(136,146),(196,140),(196,166)],"#f08c00")+strz(300,152,204,152)+T(310,146,"klin pokazuje,","o")+T(310,168,"ile mm brakuje","o")+T(190,40,"łata 2 m","o b"),
 ["Przyłóż prostą łatę do ściany: pionowo, poziomo i na skos.","Wsuń klin w największą szczelinę i odczytaj milimetry.","Porównaj wynik z tolerancją z umowy."])
jeden("m-pion","Czy ściana stoi prosto",
 P([(60,10),(110,10),(140,280),(90,280)],"mur")+R(60,280,520,20,"beton")+Ln(300,10,300,280,"#e03131",4)+R(284,262,32,18,"#343a40")+dim(114,40,296,40,"20,0 cm",0,-10)+dim(142,250,296,250,"17,5 cm",0,-10)+T(330,120,"linia lasera","o b")+T(330,146,"albo sznurek z ciężarkiem","o"),
 ["Ustaw pionową linię lasera obok ściany.","Zmierz odległość od ściany u góry i przy podłodze.","Różnica to odchylenie od pionu. Tutaj 2,5 cm, czyli dużo za dużo."])
jeden("m-poziom","Czy podłoga jest równa",
 P([(0,250),(200,244),(420,262),(640,250),(640,300),(0,300)],"wylewka")+Ln(0,120,640,120,"#e03131",4)+R(30,110,30,20,"#343a40")+Ln(45,130,45,249,"#343a40",5)+dim(200,124,200,242,"100,0",44,0)+dim(420,124,420,260,"101,2",44,0)+dim(590,124,590,250,"100,3",-44,0),
 ["Ustaw poziomą linię lasera w pokoju.","Zmierz odległość od linii do podłogi w rogach, na środku i przy drzwiach.","Większa liczba oznacza dołek, mniejsza górkę. Zapisz wyniki na rzucie."])
jeden("m-spadek","Jaki spadek ma rura lub taras",
 P([(60,150),(560,170),(560,196),(60,176)],"#f08c00")+R(60,112,500,24,"#ffd43b","#495057",2)+R(290,116,40,16,"#d3f9d8")+Ci(310,124,6,"#2b8a3e")+R(60,136,10,14,"#495057")+dim(540,138,540,168,"2 cm",50,6)+dim(60,90,560,90,"1 metr",0,-10),
 ["Oprzyj poziomicę na wyższym końcu i ustaw bąbelek na środku.","Zmierz szczelinę na końcu, dokładnie metr dalej.","2 cm na metrze to spadek 2%."],240)
jeden("m-opukiwanie","Czy płytka lub tynk się trzyma",
 R(0,210,640,90,"wylewka")+R(20,196,280,14,"#adb5bd")+R(20,172,136,24,"plytka","#1d2327",2)+R(162,172,138,24,"plytka","#1d2327",2)+R(340,172,136,24,"plytka","#1d2327",2)+R(482,172,138,24,"plytka","#1d2327",2)+"".join(Pa(f"M{x} 210 q16 -28 32 0Z","#868e96",1,"#adb5bd") for x in(346,430,500,580))+"".join(Ln(x,40,x-20,150,"#b07d35",10)+Ci(x-22,158,12,"#495057") for x in(180,500))+T(150,30,"„tik”: pełno","o b","middle")+T(470,30,"„puk”: pusto","o b","middle"),
 ["Opukaj całą powierzchnię drewnianą rączką lub monetą.","Głuchy dźwięk oznacza pustkę. Zaznacz to miejsce taśmą.","Zrób zdjęcie i wpisz do protokołu. Ekipa poprawia przed zapłatą."])
jeden("m-swiatlo","Czy gładź jest równa",
 R(0,0,640,300,"#343a40")+Pa("M130 0 Q150 60 134 110 Q118 160 136 210 Q146 260 130 300 H0 V0Z","#adb5bd",1,"#f1f3f5")+P([(150,276),(168,276),(146,40),(140,40)],"#ffe066","none",0,'opacity=".55"')+R(146,272,30,22,"#f08c00")+"".join(Pa(d,"#212529",4,"none",'opacity=".5"') for d in("M142 60 Q128 100 126 130","M138 210 Q146 240 140 262"))+'<g style="fill:#fff">'+'<text x="210" y="120" style="fill:#fff" class="o b">lampa tuż przy ścianie</text><text x="210" y="148" style="fill:#fff" class="o">cienie pokazują każdą falę</text></g>',
 ["Poczekaj do zmroku i zgaś światło w pokoju.","Przystaw lampę do ściany tak, by świeciła wzdłuż niej.","Zaznacz ołówkiem miejsca z cieniem przed gruntowaniem i malowaniem."])
def pzm(y,r,bx,t): return R(120,y,400,40,"#ffd43b","#495057",2)+R(270,y+8,100,24,"#d3f9d8","#495057",1.5)+Ln(304,y+8,304,y+32,"#495057",2)+Ln(336,y+8,336,y+32,"#495057",2)+Ci(bx,y+20,9,"#2b8a3e")+T(130+(340 if r else 0),y+28,"A","t")+T(320,y-10,t,"o","middle")+R(100,y+40,440,12,"drewno")
jeden("m-poziomica-test","Czy poziomica nie kłamie",pzm(50,0,328,"pierwszy odczyt")+pzm(170,1,328,"po obróceniu o pół obrotu"),
 ["Połóż poziomicę i zapamiętaj, gdzie stoi bąbelek.","Obróć ją o 180 stopni i połóż w tym samym miejscu.","Bąbelek stoi tak samo? Poziomica jest dobra. Inaczej oddaj ją i weź inną."],250)
jeden("m-szczelnosc","Czy wieje przy oknie",
 R(0,0,640,300,"#f3efe6")+R(200,20,240,220,"#a5d8ff","#fff",16)+R(200,20,240,220,"none","#1d2327",2)+Pa("M170 180 q40 -8 60 -40 q12 -20 40 -20","#868e96",5)+R(120,176,54,8,"#e8590c")+strz(214,96,280,96)+T(470,110,"dym odchyla się","o b")+T(470,134,"od okna: wieje","o"),
 ["Wybierz wietrzny i zimny dzień. Włącz okap lub wentylator łazienkowy.","Przesuwaj dymiące kadzidełko wzdłuż ramy, z dala od firan.","Dym ucieka w bok? Jest nieszczelność. Pewny wynik daje próba szczelności wentylatorem."])
