from rys import *
from rys_dom import dom,FY,ST,SB,KY,RX,RY,XL,XR,TH,slope
def pkt(n,x,y,nx,ny): return Ln(x,y,nx,ny,"#1d2327",1.6)+Ci(x,y,4,"#1d2327")+N(nx,ny,n)
def z(naz,tyt,body,items,uw,kol=2,y=440):
    b,y=legenda(y,items,kol); 
    for l in wrap(uw,66): b+=T(24,y+18,l,"m"); y+=21
    zapisz(naz,tyt,body+b,y+24,tyt+": "+", ".join(items))
b=dom(15,nowe=False)
b+=pkt(1,320,72,360,66)+pkt(2,215,132,170,86)+pkt(3,384,133,440,100)+pkt(4,142,170,60,130)+pkt(5,104,196,40,190)+pkt(6,140,195,60,238)
b+=pkt(7,200,222,200,176)+pkt(8,499,224,576,196)+pkt(9,140,247,40,284)+pkt(10,330,270,366,268)+pkt(11,251,280,216,268)+pkt(12,220,FY+10,216,300)
b+=pkt(13,138,362,60,356)+pkt(14,136,392,60,404)+pkt(15,220,370,220,372)+pkt(16,307,100,270,96)
z("dom-z-czego-sie-sklada","Z czego składa się dom",b,["kalenica: szczyt dachu","krokiew","jętka","murłata","okap z rynną","ścianka kolankowa","strop","wieniec","nadproże nad oknem","ściana nośna","ściana działowa","hydroizolacja i podkład","ściana fundamentowa","ława fundamentowa","zasypka","komin"],"Kolory: czerwone cegły to ściany, które niosą dom. Szare w środku tylko dzielą pokoje.")
# dwie linie
b='<g opacity=".38">'+dom(23,nowe=False)+'</g>'
q=RY+27
b+=Pa(f"M{XL-7} 376 V{KY+6} L{RX} {q} L{XR+7} {KY+6} V376","#e64980",9,"none",'stroke-linejoin="round"')+Pa(f"M{XL-7} {FY+4} H{XR+7}","#e64980",9)
b+=Pa(f"M{XL+TH+10} {FY-10} V{KY+22} L{RX} {q+24} L{XR-TH-10} {KY+22} V{FY-10} Z","#1971c2",4,"none",'stroke-dasharray="12 7" stroke-linejoin="round"')
for x,y,n in((XL-7,SB+44,1),(XR+7,FY-34,1),(XL-7,FY+4,2),(XL+30,KY+2,3)): b+=Ci(x,y,17,"none","#e8590c",4)+N(x-(40 if x<320 else -40),y-(26 if n==3 else 0),n)
z("dom-dwie-linie","Dwie linie, które nie mogą mieć przerw",b,["okna i drzwi: styk ramy z ocieploną ścianą","cokół: styk ściany, podłogi i fundamentu","okap: styk ściany z dachem"],"Różowa linia to ocieplenie, niebieska przerywana to szczelność powietrzna. Poproś architekta, by pokazał, jak łączą się w zaznaczonych miejscach.",1)
# instalacje
b=dom(24,nowe=False)
b+=pkt(1,470,FY-44,540,240)+pkt(2,215,SB+6,196,176)+pkt(3,270,270,232,262)+pkt(4,90,FY+37,60,372)+pkt(5,240,SB+14,276,254) if False else dom(24,nowe=False)+pkt(1,471,FY-30,540,262)+pkt(2,390,SB+6,390,268)+pkt(3,270,300,236,296)+pkt(4,90,FY+38,60,380)+pkt(5,200,SB+14,196,176)+pkt(6,348,116,372,170)+pkt(7,592,FY-10,592,266)+pkt(8,442,SB+30,470,180)+pkt(9,540,FY+30,560,380)
z("dom-instalacje","Instalacje w domu",b,["rozdzielnica elektryczna","przewody elektryczne","pion wody i kanalizacji","odpływ ze spadkiem","kanał wentylacyjny","centrala wentylacyjna","pompa ciepła na zewnątrz","zasobnik ciepłej wody","rury do pompy w ziemi"],"Rysunek pokazuje zasadę, a nie projekt. Prawdziwe trasy ustala projektant.")
# nazwy dachu – widok z zewnątrz
b=f'<rect x="0" y="50" width="640" height="380" fill="#eef6fb"/>'+R(0,390,640,40,"ziel","none",0)
b+=R(110,250,420,142,"#f3efe6")
b+=P([(80,254),(170,96),(470,96),(560,254)],"dach")          # połać główna (naroża ścięte = szczyty z boku)
b+=P([(330,254),(410,140),(490,254)],"#c4604a")               # połać skrzydła
b+=P([(346,262),(410,168),(474,262),(474,392),(346,392)],"#fbf8f1")  # ściana szczytowa skrzydła
b+=Pa("M330 254 L410 140 L490 254","#5a2417",7)
b+=P([(180,206),(180,168),(212,140),(244,168),(244,206)],"#fbf8f1")+R(196,172,32,30,"#a5d8ff")+Pa("M170 172 L212 134 L254 172","#5a2417",6)
b+=P([(274,170),(306,170),(312,206),(268,206)],"#a5d8ff","#1d2327",2)
b+=R(270,62,34,46,"mur")+Ln(170,96,470,96,"#5a2417",7)
b+=R(76,252,256,9,"#59646b")+R(488,252,76,9,"#59646b")+R(112,260,8,132,"#59646b")
b+=R(150,300,64,56,"#a5d8ff")+R(260,304,48,88,"#8d5a2b")+R(384,300,52,56,"#a5d8ff")
b+=pkt(1,440,96,470,68)+pkt(2,150,150,96,120)+pkt(3,90,257,40,220)+pkt(4,116,330,60,330)+pkt(5,362,208,340,120)+pkt(6,212,140,180,72) +pkt(7,290,188,316,240)+pkt(8,410,240,410,276)+pkt(9,287,80,240,66)
z("dach-nazwy","Dach z zewnątrz: jak nazywają się części",b,["kalenica","połać","okap i rynna","rura spustowa","kosz: styk dwóch połaci","lukarna","okno dachowe","ściana szczytowa","komin z obróbką"],"Najwięcej przecieków powstaje przy koszu, kominie, lukarnie i oknie. Prosty dach ma ich najmniej.")
