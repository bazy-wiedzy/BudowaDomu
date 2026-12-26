from rys_jak import *
S=56; OX,OY=36,34
X=lambda m: OX+m*S
Y=lambda m: OY+m*S
def rz(ok,dr,po,ex=""):
    """okna, drzwi, pokoje – współrzędne w metrach od wewnętrznego narożnika PN-ZACH"""
    a=.44*S
    o=R(X(0)-a+a,Y(0)-a+a,0,0,"#fff","none",0)
    ox,oy=X(.44),Y(.44)
    q=lambda x,y,w,h,f,s="none",sw=0: R(ox+x*S,oy+y*S,w*S,h*S,f,s,sw)
    o=R(X(0),Y(0),10.18*S,8.78*S,"styropian")+R(X(.2),Y(.2),9.78*S,8.38*S,"#343a40","none",0)+q(0,0,9.3,7.9,"#fffdf7")
    for x,y,w,h,k in po["sciany"]: o+=q(x,y,w,h,"#343a40" if k else "#adb5bd")
    for x,y,l,kier in ok: o+=(q(x,y-.44,l,.44,"#d0ebff","#1971c2",1.5)+q(x,y-.24,l,.02,"#1971c2") if kier=="h" else q(x-.44,y,.44,l,"#d0ebff","#1971c2",1.5)+q(x-.24,y,.02,l,"#1971c2"))
    for x,y,w,h in dr: o+=q(x,y,w,h,"#fffdf7")
    for x,y,n,m in po["opisy"]: o+=T(ox+x*S,oy+y*S,n,"n","middle")+T(ox+x*S,oy+y*S+18,m,"m","middle")
    return o+ex,ox,oy
def strp(ox,oy,s): return "".join(R(ox+i*.28*S,oy+3.7*S,.28*S,S,"#f3e2c4","#6b4a1c",1) for i in range(15))+strz(ox+.2*S,oy+4.2*S,ox+3.9*S,oy+4.2*S,"#1971c2",3)+T(ox+2.1*S,oy+4.95*S,s,"m","middle")
par={"sciany":[(2.1,0,.1,3.6,0),(4.0,0,.1,1.7,0),(2.2,1.7,3.8,.1,0),(6.0,0,.1,3.6,0),(0,3.6,9.3,.1,1),(0,4.7,0,0,0)],
"opisy":[(1.05,1.6,"technicz.","7,6 m²"),(3.1,.8,"wiatrołap","3,1 m²"),(5.05,.8,"łazienka","3,2 m²"),(3.9,2.6,"hol","6,8 m²"),(7.7,1.7,"pokój","11,5 m²"),(2.9,6.3,"salon z jadalnią","20,6 m² bez schodów"),(7.6,5.6,"kuchnia","13,9 m²")]}
b,ox,oy=rz([(6.9,0,1.5,"h"),(4.7,0,.6,"h"),(.7,0,.6,"h"),(6.6,8.34,1.6,"h"),(1.2,8.34,3.6,"h"),(9.74,5.0,1.2,"v")],[(2.6,-.44,1.0,.44),(2.1,2.4,.1,.8),(2.7,1.7,.8,.1),(4.9,1.7,.7,.1),(6.0,2.5,.1,.8),(4.5,3.6,1.2,.1)],par)
b+=strp(ox,oy,"schody w górę")+T(ox+3.1*S,oy-.1*S,"wejście","m","middle",'stroke="#fff" stroke-width="4" paint-order="stroke"')+R(ox+6.1*S,oy+7.3*S,3.1*S,.6*S,"#c98d52")+R(ox+8.7*S,oy+3.8*S,.6*S,3.5*S,"#c98d52")
jeden("ex-parter","Parter: 71 m²",b,["Wejście od północy, od strony drogi. Salon i kuchnia od południa, od strony ogrodu.","Łazienka z prysznicem i pokój na parterze: można tu mieszkać bez schodów, gdy zajdzie potrzeba.","Pomieszczenie techniczne przy wejściu, blisko przyłączy.","Ściany zewnętrzne i jedna ściana w środku domu niosą strop."],545)
pod={"sciany":[(4.2,0,.1,3.6,0),(4.2,4.8,.1,3.1,0),(0,3.6,4.3,.1,0),(0,4.7,4.3,.1,0),(4.3,2.9,2.0,.1,0),(4.3,4.7,2.0,.1,0),(6.3,0,.1,7.9,0)],
"opisy":[(2.1,2.3,"pokój 1","11,6 m²"),(2.1,6.0,"pokój 2","9,5 m²"),(5.3,1.8,"łazienka","4,1 m²"),(5.3,3.8,"korytarz","3,4 m²"),(5.3,5.9,"pralnia","i garderoba, 4,5 m²"),(7.85,3.8,"sypialnia","18,1 m²")]}
b,ox,oy=rz([(9.74,3.2,1.6,"v"),(0,1.4,1.4,"v"),(0,5.3,1.4,"v")],[(4.2,3.05,.1,.0),(4.35,2.9,.8,.1),(4.6,4.7,.8,.1),(6.3,3.4,.1,.8),(4.2,2.75,.1,.8),(4.2,4.85,.1,.8)],pod)
b+=strp(ox,oy,"")+R(ox,oy,9.3*S,1.31*S,"#7048e8","none",0,'opacity=".12"')+R(ox,oy+6.59*S,9.3*S,1.31*S,"#7048e8","none",0,'opacity=".12"')+T(ox+7.85*S,oy+.7*S,"niżej niż 2,2 m","m","middle")+T(ox+7.85*S,oy+7.3*S,"niżej niż 2,2 m","m","middle")+"".join(R(ox+x*S,oy+y*S,.8*S,.7*S,"#a5d8ff","#1971c2",1.5) for x,y in((1.7,.45),(4.9,.45),(1.7,6.8),(4.9,6.8)))
jeden("ex-poddasze","Poddasze: 51 m²",b,["Fioletowe pasy pod skosem: tu staną łóżka i niskie szafki.","Niebieskie kwadraty to okna dachowe, a w ścianach szczytowych są zwykłe okna.","Łazienka leży nad łazienką i wejściem, więc rury mają krótką drogę.","Pralnia jest tam, gdzie powstaje pranie: przy sypialniach."],545)
# przekrój
s=38; gx=lambda m: 140+m*s; gy=lambda m: 318-m*s
b=R(0,gy(-.3),640,410-gy(-.3),"grunt")
b+=R(gx(0),gy(3.05),.2*s,4.3*s,"styropian")+R(gx(8.58),gy(3.05),.2*s,4.3*s,"styropian")+R(gx(.2),gy(4.15),.24*s,4.97*s,"mur")+R(gx(8.34),gy(4.15),.24*s,4.97*s,"mur")+R(gx(0),gy(4.15),.2*s,1.1*s,"styropian")+R(gx(8.58),gy(4.15),.2*s,1.1*s,"styropian")+R(gx(4.04),gy(2.75),.24*s,3.57*s,"mur")
b+=R(gx(.2),gy(3.0),8.38*s,.25*s,"beton")+R(gx(.44),gy(0),7.9*s,.12*s,"wylewka")+R(gx(.44),gy(-.12),7.9*s,.2*s,"styropian")+R(gx(.44),gy(-.32),7.9*s,.12*s,"beton")+"".join(R(gx(x),gy(-.82),.7*s,.4*s,"beton") for x in(-.03,3.8,8.1))
k=7.55
b+=P([(gx(-.6),gy(3.75)),(gx(4.39),gy(k+.35)),(gx(9.38),gy(3.75)),(gx(9.38),gy(3.45)),(gx(4.39),gy(k)),(gx(-.6),gy(3.45))],"dach")+P([(gx(.44),gy(4.1)),(gx(4.39),gy(k-.1)),(gx(8.34),gy(4.1)),(gx(8.34),gy(3.75)),(gx(4.39),gy(k-.45)),(gx(.44),gy(3.75))],"welna")
b+=dim(gx(2),gy(.02),gx(2),gy(2.73),"2,75 m",36,6)+dim(gx(.7),gy(3.02),gx(.7),gy(3.95),"1,1 m",32,4)+czl(gx(5.6),gy(0))+czl(gx(5.6),gy(3.0))+lb(560,gy(k)+10,"40°")+ZN(1,gx(6.6),gy(5.7),590,110)+ZN(2,gx(8.7),gy(1.5),590,250)+ZN(3,gx(7),gy(-.2),590,300)+ZN(4,gx(8.4),gy(-.8),590,370)+ZN(5,gx(7),gy(2.9),560,gy(2.4))
jeden("ex-przekroj","Przekrój domu",b,["Dach dwuspadowy 40°, dachówka, 30 cm wełny w dwóch warstwach.","Ściana: bloczki 24 cm i 20 cm styropianu grafitowego.","Podłoga: 20 cm styropianu i wylewka z ogrzewaniem.","Ławy poniżej granicy przemarzania.","Strop żelbetowy. Ścianka kolankowa nad nim ma 1,1 m."],410)
# działka 22 x 45, 8.4 px/m
s=8.6; dx=lambda m: 190+m*s; dy=lambda m: 40+m*s
b=R(0,0,640,440,"#e6f2dc","none",0)+R(0,0,640,34,"#adb5bd","none",0)+T(80,23,"droga","m b","middle")+Pa(f"M{dx(0)} {dy(0)} h{22*s} v{45*s} h{-22*s} Z","#c92a2a",3,"#dcefcf",'stroke-dasharray="14 5 3 5"')
b+=R(dx(5.9),dy(8),10.2*s,8.8*s,"#c4604a","#5a2417",2)+Ln(dx(5.9),dy(12.4),dx(16.1),dy(12.4),"#5a2417",2)+R(dx(1.6),dy(0),4*s,9*s,"#ced4da")+R(dx(5.9),dy(16.8),7*s,4*s,"panel")+R(dx(16.6),dy(9),1.1*s,.9*s,"#fff","#1d2327",1.5)
b+=dim(dx(0),dy(11.5),dx(5.9),dy(11.5),"5,9",0,-6)+dim(dx(16.1),dy(14.5),dx(22),dy(14.5),"5,9",0,-6)+dim(dx(11),dy(0),dx(11),dy(8),"8,0",22,6)+"".join(drzewo(dx(x),dy(y),18) for x,y in((4,42),(18,40),(11,44)))+R(dx(14),dy(18.5),3*s,3*s,"#4dabf7","#1864ab",1.5,'rx="12"')+Ci(560,90,22,"#fff","#1d2327",2)+P([(560,72),(569,98),(560,92),(551,98)],"#1d2327")+T(560,130,"N","o b","middle")
b+=ZN(1,dx(3.6),dy(4),140,90)+ZN(2,dx(17.2),dy(9.4),440,150)+ZN(3,dx(9),dy(19),140,220)+ZN(4,dx(15.5),dy(20),440,240)+ZN(5,dx(11),dy(33),140,330)+lb(500,400,"22 × 45 m","middle")
jeden("ex-dzialka","Działka 990 m²",b,["Podjazd i miejsce na wiatę.","Pompa ciepła: ok. 4 m od granicy, daleko od sypialni.","Taras od południa, przy salonie i kuchni.","Podziemny zbiornik na deszczówkę do podlewania.","Ogród w słońcu. Dom osłania go od ulicy."],440)
