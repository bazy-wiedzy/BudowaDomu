from rys_jak import *
from rys_mierz import jeden,dim
from rys_nowe2 import box
ZI="#2b8a3e"
# piwnica
b=R(0,96,640,214,"grunt")+R(0,252,640,58,"#8fb8d8","none",0,'opacity=".55"')+T(20,290,"woda gruntowa","m b")
b+=R(150,20,340,82,"#fff","#495057",4)+T(320,66,"parter","o b","middle")
b+=R(160,102,320,132,"#f8f9fa","none",0)+R(150,96,340,14,"beton")+R(150,110,18,128,"beton")+R(472,110,18,128,"beton")+R(150,226,340,20,"beton")
b+=Pa("M144 92 V252 H496 V92","#1864ab",7,"none")+R(120,96,20,150,"styropian")+R(500,96,20,150,"styropian")
b+=R(478,118,8,34,"#4dabf7","#1864ab",1)+P([(490,112),(532,96),(532,154),(490,154)],"#e9ecef","#868e96",2)
b+=Pa("M200 118 V8","#868e96",9,"none")+strz(200,150,200,22,"#1971c2")+Ci(106,240,10,"#fff")+Ci(106,240,4,"#1864ab")
b+=dim(330,112,330,224,"2,5 m",44,6)
b+=N(144,180,1)+N(320,236,2)+N(106,216,3)+N(546,126,4)+N(224,30,5)+N(510,200,6)
jeden("h-piwnica","Z czego składa się sucha piwnica",b,["Izolacja bez przerwy: pod podłogą, po ścianach i aż ponad teren.","Podłoga i ściany z betonu. Przy wodzie: beton wodoszczelny, czyli biała wanna.","Drenaż działa tylko tam, gdzie wodę da się odprowadzić.","Okno z doświetlaczem. Doświetlacz też potrzebuje odpływu.","Własna wentylacja. Bez niej piwnica pachnie stęchlizną.","Ocieplenie odporne na wodę i nacisk ziemi."],310)
# pleśń
def pl(x,y,s=1): return "".join(Ci(x+dx*s,y+dy*s,r*s,"#212529",'opacity=".75"') if False else f'<circle cx="{x+dx*s}" cy="{y+dy*s}" r="{r*s}" fill="#2b3a2b" opacity=".75"/>' for dx,dy,r in((0,0,6),(10,5,4),(-9,6,5),(4,13,4),(-4,-9,3),(15,-5,3)))
b=R(20,20,600,240,"#fff8ec","#495057",6)+R(20,250,600,14,"drewno")+R(90,76,110,100,"#d0ebff","#fff",10)+R(90,76,110,100,"none","#495057",2)+R(250,96,120,154,"#c9a27a","#5c3d1e",3)+Ln(310,96,310,250,"#5c3d1e",2)+R(470,150,120,20,"#adb5bd","#495057",2)+R(520,170,20,80,"#ced4da","#495057",2)+R(420,34,46,26,"#fff","#495057",2)+"".join(Ln(424,40+6*i,462,40+6*i,"#868e96",2) for i in range(3))
b+=pl(40,40,1.3)+pl(146,186)+pl(386,150,1.2)+pl(600,236,1.3)+pl(560,130)
b+=N(70,54,1)+N(176,196,2)+N(406,180,3)+N(580,212,4)+N(530,118,5)+N(484,46,6)
jeden("h-plesn","Miejsce plamy podpowiada przyczynę",b,["Górny narożnik: zimne miejsce w ociepleniu, zwłaszcza przy wieńcu.","Pod oknem i przy ramie: nieszczelny montaż lub brak ciepła na szybie.","Za szafą: powietrze nie krąży. Odsuń mebel na kilka centymetrów.","Nad podłogą: woda z gruntu, brak izolacji albo cieknąca rura.","Przy umywalce i wannie: fuga, silikon, przeciek.","Kratka wentylacji: sprawdź, czy wciąga kartkę papieru."],270)
# alergik
b=R(0,236,640,40,"grunt")+R(130,96,380,140,"#fff","#495057",4)+Pa("M108 98 L320 14 L532 98Z","#7a2e12",3,"#c0562f")+Ln(320,98,320,236,"#495057",4)
b+=R(286,58,68,34,"#d3f9d8",ZI,2.5)+T(320,81,"filtr","m b","middle")+strz(560,60,362,74,"#1971c2")+T(566,54,"powietrze","m")
b+=R(160,196,90,24,"#a5d8ff","#1864ab",2)+R(160,184,24,14,"#fff","#1864ab",1.5)+R(130,226,190,10,"drewno")+R(320,226,190,10,"plytka")+R(440,130,40,60,"#d0ebff","#1864ab",3)+R(350,150,60,76,"#e9ecef","#495057",2)+T(380,194,"pralnia","m","middle")
b+=R(196,118,60,30,"#fff3bf","#e67700",2)+T(226,139,"45%","m b","middle")+R(26,176,86,54,"#dee2e6","#495057",2)+T(69,208,"wejście","m","middle")
b+=N(320,48,1)+N(214,176,2)+N(270,226,3)+N(180,134,4)+N(420,146,5)+N(69,166,6)
jeden("h-alergik","Dom, w którym łatwiej oddychać",b,["Wentylacja z filtrem dokładnym zatrzymuje dużo pyłków i kurzu.","Sypialnia bez dywanu, ciężkich zasłon i otwartych półek.","Gładka podłoga, którą da się myć na mokro.","Wilgotność 40–50%. Powyżej łatwiej o roztocza i pleśń.","Pralnia z suszarką, żeby nie suszyć prania w pokojach.","Kurtki i buty zostają przy wejściu, razem z pyłkami."],276)
