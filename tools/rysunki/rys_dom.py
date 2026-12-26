import sys,math
from rys import *
A="#e8590c"
# geometria (układ 640 szer.): teren y=330, podłoga parteru 322, strop 214-228, ścianka kolankowa do 178, kalenica 66
GY,FY,ST,SB,KY,RX,RY=334,322,214,230,176,320,80
XL,XR=130,510; TH=20
def slope(x): return KY-(KY-RY)*(1-abs(x-RX)/(RX-XL))
class Dom:
    def __init__(s,new): s.o=[]; s.new=new
    def g(s,st,body):
        """element z etapu st: nowy = pomarańczowy obrys, stary = zwykły"""
        if st>getattr(s,'lim',s.new): return
        if st==s.new: body=f'<g stroke="{A}" style="stroke:{A};stroke-width:3px" class="nowy">{body.replace("#3b444a",A).replace(chr(34)+"1"+chr(34)+" /",chr(34)+"3"+chr(34)+" /")}</g>'
        s.o.append(body)
def dom(st,tlo=True,extra=True,nowe=True):
    d=Dom(st if nowe else 99); d.lim=st; o=d.o
    o.append(f'<rect x="0" y="50" width="640" height="{GY-50}" fill="#eef6fb"/>')
    o.append(R(0,GY,640,96,"grunt","none",0))
    if st<28: o.append(Ln(0,GY,640,GY,"#8a6b48",3))
    if st>=28: o.append(R(0,GY-6,640,8,"#6fae4c","none",0))
    if st==6:
        for x in(104,536): o.append(Ln(x,GY-34,x,GY+14,A,5))
        o.append(Ln(70,GY-26,570,GY-26,A,2,'stroke-dasharray="7 5"'))
        for x in(XL,XR): o.append(Ln(x,GY-40,x,GY+10,A,2,'stroke-dasharray="4 4"'))
        o.append(Pa("M300 300 L286 334 M300 300 L314 334 M300 300 L300 334",A,4)); o.append(R(288,284,24,16,"#ffd43b",A,2))
        o.append(P([(XL,150),(RX,66),(XR,150),(XR,GY-30),(XL,GY-30)],"none","#9fb0bb",2,'stroke-dasharray="8 7"'))
        return "".join(o)
    if st==7:
        o.append(P([(84,GY-2),(110,398),(530,398),(556,GY-2)],"#eef6fb",A,3)); 
        o.append(P([(566,GY),(600,290),(636,GY)],"grunt",A,2))
        o.append('<g transform="translate(-140 0)">'); o.append(R(150,300-6,70,28,"#f2a900")); o.append(R(160,270,34,26,"#ffd43b")); o.append(Pa("M218 300 L262 262 L286 330",  "#c77f00",9)); o.append(P([(272,326),(300,330),(292,352),(270,346)],"#59646b")); 
        for x in(162,186,208): o.append(Ci(x,GY-5,8,"#3b444a"))
        o.append('</g>')
        return "".join(o)
    # stan zero
    if st==8: o.append(P([(84,GY),(110,404),(530,404),(556,GY)],"#eef6fb","#8a6b48",1))
    for x in(XL-14,XR-TH-14): d.g(8,R(x,382,TH+28,22,"beton")+"".join(Ci(x+8+k*16,398,2.4,"#7b2d12") for k in range(3)))
    d.g(8,R(306,382,48,22,"beton"))
    for x in(XL,XR-TH,320): d.g(8,R(x,FY+16,TH,382-FY-16,"bloczek"))
    if st>=9:
        for a,b in((XL+TH,320),(340,XR-TH)): d.g(9,R(a,FY+22,b-a,404-FY-22,"piasek")+R(a,FY+10,b-a,12,"beton"))
        d.g(9,R(XL-10,FY+12,10,382-FY-12,"styropian")+R(XR,FY+12,10,382-FY-12,"styropian")+R(XL,FY+8,XR-XL,6,"hydro"))
        if st==9: return "".join(o)
    if st>=10:
        for x in(XL,XR-TH): d.g(10,R(x,SB,TH,FY+8-SB,"mur"))
        d.g(10,R(320,SB,TH,FY+8-SB,"mur"))
        # otwory okien i drzwi: przeciecie przez okno w lewej scianie
        d.g(10,R(XL,SB+22,TH,44,"#eef6fb")+R(XL-3,SB+12,TH+6,10,"beton"))
    if st>=11:
        d.g(11,R(XL,ST,XR-XL,SB-ST,"beton"))
        d.g(11,R(XL,KY,TH,ST-KY,"mur")+R(XR-TH,KY,TH,ST-KY,"mur"))
        d.g(11,Pa("M352 330 "+" ".join(f"h10 v{-100/10:.1f}" for _ in range(10)),"#3b444a",3))
        if st==11:
            for x in(176,220,264,300,470): o.append(Ln(x,SB,x,FY+8,A,4)); 
    ov=26
    def ln(x,off=0): 
        return slope(x)-off
    if st>=12:
        L=(XL-34, slope(XL)+ (KY-RY)/(RX-XL)*34); Rr=(XR+34,L[1])
        d.g(12,P([(L[0],L[1]),(RX,RY),(Rr[0],Rr[1]),(Rr[0],Rr[1]+15),(RX,RY+15),(L[0],L[1]+15)],"drewno"))
        d.g(12,R(244,128,152,10,"drewno")); d.g(12,R(XL+2,KY-8,16,12,"drewno")+R(XR-18,KY-8,16,12,"drewno"))
    if st>=13:
        d.g(13,P([(L[0]-6,L[1]-2),(RX,RY-6),(Rr[0]+6,Rr[1]-2),(Rr[0]+6,Rr[1]-12),(RX,RY-18),(L[0]-6,L[1]-12)],"dach"))
        d.g(13,Pa(f"M{L[0]-16} {L[1]-2} q0 12 10 12 M{Rr[0]+16} {Rr[1]-2} q0 12 -10 12","#3b444a",4))
    if st>=14:
        d.g(14,R(246,SB,10,FY+8-SB,"bloczek")); d.g(14,R(246,138,10,ST-138,"bloczek"))
        d.g(14,R(296,54,22,FY+8-54,"bloczek"))
    if st>=15:
        d.g(15,R(XL+6,SB+22,8,44,"#a5d8ff")); d.g(15,P([(410,slope(410)-14),(452,slope(452)-14),(452,slope(452)+17),(410,slope(410)+17)],"#a5d8ff"))
        d.g(15,R(XR-TH+4,FY-66,10,74,"#8d5a2b"))
    if st>=16: d.g(16,Pa(f"M470 {FY-10} V{SB+6} H160 V{FY-26} M300 {SB+6} V{SB+24} M228 {SB+6} V{FY-26} M390 {SB+6} V{FY-26}","#e03131" if st>16 else A,3)+R(458,FY-62,26,38,"#fff"))
    if st>=17:
        d.g(17,Pa(f"M270 {ST} V{FY+28} L60 {FY+40}","#1971c2" if st>17 else A,5)); d.g(17,Pa(f"M288 150 V{ST-4}","#1971c2" if st>17 else A,3))
    if st>=18:
        d.g(18,Pa(f"M200 {SB+14} H290 M200 {ST-8} V{SB+14}","#2b8a3e" if st>18 else A,9,"none",'stroke-linecap="round" opacity=".8"')+R(326,106,42,20,"#d3f9d8"))
    if st>=19:
        for x,y,w,h in((XL+TH,SB,4,FY+8-SB),(XR-TH-4,SB,4,FY+8-SB),(XL+TH,SB,XR-XL-2*TH,4)): d.g(19,R(x,y,w,h,"#fff8e6"))
    if st>=20:
        for a,b in((XL+TH+4,244),(258,294)): d.g(20,R(a,FY+2,b-a,8,"styropian")+"".join(Ci(xx,FY,3,"#fff","#d23b2f" if st>20 else A,2) for xx in range(int(a)+8,int(b),14)))
    if st>=21:
        for a,b in((XL+TH+4,246),(256,296),(340,XR-TH-4)): d.g(21,R(a,FY-7,b-a,12,"wylewka"))
        d.g(21,R(XL+TH,ST-9,246-XL-TH,9,"wylewka")+R(256,ST-9,40,9,"wylewka"))
    if st>=22: 
        d.g(22,R(XL-14,KY+4,14,SB+22-KY-4,"styropian")+R(XL-14,SB+66,14,FY+10-SB-66,"styropian")+R(XR,KY+4,14,FY-66-KY-4,"styropian"))
    if st>=23:
        d.g(23,P([(XL+10,KY+4),(RX,RY+17),(XR-10,KY+4),(XR-10,KY+18),(RX,RY+34),(XL+10,KY+18)],"welna"))
        d.g(23,R(240,140,160,6,"#fff"))
    if st>=24:
        d.g(24,R(566,FY-40,52,46,"#dee2e6")+Ci(592,FY-17,16,"#fff")+R(450,FY-88,34,82,"#ffe3e3") if False else R(566,FY-34,52,44,"#dee2e6")+Ci(592,FY-12,15,"#ffffff")); d.g(24,Pa(f"M590 {FY+10} V{FY+30} H442 V{FY-18}","#e8590c",4)); d.g(24,R(430,SB+10,24,62,"#ffc9c9"))
    if st>=25:
        d.g(25,R(260,ST-28,34,16,"#ffffff")+Pa("M278 156 h12 v8","#3b444a",3)+R(256,140,4,ST-150,"plytka")+R(256,ST-13,40,4,"plytka"))
    if st>=26:
        d.g(26,R(XL+TH+4,FY-11,92,5,"panel")+R(XL+TH+4,ST-13,90,5,"panel")); 
        if st==26: o.append(R(214,250,22,14,"#4dabf7",A,2)); o.append(Ln(225,264,225,292,A,3))
    if st>=27:
        d.g(27,R(342,FY-42,56,32,"#ced4da")+R(340,FY-47,60,6,"#8d5a2b")+R(342,SB+16,40,26,"#ced4da")) 
    if st>=28:
        d.g(28,R(0,GY-10,96,10,"plytka")); d.g(28,Ci(38,268,26,"#69a84f")+R(34,290,8,34,"#8d5a2b"))
        d.g(28,"".join(Ln(x,296,x,GY-6,"#3b444a",4) for x in range(548,640,14) if x<560 or x>622))
    if st>=30:
        d.g(30,Ci(200,FY-60,9,"#ffd8a8")+Pa(f"M200 {FY-51} V{FY-28} M200 {FY-44} l-12 10 M200 {FY-44} l12 10 M200 {FY-28} l-9 17 M200 {FY-28} l9 17","#3b444a",3))
        d.g(30,R(160,ST-32,60,18,"#74c0fc"))
    return "".join(o)
NOWE={6:("Tyczenie: dom przeniesiony na grunt",["ławy drutowe i sznurek wyznaczają ściany","geodeta podaje osie i poziom zera","przerywana linia: tu stanie dom"]),
7:("Roboty ziemne",["wykop do głębokości z projektu","humus i ziemia na osobnych hałdach"]),
8:("Fundamenty",["ławy ze zbrojeniem, poniżej granicy mrozu","ściany fundamentowe z bloczków"]),
9:("Izolacje i koniec stanu zero",["zasypka i podkład betonowy","czarna linia: hydroizolacja pod całym domem","ocieplenie ścian fundamentowych"]),
10:("Ściany parteru",["ściany nośne: dwie zewnętrzne i środkowa","otwór na okno z nadprożem"]),
11:("Strop, wieńce i schody",["strop spina wszystkie ściany","stemple zostają, aż pozwoli kierownik","schody i ścianki kolankowe poddasza"]),
12:("Dach: konstrukcja",["krokwie oparte na murłatach","jętka spina krokwie w połowie wysokości"]),
13:("Dach: pokrycie i obróbki",["pokrycie z łatami i membraną pod spodem","rynny na okapach"]),
14:("Ściany działowe i komin",["ściany dzielące pokoje","komin od podłogi ponad dach, jeśli jest potrzebny"]),
15:("Okna i drzwi",["okno w ścianie i okno dachowe","drzwi: dom jest zamknięty"]),
16:("Instalacja elektryczna",["rozdzielnica i przewody do gniazd i lamp","trasy pionowe i poziome, bez skosów"]),
17:("Woda i kanalizacja",["pion z łazienki pod podłogę","odpływ na zewnątrz ze spadkiem"]),
18:("Wentylacja: trasy",["kanały do pokoi i łazienki","centrala z odzyskiem ciepła"]),
19:("Tynki wewnętrzne",["ściany i sufit dostają równą warstwę","kable i rury znikają: zdjęcia muszą być wcześniej"]),
20:("Ogrzewanie podłogowe",["ocieplenie podłogi","rury grzewcze pod ciśnieniem"]),
21:("Wylewki",["równa warstwa nad rurami","tygodnie schnięcia, zanim wejdą podłogi"]),
22:("Ocieplenie i elewacja",["ocieplenie otacza ściany bez przerw","zachodzi na ramy okien i cokół"]),
23:("Poddasze i sufity",["wełna między krokwiami i pod nimi","pod nią szczelna paroizolacja i płyty"]),
24:("Źródło ciepła",["jednostka zewnętrzna pompy ciepła","zasobnik ciepłej wody w środku"]),
25:("Łazienka",["hydroizolacja, potem płytki","wanna, prysznic i podłączenia"]),
26:("Gładzie, malowanie i podłogi",["malowanie ścian","podłogi po pomiarze wilgotności"]),
27:("Drzwi, kuchnia i zabudowa",["szafki, blat i sprzęty","pomiar był robiony na gotowych ścianach"]),
28:("Teren wokół domu",["taras, trawnik i ogrodzenie","teren opada od domu"]),
30:("Przeprowadzka i pierwszy rok",["dom żyje, schnie i lekko osiada","regulacja ogrzewania, notowanie rys"])}
def karta(st,rys,tyt,pts,naz):
    y=446; b=f'<g transform="translate(0 0)">{rys}</g>'
    if st: b+=R(24,y+2,18,18,"#fff",A,3)+T(52,y+17,"Pomarańczowe, czyli nowe na tym etapie:" ,"m b"); y+=34
    for p in pts:
        ls=wrap(p,62)
        for j,l in enumerate(ls): b+=(Ci(33,y+10,4,A,"none") if j==0 else "")+T(52,y+16,l); y+=25
    zapisz(naz,tyt,b,y+16,tyt+": "+"; ".join(pts))
from pathlib import Path
import re
if __name__=="__main__":
    for st,(t,p) in NOWE.items(): karta(st,dom(st),f"Etap {st}. {t}",p,f"etap-{st:02d}")
    # etapy papierowe
    def kartka(x,y,w,h,tyt,lin,znak=None):
        b=R(x,y,w,h,"#ffffff","#3b444a",2)+T(x+w/2,y+28,tyt,"n","middle")
        for i in range(lin): b+=Ln(x+16,y+50+i*22,x+w-(16 if i%2 else 40),y+50+i*22,"#adb5bd",4)
        if znak=="ok": b+=Ci(x+w-26,y+h-26,17,"#d3f9d8","#2b8a3e",2)+Pa(f"M{x+w-34} {y+h-26} l6 7 l11 -14","#2b8a3e",3.5)
        return b
    bg=f'<rect x="0" y="50" width="640" height="380" fill="#eef6fb"/>'
    # 1 budżet
    b=bg; X=60;lab=[("działka",.18,"#a9c78f"),("projekt i formalności",.06,"#ffd43b"),("stan zero i surowy",.28,"#dd9a78"),("instalacje i elewacja",.23,"#74c0fc"),("wykończenie",.15,"#c98d52"),("rezerwa",.10,"#e8590c")]
    y=84
    for n,v,c in lab: h=v*320; b+=R(70,y,150,h,c); b+=Ln(220,y+h/2,250,y+h/2)+T(258,y+h/2+6,n); y+=h
    karta(0,b,"Etap 1. Pomysł, budżet i potrzeby",["budżet obejmuje całość: od działki po rezerwę","podział jest przykładowy, u Ciebie będzie inny"],"etap-01")
    # 2 działka
    b=bg+P([(90,110),(430,90),(450,380),(110,390)],"#cfe8bd","#4d8a34",3)+P([(470,60),(530,60),(560,430),(500,430)],"#adb5bd","none",0)+Ln(515,80,528,420,"#fff",3,'stroke-dasharray="16 14"')
    b+=R(200,190,140,100,"none","#3b444a",2,'stroke-dasharray="8 6"')+T(270,246,"tu dom?","m","middle")
    for x,yy in((215,205),(325,205),(270,278)): b+=Ci(x,yy,9,A,"#fff",2)
    b+=Pa("M452 330 H345","#e03131",3)+Pa("M456 350 H340","#1971c2",3)+T(120,372,"spadek terenu →","m")+Pa("M580 130 V80 M580 80 l-9 16 M580 80 l9 16","#1d2327",3)+T(580,156,"N","n","middle")
    b+=Ci(40,440-20,0,"#fff")
    karta(0,b,"Etap 2. Szukanie i sprawdzenie działki",["pomarańczowe punkty: odwierty pod przyszłym domem","czerwona i niebieska linia: prąd i woda z drogi","droga, strony świata i spadek terenu"],"etap-02")
    # 3 projekt: rzut
    b=bg+R(110,90,420,300,"#fff","#1d2327",9)+Ln(330,90,330,390,"#1d2327",7)+Ln(330,230,530,230,"#1d2327",4)+Ln(430,230,430,390,"#1d2327",4)
    b+=Ln(170,390,270,390,"#74c0fc",7)+Ln(110,170,110,280,"#74c0fc",7)+Ln(530,130,530,190,"#74c0fc",7)
    b+=R(150,250,90,60,"#ffe8cc")+R(150,130,110,44,"#d0ebff")+R(350,110,140,34,"#ced4da")+R(350,330,60,40,"#fff")+R(448,250,64,90,"#d0ebff")
    for x,yy,s in((215,216,"salon"),(430,190,"kuchnia"),(378,300,"łazienka"),(480,372,"pokój")): b+=T(x,yy,s,"m b","middle")
    b+=Pa("M330 200 a40 40 0 0 0 -40 -40",A,2.5)+Pa("M290 160 H330",A,2.5)
    karta(0,b,"Etap 3. Program domu i wybór projektu",["rzut z meblami w skali od razu pokazuje złe przejścia","niebieskie odcinki to okna, łuk to otwierane drzwi"],"etap-03")
    b=bg+kartka(60,90,180,220,"mapa działki",6,"ok")+kartka(230,130,180,220,"projekt",6,"ok")+kartka(400,170,180,220,"decyzja",6,"ok")
    karta(0,b,"Etap 4. Projekt budowlany i formalności",["mapa od geodety, projekt od architekta, decyzja z urzędu","do budowy potrzebny jest też projekt techniczny"],"etap-04")
    b=bg+kartka(40,100,170,250,"ekipa A",8,"ok")+kartka(235,100,170,250,"ekipa B",8,"ok")+kartka(430,100,170,250,"ekipa C",3)+T(515,250,"brakuje","n","middle",f'fill="{A}" style="fill:{A}"')+T(515,272,"pozycji","n","middle",f'style="fill:{A}"')+T(125,386,"ten sam zakres","m","middle")+T(320,386,"ten sam zakres","m","middle")
    karta(0,b,"Etap 5. Wybór wykonawców i umowy",["oferty porównuje się wiersz po wierszu","najtańsza bywa ta, w której czegoś brakuje"],"etap-05")
    b=bg+kartka(60,110,150,210,"protokoły",5,"ok")+kartka(170,140,150,210,"geodeta",5,"ok")+kartka(280,170,150,210,"kierownik",5,"ok")+f'<g transform="translate(440 190) scale(.3)">'+dom(28)+'</g>'
    karta(0,b,"Etap 29. Odbiór końcowy i zakończenie budowy",["protokoły, pomiar geodety i oświadczenie kierownika","dopiero po formalnościach wolno zamieszkać"],"etap-29")
