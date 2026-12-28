from rys_jak import *
from rys_mierz import jeden,dim
from rys_nowe2 import box
ZI="#2b8a3e"
# rozpoczęta budowa
b=R(0,254,640,36,"grunt")+R(170,238,300,22,"beton")+R(180,130,14,108,"mur")+R(446,130,14,108,"mur")+R(180,118,280,14,"beton")+R(210,160,60,46,"#f4f7f9","#495057",2)+R(330,160,50,78,"#f4f7f9","#495057",2)
b+=Pa("M160 118 L320 30 L480 118","#b07d35",7,"none")+"".join(Ln(x,118,x,y,"#b07d35",5) for x,y in((240,76),(320,34),(400,76)))
b+=strz(100,20,150,70,"#1971c2")+T(26,30,"deszcz","m b")+R(520,120,100,130,"#fff","#1864ab",3,'rx="6"')+T(570,146,"dziennik","m b","middle")+"".join(Ln(534,166+16*i,606,166+16*i,"#adb5bd",3) for i in range(4))
b+=N(570,240,1)+N(320,125,2)+N(280,54,3)+N(188,222,4)+N(320,249,5)
jeden("g-przejeta","Co sprawdzić w cudzej budowie",b,["Dziennik i pozwolenie: czy budowa nie stała dłużej niż 3 lata i czy da się przepisać pozwolenie.","Strop i wieńce: rdza, ubytki, ugięcie.","Drewno na dachu: czy moknie, sinieje, ma robaki.","Mury: mokre miejsca, rysy, rozsadzone mrozem bloczki.","Fundament: tylko odkrywka i zdjęcia pokażą izolację i zbrojenie."],290)
# stary dom
b=R(0,240,640,56,"grunt")+R(170,236,300,34,"beton")+R(180,110,280,126,"#fff6e5","#8a5a2b",12)+Pa("M150 112 L320 22 L490 112Z","#495057",3,"#adb5bd")+R(400,30,26,50,"mur")+R(220,146,54,50,"#d0ebff","#fff",6)+R(350,146,54,90,"#8a5a2b","#495057",2)
b+=Pa("M174 236 Q184 190 176 176 M466 236 Q456 196 464 180","#1971c2",7,"none")+Pa("M300 116 L294 150 L304 176 L296 204","#c92a2a",3,"none")+R(286,206,44,26,"#ffe066","#e67700",2)
b+=N(320,72,1)+N(442,44,2)+N(196,206,3)+N(316,140,4)+N(308,219,5)+N(320,254,6)
jeden("g-stary-dom","Stary dom: gdzie patrzeć",b,["Dach: eternit, próchno w więźbie, plamy na strychu.","Komin: pęknięcia, brak wkładu, sadza na ścianie.","Wilgoć od ziemi: łuszcząca się farba i biały nalot do ok. metra wysokości.","Rysy: skośne i szersze niż kilka milimetrów ocenia konstruktor.","Instalacje: aluminiowe kable, stare rury i kocioł zwykle są do wymiany.","Fundament: płytki, bez izolacji. Sprawdza się go odkrywką."],296)
# awarie
b=""
for i,(n,l,c,k) in enumerate((("WODA LECI",["1. główny zawór wody","2. wyłącz prąd,","     jeśli stoisz sucho","3. zdjęcia"],"#d0ebff","#1864ab"),("CZUJĘ GAZ",["1. bez światła i iskier","2. okna, zawór gazu","3. wyjdź z domu","4. telefon 992"],"#fff3bf","#e67700"),("CZAD LUB DYM",["1. wszyscy na dwór","2. telefon 112","3. czekaj na dworze"],"#ffe3e3","#c92a2a"),("NIE MA PRĄDU",["1. bezpieczniki","2. czy sąsiad ma?","3. telefon 991","4. wyłącz sprzęty"],"#e9ecef","#495057"))):
    x=12+312*(i%2); y=10+146*(i//2); b+=R(x,y,304,138,c,k,2.5,'rx="12"')+T(x+16,y+30,n,"o b")+"".join(T(x+16,y+58+22*j,t.replace("     ","\u00a0"*5),"m") for j,t in enumerate(l))
jeden("g-awarie","Pierwsze minuty awarii",b,["Najpierw ludzie, potem dom. Gdy ktoś jest ranny albo pali się, dzwoń od razu pod 112.","Zawory i rozdzielnicę pokaż każdemu domownikowi, zanim coś się stanie."],306)
