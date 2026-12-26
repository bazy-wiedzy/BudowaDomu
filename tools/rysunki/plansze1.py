from rys_plansze import *
# działka
def dz(front): # front: strona drogi 'g','d','b' (północ u góry)
    o=R(0,0,298,170,"ziel","none",0)+R(60,24,178,122,"#dcefcf","#5c7c3a",2)
    o+={"g":R(0,0,298,20,"#adb5bd"),"d":R(0,150,298,20,"#adb5bd"),"b":R(268,0,30,170,"#adb5bd")}[front]
    h={"g":R(104,32,86,46,"#c4604a"),"d":R(104,60,86,46,"#c4604a"),"b":R(140,36,70,50,"#c4604a")}[front]
    o+=h+Ci(24,130,13,"#ffd43b","#f08c00",2)+lt(24,60,"N ↑")
    o+={"g":lt(148,120,"duży ogród w słońcu"),"d":lt(148,134,"ogród przy drodze")+lt(148,50,"cień za domem"),"b":lt(150,120,"ogród od południa")}[front]
    return o
plansza("03-wybor-dzialki/wjazd-od-polnocy-czy-od-poludnia","Skąd wjazd na działkę",[("Wjazd od północy","Dom osłania ogród od ulicy.",dz("g")),("Wjazd od południa","Słońce i ulica są po tej samej stronie.",dz("d")),("Wjazd z boku","Dobry kompromis przy szerokiej działce.",dz("b"))],"Północ jest u góry każdego rysunku.")
def st(a,b): 
    o=P([(0,a),(80,a),(218,b),(298,b),(298,170),(0,170)],"grunt")
    return o
plansza("03-wybor-dzialki/dzialka-plaska-czy-ze-spadkiem","Spadek działki",[("Płaska","Najprostszy fundament i podjazd.",zie()+dom_(94,110)),("Lekki spadek","Mało robót, dobry odpływ wody.",st(146,126)+R(100,130,110,30,"beton")+dom_(100,110,y=132)),("Duży spadek","Mury oporowe, schody albo piwnica.",st(160,72)+R(92,96,116,60,"beton")+dom_(92,116,44,36,y=96)+R(208,66,10,66,"#868e96"))])
def rura(d,c="#f08c00",w=9): return Pa(d,c,w)
plansza("07-media-i-przylacza/scieki-kanalizacja-szambo-czy-oczyszczalnia","Dokąd idą ścieki",[
 ("Kanalizacja","Rura do sieci w ulicy. Bez obsługi.",zie(90)+dom_(20,90,36,34,y=90)+rura("M66 90 V112 L266 134")+Ci(266,138,20,"#868e96")+R(230,84,68,8,"#495057")+lt(262,76,"ulica")),
 ("Zbiornik, czyli szambo","Szczelny. Wozi się go beczkowozem.",zie(90)+dom_(20,90,36,34,y=90)+rura("M66 90 V108 L180 118")+R(178,104,84,54,"beton")+R(184,126,72,26,"#8a6d3b")+R(212,86,18,18,"#495057")),
 ("Oczyszczalnia z drenażem","Woda wsiąka na własnej działce.",zie(90)+dom_(10,80,36,34,y=90)+rura("M50 90 V108 L112 114")+R(110,104,54,42,"beton")+rura("M164 118 L290 126")+krople([(190,134),(216,136),(242,138),(268,140)])),
 ("Oczyszczalnia biologiczna","Mniejsza, ale potrzebuje prądu i serwisu.",zie(90)+dom_(10,80,36,34,y=90)+rura("M50 90 V108 L122 114")+R(120,100,74,54,"beton")+"".join(Ci(x,y,5,"#fff","#1971c2",1.5) for x,y in((136,140),(150,126),(164,140),(178,122)))+R(150,72,16,28,"#2b8a3e")+Pa("M158 72 q10 -16 24 -4","#fab005",3)+rura("M194 116 L290 124","#1971c2",7))])
plansza("07-media-i-przylacza/woda-wodociag-czy-studnia","Skąd woda",[
 ("Wodociąg","Stałe ciśnienie i badana woda.",zie(90)+dom_(20,90,36,34,y=90)+rura("M290 130 H66 V90","#1971c2")+R(230,84,68,8,"#495057")+lt(262,76,"ulica")),
 ("Studnia głębinowa","Własna woda, pompa i badania.",zie(90)+dom_(20,90,36,34,y=90)+R(0,140,298,30,"#4dabf7")+R(218,70,24,96,"#dee2e6")+rura("M230 156 V104 H66 V90","#1971c2",6)+R(224,140,12,22,"#343a40")),
 ("Wodociąg i studnia do ogrodu","Dom z sieci, trawnik ze studni.",zie(90)+dom_(10,80,36,34,y=90)+rura("M0 120 H50 V90","#1971c2")+R(0,148,298,22,"#4dabf7")+R(180,72,20,92,"#dee2e6")+rura("M190 156 V80 H240","#1971c2",5)+krople([(246,66),(258,60),(270,68)])+R(210,84,88,8,"ziel"))],"Rur ze studni i z wodociągu nie wolno łączyć ze sobą.")
def sg(b): return R(0,70,298,60,"#c9ab83","#8a6a45")+R(0,130,298,40,"zwir")+lt(262,96,"słaby")+lt(262,158,"mocny")+b
plansza("06-grunt-i-woda/co-zrobic-ze-slabym-gruntem","Słaby grunt: co można zrobić",[
 ("Przesunąć dom","Najtaniej, jeśli obok jest lepiej.",P([(0,70),(130,70),(170,130),(298,130),(298,170),(0,170)],"zwir")+P([(130,70),(298,70),(298,130),(170,130)],"#c9ab83")+dom_(20,86,36,32,y=70)+R(186,36,80,34,"none","#868e96",2,'stroke-dasharray="6 5"')+strz(180,52,124,52)),
 ("Wymiana gruntu","Słabą warstwę zastępuje kruszywo.",sg(P([(70,70),(228,70),(206,130),(92,130)],"piasek"))+dom_(100,96,36,32,y=70)),
 ("Wzmocnienie podłoża","Kolumny z kruszywa lub zaczynu.",sg("".join(R(x,70,18,64,"wylewka") for x in(90,122,154,186)))+dom_(94,108,36,32,y=70)),
 ("Pale","Przenoszą dom na mocną warstwę.",sg(R(84,66,130,12,"beton")+"".join(R(x,78,11,78,"beton") for x in(92,144,196)))+dom_(94,108,36,30,y=66))],"Decyduje konstruktor na podstawie badań gruntu.")
# bryła
plansza("08-uklad-i-bryla-domu/parterowy-z-poddaszem-czy-pietrowy","Ile poziomów",[
 ("Parterowy","Bez schodów, ale duży dach i fundament.",gr()+dom_(44,210,40,36)),
 ("Z poddaszem użytkowym","Mniejszy dom, skosy w pokojach.",gr()+dom_(84,130,48,66)+okn(138,48,22,22)),
 ("Piętrowy","Pełne ściany na górze, mało miejsca na działce.",gr()+R(94,54,110,84,SC)+dw(94,54,110,24)+okn(108,64)+okn(166,64)+drz_(139,102)+okn(108,106)+okn(166,106)),
 ("Z poddaszem do adaptacji","Góra czeka na wykończenie.",gr()+dom_(84,130,48,66)+Pa("M100 88 H198 M118 88 V72 M180 88 V72","#fff",3,"none",'stroke-dasharray="6 5"')+lt(149,60,"?"))])
plansza("08-uklad-i-bryla-domu/bryla-domu","Kształt domu z góry",[
 ("Prostokąt","Najtańszy i najcieplejszy.",R(0,0,298,170,"ziel","none",0)+R(70,46,158,82,"#c4604a","#5a2417",3)+Ln(70,87,228,87,"#5a2417",3)+lt(149,154,"4 narożniki")),
 ("Litera L","Osłonięty taras, droższy dach.",R(0,0,298,170,"ziel","none",0)+P([(70,24),(228,24),(228,76),(130,76),(130,138),(70,138)],"#c4604a","#5a2417",3)+Pa("M100 138 V50 H228 M70 24 L100 50 L130 76","#5a2417",3)+R(136,82,84,50,"panel")+lt(178,112,"taras")+lt(178,156,"6 narożników")),
 ("Bryła rozczłonkowana","Dużo załamań, kosztów i ucieczek ciepła.",R(0,0,298,170,"ziel","none",0)+P([(50,50),(90,50),(90,24),(150,24),(150,44),(190,44),(190,20),(240,20),(240,80),(258,80),(258,120),(200,120),(200,136),(120,136),(120,112),(50,112)],"#c4604a","#5a2417",3)+lt(149,158,"16 narożników"))])
def gz(x,y=GY,w=64,h=40): return R(x,y-h,w,h,"#e9ecef")+R(x+8,y-30,w-16,30,"#868e96")+"".join(Ln(x+8,y-30+i*8,x+w-8,y-30+i*8,"#495057",1.5) for i in(1,2,3))
plansza("08-uklad-i-bryla-domu/garaz","Gdzie garaż",[
 ("W bryle domu","Suche przejście, mniej miejsca na pokoje.",gr()+R(50,94,200,44,SC)+dw(50,94,200,56)+gz(62)+drz_(150,102)+okn(196,106)),
 ("Dobudowany","Osobny dach, łatwiejsza izolacja.",gr()+dom_(116,130,44,50)+gz(40,w=74,h=38)+R(36,96,82,6,"#5a2417")),
 ("Wolnostojący","Hałas i spaliny z dala od domu.",gr()+dom_(130,130,44,50)+gz(14,w=70)+dw(14,98,70,22,6)),
 ("Wiata","Najtańsza. Chroni przed deszczem i śniegiem.",gr()+dom_(140,120,44,50)+R(16,84,104,8,"drewno")+R(22,92,7,46,"drewno")+R(108,92,7,46,"drewno")+auto(36,132))])
plansza("08-uklad-i-bryla-domu/piwnica","Piwnica",[
 ("Bez piwnicy","Taniej i bez ryzyka wody.",zie(96)+dom_(90,120,40,40,y=96)+R(90,96,12,26,"beton")+R(198,96,12,26,"beton")),
 ("Częściowa","Schowek lub kotłownia pod częścią domu.",zie(96)+dom_(90,120,40,40,y=96)+R(90,96,62,56,"#f1f3f5","#868e96",8)+R(198,96,12,26,"beton")),
 ("Pełna","Dużo miejsca, drogi wykop i izolacja.",zie(96)+dom_(90,120,40,40,y=96)+R(94,98,112,58,"#f1f3f5","#868e96",8)+R(80,96,6,66,"#111")+R(214,96,6,66,"#111"))])
def usl(sal,sx,sy): 
    p={"S":(104,92,90,38),"W":(104,46,38,84),"N":(104,46,90,38)}[sal]
    return R(0,0,298,170,"ziel","none",0)+R(100,42,98,92,"#f8f1e4","#495057",4)+R(*p,"#ffec99")+Ci(sx,sy,14,"#ffd43b","#f08c00",2)+lt(p[0]+p[2]/2,p[1]+p[3]/2+5,"salon")+lt(24,60,"N ↑")
plansza("08-uklad-i-bryla-domu/ustawienie-domu-wzgledem-slonca","Salon a słońce",[
 ("Salon na południe","Słońce cały dzień. Latem potrzebny okap.",usl("S",149,152)),("Salon na zachód","Ciepłe wieczory, latem łatwo o przegrzanie.",usl("W",40,88)),("Salon na wschód lub północ","Chłodniej i ciemniej po południu.",usl("N",262,40))])
# fundamenty
plansza("17-fundamenty/plyta-fundamentowa-czy-lawy","Na czym stoi dom",[
 ("Ławy i ściany fundamentowe","Beton pod ścianami, między nimi zasypka i podłoga.",zie(76)+R(60,24,24,54,"mur")+R(214,24,24,54,"mur")+R(60,78,24,48,"bloczek")+R(214,78,24,48,"bloczek")+R(46,126,52,24,"beton")+R(200,126,52,24,"beton")+R(84,88,130,50,"piasek")+R(84,76,130,12,"beton")),
 ("Płyta fundamentowa","Jedna płyta pod całym domem, ocieplona od spodu.",zie(76)+R(60,20,24,42,"mur")+R(214,20,24,42,"mur")+R(40,104,218,16,"zwir")+R(44,82,210,22,"styropian")+R(52,60,194,22,"beton")+"".join(pret(x,y,2.5) for x in range(62,244,16) for y in(66,77))),
 ("Pale lub studnie","Gdy mocny grunt jest głęboko.",zie(76)+R(0,130,298,40,"zwir")+R(60,20,24,42,"mur")+R(214,20,24,42,"mur")+R(46,62,206,20,"beton")+"".join(R(x,82,18,64,"beton") for x in(62,140,218)))],"Wybór zaczyna się od badań gruntu. Dopiero potem porównuje się koszt i czas.")
plansza("17-fundamenty/sciany-fundamentowe","Ściana fundamentowa",[
 ("Bloczki betonowe","Murowane ręcznie. Najczęstsze.",zie(60)+mur(90,24,120,110,40,22,20,"#ced4da")+R(70,134,160,26,"beton")),
 ("Pustaki szalunkowe","Puste w środku, zalewane betonem z prętami.",zie(60)+"".join(R(90+40*i,24+22*j,40,22,"#ced4da","#495057",2)+R(97+40*i,24+22*j,26,22,"beton","none",0) for i in range(3) for j in range(5))+"".join(Ln(x,12,x,146,"#7b2d12",4) for x in(110,150,190))+R(70,134,160,26,"beton")),
 ("Ściana żelbetowa","Lana w szalunku. Mocna, dobra przy wodzie.",zie(60)+R(90,24,120,110,"beton")+"".join(Ln(x,14,x,146,"#7b2d12",3) for x in(104,128,152,176,196))+"".join(Ln(96,y,204,y,"#7b2d12",3) for y in(44,72,100,124))+R(78,20,12,114,"drewno")+R(210,20,12,114,"drewno")+R(70,134,160,26,"beton"))])
def dren(k):
    o=zie(60)+R(150,14,30,120,"bloczek")+R(136,134,58,20,"beton")
    if k: o+=P([(72,60),(144,60),(144,152),(90,152)],"zwir")+Ci(116,138,11,"#fff","#1971c2",4)
    else: o+=R(142,60,8,74,"#111")
    if k==2: o+=strz(100,138,10,150)
    if k==3: o+=R(20,90,40,68,"beton")+R(26,120,28,34,"#4dabf7")+strz(104,140,62,140)+R(32,132,16,20,"#343a40")+rura("M40 132 V50 H8","#1971c2",5)
    return o
plansza("18-izolacje-przeciwwodne-i-drenaz/drenaz-opaskowy","Drenaż wokół domu",[
 ("Bez drenażu","Wystarcza w suchym piasku.",dren(0)),("Drenaż z odpływem","Rura w żwirze odprowadza wodę spadkiem.",dren(2)),("Drenaż z przepompownią","Gdy nie ma dokąd spłynąć. Potrzebny prąd.",dren(3))],"Drenaż bez odpływu zbiera wodę przy domu i szkodzi.")
# ściany
def nad(k):
    o=mur(20,14,258,150,52,26,26,"#e0a184","#a8603f")+R(90,84,118,86,"#eef5fa")
    if k==0: o+=R(62,64,174,9,"beton","#1d2327",1.5)+R(62,75,174,9,"beton","#1d2327",1.5)
    if k==1: o+="".join(Pa(f"M{x} 54 V84 h34 V54","#495057",5) for x in range(62,231,34))+R(66,58,166,20,"beton")+Ln(66,72,232,72,"#7b2d12",4)
    if k==2: o+=R(62,54,174,30,"beton")+Ln(68,78,230,78,"#7b2d12",4)+Ln(68,60,230,60,"#7b2d12",3)+R(84,84,130,8,"drewno")+R(96,92,8,78,"drewno")+R(194,92,8,78,"drewno")
    if k==3: o+=R(56,60,186,24,"#868e96","#343a40",2)+R(56,66,186,12,"#adb5bd","#343a40",1)
    return o
plansza("19-technologia-scian/nadproza","Belka nad oknem",[("Belki prefabrykowane","Kładzie się je i muruje dalej.",nad(0)),("Kształtki U zalane betonem","Rynna z pustaków, pręty i beton.",nad(1)),("Żelbet lany","Deski, pręty i beton na miejscu.",nad(2)),("Belka stalowa","Do bardzo szerokich otworów.",nad(3))])
def zap(k):
    f,g={0:("#868e96",10),1:("#495057",3),2:("#ffd43b",4)}[k]; o=R(0,0,298,170,f,"none",0)
    for j in range(5):
        for i in range(-1,5): o+=R(i*78+(39 if j%2 else 0),8+j*(34+(g if k else g)),78-(g if k==0 else 1),34,"#e0a184","#a8603f",1)
    return o
plansza("19-technologia-scian/czym-murowac","Czym skleić bloczki",[("Zaprawa zwykła","Gruba spoina, ok. 1 cm. Wybacza nierówności.",zap(0)),("Zaprawa klejowa","Spoina 1–3 mm. Wymaga równych bloczków.",zap(1)),("Piana murarska","Szybka i sucha, do dopuszczonych systemów.",zap(2))])
def tech(k):
    o=gr()
    if k==0: o+=mur(80,84,140,54,28,14,14,"#e0a184","#a8603f")+dw(80,84,140,52)+R(104,102,24,24,"#a5d8ff","#495057",2)+drz_(160,102)
    if k==1: o+=R(80,84,140,54,"#fff")+"".join(R(x,84,6,54,"drewno") for x in range(80,220,19))+R(76,80,148,6,"drewno")+R(76,133,148,6,"drewno")+Pa("M66 84 L150 32 L234 84 M108 60 V80 M150 34 V80 M192 60 V80","#b07d35",6)
    if k==2: o+=R(150,84,90,54,SC)+Ln(108,10,108,34,"#343a40",3)+Pa("M60 44 L108 30 L156 44","#343a40",2)+R(56,44,104,54,"drewno","#6b4a1c",2)+okn(76,58,26,24)+drz_(124,60,20,38)+strz(108,102,108,130)
    if k==3: o+=R(150,84,90,54,"beton")+Ln(108,10,108,34,"#343a40",3)+Pa("M60 44 L108 30 L156 44","#343a40",2)+R(56,44,104,54,"beton","#495057",2)+R(76,58,26,24,"#eef5fa")+R(124,60,20,38,"#eef5fa")+strz(108,102,108,130)
    if k==4: o+="".join(R(74,84+11*i,152,11,"#c98d52","#6b4a1c",1.5,'rx="5"')+Ci(74,89+11*i,6,"#e3b877","#6b4a1c")+Ci(226,89+11*i,6,"#e3b877","#6b4a1c") for i in range(5))+dw(74,84,152,52)+R(104,100,24,22,"#a5d8ff","#495057",2)+drz_(160,102)
    return o
plansza("19-technologia-scian/technologia-budowy-domu","Z czego zbudować dom",[("Murowany","Ciężki i popularny. Buduje się miesiącami.",tech(0)),("Szkielet drewniany","Lekki i szybki. Liczy się dokładność.",tech(1)),("Prefabrykat drewniany","Gotowe ściany z hali, montaż w kilka dni.",tech(2)),("Prefabrykat betonowy lub keramzytowy","Ciężkie gotowe ściany, montaż dźwigiem.",tech(3)),("Bale","Drewno widać w środku. Dom osiada.",tech(4))])
# stropy i schody
def strop(k):
    o=R(0,60,24,110,"mur")+R(274,60,24,110,"mur")
    if k==0: o+=R(0,60,298,40,"beton")+"".join(pret(x,92,3.5) for x in range(16,290,20))
    if k==1: o+=R(0,60,298,14,"beton")+"".join(R(x+20,74,42,30,"#e0a184","#a8603f",1.5)+Ci(x+31,90,6,"#eef5fa","#a8603f")+Ci(x+51,90,6,"#eef5fa","#a8603f")+R(x,74,20,30,"beton")+pret(x+10,97,3.5) for x in range(12,270,62))
    if k==2: o+="".join(R(x,62,72,36,"beton","#495057",2)+"".join(Ci(x+14+22*i,80,8,"#eef5fa","#495057") for i in range(3)) for x in range(5,290,72))
    if k==3: o+=R(0,60,298,28,"beton")+"".join(R(x,88,98,12,"#ced4da","#495057",2) for x in(2,100,198))+Pa("M10 88 "+" ".join(f"L{x} {70 if i%2==0 else 88}" for i,x in enumerate(range(20,290,10))),"#7b2d12",2.5)
    if k==4: o+=R(0,60,298,10,"panel")+"".join(R(x,70,18,44,"drewno","#6b4a1c",1.5) for x in range(20,280,56))+"".join(R(x+18,82,38,32,"welna") for x in range(20,240,56))+R(0,114,298,8,"#fff")
    return o
plansza("20-stropy-i-schody/rodzaj-stropu","Strop w przekroju",[("Monolityczny żelbetowy","Lany na miejscu, dowolny kształt.",strop(0)),("Gęstożebrowy","Belki, pustaki i warstwa betonu.",strop(1)),("Płyty prefabrykowane","Gotowe płyty z dźwigu, montaż w jeden dzień.",strop(2)),("Płyty typu filigran","Cienka gotowa płyta i beton na wierzchu.",strop(3)),("Drewniany","Lekki, wymaga wyciszenia kroków.",strop(4))])
def sch(k):
    o=R(0,0,298,170,"#fbf8f1","none",0); s=lambda x,y,w,h: R(x,y,w,h,"#e3b877","#6b4a1c",1.5)
    if k==0: o+="".join(s(28+20*i,60,20,50) for i in range(12))+strz(40,85,256,85)
    if k==1: o+="".join(s(70+20*i,24,20,56) for i in range(7))+"".join(s(70+20*i,90,20,56) for i in range(7))+s(210,24,50,122)+Pa("M80 118 H234 V52 H96","#1971c2",4)+strz(110,52,84,52)
    if k==2: o+="".join(s(110+20*i,90,20,56) for i in range(6))+P([(110,146),(54,146),(54,124),(110,90)],"#e3b877","#6b4a1c",1.5)+P([(54,124),(54,90),(76,90),(110,90)],"#e3b877","#6b4a1c",1.5)+"".join(s(54,70-20*i,56,20) for i in range(3))+Pa("M220 118 H82 V60","#1971c2",4)+strz(82,70,82,38)
    if k==3:
        import math
        for i in range(12):
            a,b=math.radians(30*i),math.radians(30*i+30); o+=P([(149,85),(round(149+66*math.cos(a)),round(85+66*math.sin(a))),(round(149+66*math.cos(b)),round(85+66*math.sin(b)))],"#e3b877","#6b4a1c",1.5)
        o+=Ci(149,85,8,"#495057")
    return o
plansza("20-stropy-i-schody/uklad-schodow","Schody z góry",[("Jednobiegowe","Najprostsze, ale długie.",sch(0)),("Dwubiegowe ze spocznikiem","Najwygodniejsze i bezpieczne.",sch(1)),("Zabiegowe","Oszczędzają miejsce, wąskie stopnie w zakręcie.",sch(2)),("Kręcone","Najmniej miejsca. Trudno wnieść meble.",sch(3))])
def sch2(k):
    n=7; st_=lambda i:(40+30*i,150-18*i)
    if k==0: return P([(40,168)]+[p for i in range(n) for p in((40+30*i,150-18*i),(70+30*i,150-18*i))]+[(250,66),(76,170)],"beton","#495057",2)
    if k==1: return P([(34,150),(44,166),(256,40),(246,24)],"#b07d35","#6b4a1c",1.5)+"".join(R(38+30*i,146-18*i,36,7,"#e3b877","#6b4a1c",1.5) for i in range(n))
    if k==2: return Ln(40,164,250,38,"#343a40",9)+"".join(R(38+30*i,144-18*i,36,7,"#c98d52","#6b4a1c",1.5)+Ln(56+30*i,151-18*i,56+30*i,157-18*i,"#343a40",5) for i in range(n))
    return P([(40,168)]+[p for i in range(n) for p in((40+30*i,150-18*i),(70+30*i,150-18*i))]+[(250,66),(76,170)],"#ced4da","#495057",2)+Ln(150,8,150,50,"#343a40",3)+Pa("M96 104 L150 48 L214 66","#343a40",2)
plansza("20-stropy-i-schody/rodzaj-schodow","Z czego schody",[("Żelbetowe","Lane na budowie, potem okładzina.",sch2(0)),("Drewniane samonośne","Montowane pod koniec, mogą skrzypieć.",sch2(1)),("Stalowe ze stopniami","Lekki wygląd, wymagają dobrego projektu.",sch2(2)),("Prefabrykowane betonowe","Gotowe z wytwórni, ustawia je dźwig.",sch2(3))])
# dach
def ksz(k):
    o=gr()+(R(80,92,140,46,SC)+drz_(140,102)+okn(98,104)+okn(182,104))
    if k==0: o+=P([(62,94),(92,34),(208,34),(238,94)],"dach") if False else P([(60,94),(150,30),(240,94)],"dach")
    if k==1: o+=P([(60,94),(118,40),(182,40),(240,94)],"dach")
    if k==2: o+=P([(60,94),(110,36),(190,36),(240,94)],"dach")+P([(104,94),(140,52),(176,94)],"#c4604a","#5a2417",2)+P([(180,80),(200,56),(222,80)],"#c4604a","#5a2417",2)
    if k==3: o+=R(74,82,152,12,"#495057")
    if k==4: o+=P([(220,93),(220,52),(80,93)],SC,SC)+P([(64,98),(64,88),(236,42),(236,52)],"dach")
    return o
plansza("21-dach/ksztalt-dachu","Kształt dachu",[("Dwuspadowy","Prosty, tani i szczelny.",ksz(0)),("Czterospadowy","Okapy dookoła, mniejsze poddasze.",ksz(1)),("Wielospadowy z koszami","Drogi. Każde załamanie to ryzyko przecieku.",ksz(2)),("Płaski","Pełne piętro, wymaga dobrej hydroizolacji.",ksz(3)),("Jednospadowy","Nowoczesny i prosty.",ksz(4))])
plansza("21-dach/konstrukcja-dachu","Co trzyma dach",[
 ("Więźba tradycyjna","Cieśla składa ją na miejscu. Poddasze może być puste.",R(40,130,18,40,"mur")+R(240,130,18,40,"mur")+Pa("M24 136 L149 30 L274 136","#b07d35",9)+Ln(96,78,202,78,"#b07d35",8)),
 ("Wiązary prefabrykowane","Gotowe trójkąty z hali. Belki zajmują strych.",R(40,130,18,40,"mur")+R(240,130,18,40,"mur")+Pa("M24 134 L149 30 L274 134 Z M96 74 L112 134 L149 32 L186 134 L202 74","#b07d35",6)),
 ("Strop żelbetowy","Dla dachu płaskiego.",R(40,90,18,80,"mur")+R(240,90,18,80,"mur")+R(30,64,238,26,"beton")+R(40,44,218,20,"styropian")+Ln(34,42,264,42,"#111",6))])
def dos(k):
    o=P([(20,150),(149,34),(278,150)],"dach")+P([(48,150),(149,60),(250,150)],"#fbf8f1")+R(20,150,258,20,"beton")+czl(150,150)
    if k==0: o+=Ln(196,82,230,112,"#a5d8ff",16)
    if k==1: o+=R(196,82,58,68,"#fbf8f1","#5a2417",3)+R(244,92,10,40,"#a5d8ff")+Ln(180,78,268,82,"#5a2417",8)
    if k==2: o=P([(20,150),(149,34),(278,150)],SC)+Pa("M10 158 L149 30 L288 158","#5a2417",10)+okn(110,92,34,44)+okn(154,92,34,44)+R(20,150,258,20,"beton")
    return o
plansza("21-dach/doswietlenie-poddasza","Światło na poddaszu",[("Okna dachowe","Najwięcej światła za rozsądną cenę.",dos(0)),("Lukarny","Więcej miejsca, wysoki koszt.",dos(1)),("Okna w ścianach szczytowych","Najtaniej, ale nie dla środkowych pokoi.",dos(2))])
def okp(k):
    o=gr()+R(120,70,178,68,SC)+okn(150,84,40,40)
    o+=(P([(60,74),(298,10),(298,26),(60,88)],"dach")+strz(62,30,84,60,"#f08c00",3)) if k==0 else (P([(114,72),(298,16),(298,30),(114,84)],"dach")+krople([(108,90),(112,112),(104,126)])+strz(42,62,158,106,"#f08c00",3))
    return o+(slon(24,54) if k else slon(56,18))
plansza("21-dach/okap-czy-dach-bez-okapu","Okap",[("Okap 60–90 cm","Chroni ścianę przed deszczem, a okna przed letnim słońcem.",okp(0)),("Bez okapu","Nowoczesny wygląd. Elewacja szybciej się brudzi.",okp(1))])
def pok(k):
    o=R(0,0,298,170,"#5a2417","none",0)
    if k in(0,1):
        c="#c4604a" if k==0 else "#868e96"; e="#7a2f1c" if k==0 else "#495057"
        for j in range(5,-1,-1): 
            for i in range(8): o+=Pa(f"M{i*40-10} {j*34-10} v32 q20 {14 if k==0 else 6} 40 0 v-32Z",e,1.8,c)
    if k==2:
        for j in range(4,-1,-1): o+="".join(Pa(f"M{i*34} {j*40-8} q8.5 -9 17 0 t17 0 v36 q-8.5 9 -17 0 t-17 0Z","#343a40",1.2,"#a23b3b") for i in range(-1,10))
    if k==3: o+=R(0,0,298,170,"#6c757d","none",0)+"".join(R(x,0,6,170,"#adb5bd","#343a40",1) for x in range(20,298,52))
    if k==4:
        for j in range(6,-1,-1): o+="".join(P([(i*44+(22 if j%2 else 0)-22,j*28-8),(i*44+(22 if j%2 else 0)+22,j*28-8),(i*44+(22 if j%2 else 0)+22,j*28+16),(i*44+(22 if j%2 else 0),j*28+28),(i*44+(22 if j%2 else 0)-22,j*28+16)],"#5c6b5c","#343a40",1.5) for i in range(8))
    return o
plansza("21-dach/pokrycie-dachu","Pokrycie dachu z bliska",[("Dachówka ceramiczna","Ciężka i bardzo trwała.",pok(0)),("Dachówka betonowa","Ciężka i tańsza, kolor z czasem blednie.",pok(1)),("Blachodachówka","Lekka i szybka, głośniejsza w deszczu.",pok(2)),("Blacha na rąbek","Gładka, dobra na małe spadki.",pok(3)),("Gont bitumiczny","Elastyczny, wymaga pełnego deskowania.",pok(4))])
# okna
def mon(k):
    o=R(150,100,80,70,"mur")+R(80,100,70,70,"styropian"); x={0:176,1:176,2:104}[k]
    o+=R(x,20,38,72,"#fff","#1d2327",2)+R(x+12,0,13,28,"#a5d8ff")+R(x,92,38,9,"#ffe066")
    if k: o+=Ln(x-3,84,x-3,104,"#e8590c",6)+Ln(x+41,84,x+41,104,"#1971c2",6)
    if k==2: o+=R(128,104,24,12,"#495057")+R(110,100,30,8,"#495057")
    return o+lt(70,20,"dwór")+lt(280,20,"pokój","end")
plansza("22-okna-drzwi-brama/sposob-montazu-okien","Jak osadzić okno",[("W murze na pianę","Najtaniej, najmniej szczelnie.",mon(0)),("W murze z taśmami","Szczelne od środka i od dworu.",mon(1)),("W warstwie ocieplenia","Najcieplejsze, wymaga wsporników.",mon(2))])
def szy(n,p=0): 
    x0=149-(n*8+(n-1)*34)/2; o=R(x0-6,128,n*8+(n-1)*34+12,42,"#fff","#1d2327",2)
    for i in range(n): o+=R(x0+i*42,14,8,122,"#74c0fc","#1864ab",1.5)
    for i in range(n-1): o+=R(x0+8+i*42,120,34,12,"#495057")
    o+=strz(272,60,x0+n*42-20,60,"#e03131",5)
    if p: o+=slon(24,60)+strz(44,60,x0-6,60,"#f08c00",5)+strz(x0-10,74,36,110,"#f08c00",4)
    return o
plansza("22-okna-drzwi-brama/dwie-czy-trzy-szyby","Szyby w oknie",[("Dwie szyby","Lżejsze i tańsze. Zwykle za mało dla nowego domu.",szy(2)),("Trzy szyby","Zatrzymują więcej ciepła. Dzisiejszy standard.",szy(3)),("Trzy szyby z powłoką przeciwsłoneczną","Odbijają część słońca, latem jest chłodniej.",szy(3,1))])
def osl(k):
    o=R(120,0,36,34,"mur")+R(120,140,36,30,"mur")+R(84,0,36,34,"styropian")+R(84,140,36,30,"styropian")+R(128,34,16,106,"#a5d8ff","#495057",2)+slon(*((60,12) if k==3 else (24,52)))+czl(230,168)
    if k==0: o+=R(92,34,24,10,"#495057")+"".join(Ln(94,52+12*i,114,58+12*i,"#495057",4) for i in range(7))+strz(40,58,90,72,"#f08c00",3)
    if k==1: o+=R(90,16,28,22,"#868e96")+R(100,38,8,100,"#868e96")+strz(40,58,96,80,"#f08c00",3)
    if k==2: o+=R(96,24,16,14,"#495057")+Pa("M104 38 V138","#e8590c",4,"none",'stroke-dasharray="3 3"')+strz(40,58,100,80,"#f08c00",3)
    if k==3: o+=R(24,34,96,9,"drewno")+R(28,43,7,127,"drewno")+strz(74,14,102,32,"#f08c00",3)
    if k==4: o+=R(150,32,10,12,"#868e96")+Ln(156,44,156,136,"#fff3bf",6)+strz(40,58,122,86,"#f08c00",3)+strz(160,90,204,90,"#e03131",5)
    return o
plansza("22-okna-drzwi-brama/oslony-przeciwsloneczne","Czym zatrzymać słońce",[("Żaluzje fasadowe","Listwy na zewnątrz. Cień i widok.",osl(0)),("Rolety zewnętrzne","Ciemno i cicho, chronią przed włamaniem.",osl(1)),("Screeny","Napięta tkanina na zewnątrz.",osl(2)),("Okap lub pergola","Działa sam, bez silnika.",osl(3)),("Rolety wewnętrzne","Słońce już weszło przez szybę. Najsłabsze.",osl(4))])
def brm(k):
    o=R(0,0,298,18,"beton")+R(40,18,22,60,"mur")+R(0,150,298,20,"beton")+auto(170,142)
    if k==0: o+="".join(R(46,80+17*i,8,16,"#adb5bd","#343a40",1.5) for i in range(3))+Pa("M50 78 Q50 40 90 34 H270","#495057",3)+"".join(R(92+30*i,30,28,8,"#adb5bd","#343a40",1.5) for i in range(3))
    if k==1: o+=P([(20,52),(26,44),(130,60),(126,68)],"#adb5bd","#343a40",2)+strz(20,140,14,64)
    if k==2: o+=Ci(88,46,24,"#adb5bd","#343a40",2)+Ci(88,46,14,"none","#343a40",2)+Ci(88,46,5,"#343a40")+R(48,60,6,50,"#adb5bd")
    if k==3: o=R(0,0,298,170,"#f8f1e4","none",0)+R(90,30,118,120,"#495057")+P([(90,30),(40,18),(40,164),(90,150)],"#c98d52","#5a3a1a",2)+P([(208,30),(258,18),(258,164),(208,150)],"#c98d52","#5a3a1a",2)
    return o
plansza("22-okna-drzwi-brama/brama-garazowa","Brama garażowa",[("Segmentowa","Chowa się pod sufit. Najcieplejsza.",brm(0)),("Uchylna","Tania, wychyla się na podjazd.",brm(1)),("Rolowana","Zwija się nad otworem, wolny sufit.",brm(2)),("Rozwierna","Jak duże drzwi. Zimą przeszkadza śnieg.",brm(3))])
def wyj(k):
    o=R(0,0,298,170,"#fbf8f1","none",0)+R(0,60,70,26,"mur")+R(228,60,70,26,"mur")+R(0,86,298,84,"#efe3cf","none",0)+lt(149,30,"taras")+lt(149,156,"salon")
    if k==0: o+=Ln(70,73,70,140,"#1971c2",6)+Pa("M70 140 A67 67 0 0 0 137 73","#adb5bd",2,"none",'stroke-dasharray="5 5"')+Ln(149,73,228,73,"#1971c2",6)+R(143,66,8,14,"#fff","#1d2327",1.5)
    if k==1: o+=Ln(70,70,150,70,"#1971c2",6)+Ln(78,96,150,96,"#1971c2",6)+strz(164,96,220,96,"#868e96",3)
    if k==2: o+=Ln(70,68,152,68,"#1971c2",8)+Ln(78,80,152,80,"#1971c2",8)+strz(220,80,160,80,"#868e96",3)+lt(196,112,"duże skrzydło")
    if k==3: o+=Pa("M70 73 L84 116 L98 73 L112 116 L126 73","#1971c2",6)+strz(220,96,140,96,"#868e96",3)
    return o
plansza("22-okna-drzwi-brama/wyjscie-na-taras","Wyjście na taras z góry",[("Drzwi balkonowe","Proste i szczelne, zajmują miejsce w środku.",wyj(0)),("Uchylno-przesuwne PSK","Średni otwór, wysoki próg.",wyj(1)),("Podnoszono-przesuwne HS","Wielkie szyby i niski próg.",wyj(2)),("Harmonijkowe","Otwierają całą ścianę, mniej szczelne.",wyj(3))])
def kmn(k):
    o=R(0,150,298,20,"panel")
    og=lambda x,y: Pa(f"M{x} {y} q-14 -20 4 -36 q0 14 12 18 q8 12 -2 18Z","#e8590c",1,"#ff922b")
    if k==0: o+=R(90,60,118,60,"#a5d8ff","#495057",3)+R(70,130,158,20,"#ced4da")
    if k==1: o+=R(140,0,14,60,"#343a40")+R(112,60,70,74,"#343a40",'#111',2)+R(122,72,50,40,"#fff3bf")+og(142,110)+R(118,134,8,16,"#111")+R(168,134,8,16,"#111")
    if k==2: o+=R(80,0,138,150,"#f1f3f5")+R(100,70,98,50,"#212529")+og(144,118)+Ln(110,30,188,30,"#868e96",4)
    if k==3: o+=mur(84,16,130,134,32,16,16,"#e9d8b4","#b08d57")+R(122,86,54,42,"#212529")+og(144,126)+strz(214,60,260,50,"#e03131",4)+strz(84,60,38,50,"#e03131",4)
    if k==4: o+=R(90,110,118,40,"#f8f9fa")+og(130,110)+og(156,110)
    return o
plansza("23-kominy-i-kominek/kominek","Kominek",[("Bez kominka","Bez komina, bez popiołu i przeglądów.",kmn(0)),("Wolnostojący piecyk","Szybko grzeje, niski koszt.",kmn(1)),("Kominek w zabudowie","Ozdoba salonu, wymaga miejsca.",kmn(2)),("Piec akumulacyjny","Ciężki. Oddaje ciepło wiele godzin.",kmn(3)),("Biokominek","Tylko dla ozdoby. Zużywa powietrze z pokoju.",kmn(4))])
