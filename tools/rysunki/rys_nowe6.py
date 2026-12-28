from rys_jak import *
from rys_mierz import jeden,dim
from rys_nowe2 import box
ZI="#2b8a3e"
# rachunek 12 m
b=T(320,24,"działka 12 m","o b","middle");X=80;u=40
for i,(l,r,t,c) in enumerate(((4,4,"4 m","#ffe3e3"),(3,3,"6 m","#fff3bf"),(1.5,4,"6,5 m","#fff3bf"),(1.5,3,"7,5 m","#d3f9d8"),(0,4,"8 m","#d3f9d8"))):
    y=38+58*i; b+=R(X,y,480,48,"#e9f5db","#adb5bd",1.5)+R(X+l*u,y+4,(12-l-r)*u,40,c,"#495057",3)+T(X+(l+12-r)*u/2,y+31,"dom "+t,"o b","middle")
    f=lambda v:str(v).replace(".",",")
    b+=(T(X+l*u/2,y+30,f(l),"m b","middle") if l else "")+T(X+(12-r/2)*u,y+30,f(r),"m b","middle")+N(44,y+24,i+1)
    for s,v in((X+l*u,l),(X+(12-r)*u,r)):
        if v==4: b+=R(s-4,y+12,8,24,"#4dabf7","#1864ab",1.5)
b+=Ln(X,32,X,334,"#c92a2a",4)+Ln(X+480,32,X+480,334,"#c92a2a",4)
jeden("w-12m","Ile domu mieści się na 12 metrach",b,["Okna z obu stron (niebieskie): po 4 m od granicy. Zostaje za mało.","Obie ściany bez okien, po 3 m.","Jedna ściana bez okien 1,5 m od granicy, druga z oknami.","Obie bez okien: 1,5 m i 3 m. Światło od frontu, ogrodu i z góry.","Ściana na granicy, bez okien i ognioodporna, a z drugiej strony okna."],342)
# plan
b=R(20,30,600,230,"#e9f5db","#c92a2a",4)+R(20,30,66,230,"#dee2e6","#adb5bd",1)+T(53,150,"ulica","m b","middle")
b+=P([(190,58),(500,58),(500,202),(400,202),(400,150),(310,150),(310,202),(190,202)],"#fff","#343a40",6)
b+=R(310,150,90,52,"#d3f9d8",ZI,2)+T(355,182,"patio","m b","middle")
b+=R(186,84,8,90,"#4dabf7","#1864ab",1)+R(496,76,8,104,"#4dabf7","#1864ab",1)+R(320,146,70,8,"#4dabf7","#1864ab",1)+R(306,158,8,36,"#4dabf7","#1864ab",1)+R(396,158,8,36,"#4dabf7","#1864ab",1)
b+=R(100,190,70,54,"#adb5bd","#495057",2,'rx="8"')+T(135,222,"auto","m b","middle")+R(530,170,34,34,"#ced4da","#495057",2)
b+=T(252,124,"kuchnia","m","middle")+T(450,130,"salon","m","middle")+T(355,96,"schody, łazienka","m","middle")+Ln(190,58,500,58,"#c92a2a",9)
b+=N(345,58,1)+N(355,206,2)+N(500,196,3)+N(300,232,4)+N(547,160,5)+N(135,180,6)
jeden("w-plan","Wąski dom widziany z góry",b,["Ściana bez okien od bliższego sąsiada: schody, łazienka, szafy.","Wcięcie w bryle, czyli patio, wpuszcza światło do środka długiego domu.","Duże okna od ogrodu i od ulicy, a nie na boki.","Wolne przejście z jednej strony: dla ludzi, taczki i przyszłych napraw.","Pompa ciepła z tyłu, co najmniej 3 m od każdej granicy.","Auto od frontu. Garaż z boku zwykle się nie mieści."],290)
# granica
b=R(0,236,640,54,"grunt")+Ln(320,20,320,290,"#c92a2a",4,'stroke-dasharray="10 7"') if 0 else R(0,236,640,54,"grunt")
b+=Pa("M320 16 V290","#c92a2a",4,"none",'stroke-dasharray="10 7"')+T(332,34,"granica","m b")
b+=R(60,96,230,140,"#fff","#495057",4)+Pa("M44 96 L175 34 L306 96Z","#7a2e12",3,"#c0562f")+R(280,96,16,140,"mur")+R(296,100,14,8,"#495057","none",0)+Pa("M303 108 V232","#495057",5,"none")
b+=R(440,150,170,86,"#f1f3f5","#868e96",3)+R(470,176,40,34,"#d0ebff","#1864ab",2)+T(560,200,"sąsiad","m b","middle")
b+=Pa("M330 236 V120 M372 236 V120 M330 160 H372 M330 200 H372","#e67700",5,"none")+R(270,236,40,34,"beton")
b+=N(288,166,1)+N(318,104,2)+N(351,108,3)+N(290,254,4)+N(320,60,5)
jeden("w-granica","Pięć zapalnych miejsc przy granicy",b,["Ściana bez okien. Stojąca na samej granicy musi zatrzymać ogień.","Rynna i woda z dachu zostają na Twojej działce.","Rusztowanie wchodzi do sąsiada: potrzebna zgoda albo decyzja urzędu.","Wykop przy granicy może naruszyć płot i fundament sąsiada.","Okap, ocieplenie i tynk też nie mogą wisieć nad cudzą ziemią."],290)
