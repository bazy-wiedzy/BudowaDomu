"""Drugi przykładowy dom: parterowy 96 m² na działce 14 × 50 m."""
from rys_jak import *
S=46; OX,OY=150,30
a=.44
q=lambda x,y,w,h,f,s="none",sw=0: R(OX+(x+a)*S,OY+(y+a)*S,w*S,h*S,f,s,sw)
W,H=7.6,13.1
b=R(OX,OY,(W+2*a)*S,(H+2*a)*S,"#ffd8a8",'#868e96',1)+R(OX+.2*S,OY+.2*S,(W+.48)*S,(H+.48)*S,"#343a40","none",0)+q(0,0,W,H,"#fffdf7")
SC=[(2.6,0,.1,7.9),(4.5,0,.1,3.4),(2.7,2.0,1.8,.1),(0,2.1,2.6,.1),(0,3.4,2.6,.1),(4.5,3.4,3.1,.1),(3.9,3.4,.1,4.5),(0,6.2,2.6,.1),(0,7.9,2.7,.1),(3.9,7.9,3.7,.1)]
for i,(x,y,w,h) in enumerate(SC): b+=q(x,y,w,h,"#adb5bd")
for x,y,w,h in [(3.05,-.44,1.0,.44),(2.6,.8,.1,.9),(2.6,2.35,.1,.9),(3.1,2.0,.9,.1),(4.5,2.35,.1,.9),(2.6,4.4,.1,.9),(2.6,6.6,.1,.9),(3.9,6.7,.1,.9)]: b+=q(x,y,w,h,"#fffdf7")
def ok(x,y,l,k): return q(x,y,l,.44,"#d0ebff","#1971c2",1.5) if k=="h" else q(x,y,.44,l,"#d0ebff","#1971c2",1.5)
b+=ok(5.2,-.44,1.6,"h")+ok(7.6,4.8,1.8,"v")+ok(7.6,9.4,2.0,"v")+ok(1.9,13.1,4.2,"h")
b+=q(.02,8.6,.6,4.4,"#c98d52","#5c3d1e",1)+q(2.0,9.4,.9,2.4,"#e9d8a6","#5c3d1e",1.5)
for x,y,n,m in [(1.3,1.0,"technika","5,5 m²"),(1.3,2.75,"toaleta","3,1 m²"),(3.6,.9,"wejście","3,6 m²"),(6.1,1.7,"gabinet, gość","10,2 m²"),(1.3,4.7,"łazienka","7,0 m²"),(1.3,7.0,"garderoba","4,2 m²"),(5.75,5.7,"sypialnia","15,8 m²"),(5.2,10.7,"salon z kuchnią","38,8 m²")]:
    b+=T(OX+(x+a)*S,OY+(y+a)*S,n,"n","middle")+T(OX+(x+a)*S,OY+(y+a)*S+18,m,"m","middle")
b+=T(OX+(3.3+a)*S,OY+(4.9+a)*S,"hol","n","middle")+T(74,300,"ściana","n","middle")+T(74,320,"bez okien","n","middle")+T(74,344,"1,5 m od","m","middle")+T(74,362,"granicy","m","middle")+T(596,330,"okna","n","middle")+T(596,354,"4 m od","m","middle")+T(596,372,"granicy","m","middle")+T(OX+4.2*S,22,"ulica, północ","n","middle")+T(OX+4.2*S,OY+14*S+24,"ogród, południe","n","middle")
jeden("ex2-rzut","Dom parterowy: 96 m²",b,["Ściana od sąsiada nie ma okien. Przy niej są łazienka, garderoba, technika i szafki kuchni.","Pokoje mają okna od ulicy, z boku i od ogrodu.","Drzwi 90 cm i brak progów: można tu mieszkać także na wózku.","Gabinet zamienia się w pokój gościa, a toaleta jest tuż obok."],712)
# działka 14x50
s=9; dx=lambda m:250+m*s; dy=lambda m:44+m*s
b=R(0,0,640,514,"#e6f2dc","none",0)+R(0,0,640,36,"#adb5bd","none",0)+T(80,24,"droga","m b","middle")
b+=R(dx(0),dy(0),14*s,50*s,"#dcefcf","#c92a2a",3)+R(dx(1.5),dy(8),8.5*s,14*s,"#868e96","#343a40",2)+Ln(dx(5.75),dy(8),dx(5.75),dy(22),"#343a40",2)+R(dx(6.2),dy(10),3*s,8*s,"#364fc7")+R(dx(1.8),dy(9.5),3.2*s,8*s,"#364fc7")
b+=R(dx(6),dy(1),5*s,5.5*s,"#ced4da")+R(dx(2.2),dy(28.5),2.4*s,4*s,"#adb5bd","#1d2327",1.5)+R(dx(1.5),dy(22),8.5*s,4*s,"panel")+R(dx(3.6),dy(5.2),1.2*s,.9*s,"#fff","#1d2327",1.5)+R(dx(9.5),dy(28),3*s,3*s,"#4dabf7","#1864ab",1.5)+"".join(drzewo(dx(x),dy(y),16) for x,y in((3,44),(10,46),(4,38.5)))
b+=dim(dx(10),dy(20),dx(14),dy(20),"4,0",0,-6)+dim(dx(-.2),dy(26.8),dx(1.6),dy(26.8),"1,5",0,-6)
b+=ZN(1,dx(9.5),dy(3),470,70)+ZN(2,dx(4.2),dy(5.6),160,96)+ZN(3,dx(3.4),dy(12),160,160)+ZN(4,dx(6),dy(24),470,262)+ZN(5,dx(11),dy(29.5),470,320)+ZN(6,dx(3.4),dy(30.5),160,300)+ZN(7,dx(8),dy(37),470,390)
b+=T(560,480,"14 × 50 m","o b","middle")
jeden("ex2-dzialka","Wąska działka 700 m²",b,["Miejsce na dwa auta, później wiata.","Pompa ciepła przed domem, co najmniej 3 m od granic.","Panele na obu połaciach: wschód i zachód.","Taras od południa.","Zbiornik na deszczówkę 5 m³.","Szambo 10 m³. Od niego biegnie rura do ogrodzenia od ulicy, żeby wóz nie wjeżdżał.","Ogród: 24 m w głąb."],514)
# porównanie
b=""
D=[("Metry","122 m²","96 m²"),("Poziomy","parter i poddasze","jeden"),("Działka","22 × 45 m","14 × 50 m"),("Dach","150 m²","ok. 150 m²"),("Fundament","ławy","płyta"),("Koszt bez działki","1 341 tys. zł","1 188 tys. zł"),("Koszt 1 m²","ok. 11 000 zł","ok. 12 400 zł")]
b+=T(330,28,"Dom 1","t","middle")+T(530,28,"Dom 2","t","middle")
for i,(n,x,y) in enumerate(D):
    yy=44+i*44; b+=R(6,yy,628,38,"#fff" if i%2 else "#eef4fa","none",0)+T(16,yy+25,n,"n")+T(330,yy+25,x,"n","middle")+T(530,yy+25,y,"n","middle")
jeden("ex2-porownanie","Dwa przykładowe domy obok siebie",b,["Mniejszy dom kosztuje mniej, ale każdy metr jest droższy.","Parter ma tyle samo dachu i większy fundament, choć mniej metrów."],358)
