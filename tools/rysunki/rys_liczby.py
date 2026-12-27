from rys_jak import *
from rys_mierz import jeden,dim
B="#1c7ed6"
# schody, balustrada, okno
b=R(0,300,640,30,"beton")
pts=[(60,300)]
for i in range(5): pts+=[(60+i*56,300-(i+1)*36),(60+(i+1)*56,300-(i+1)*36)]
pts+=[(340,300)]; b+=P(pts,"beton")
b+=Ln(88,264,88,170,"#495057",4)+Ln(312,120,312,26,"#495057",4)+Pa("M88 170 L312 26","#495057",6)
b+=dim(200,192,200,102,"",0,0)+lb(228,150,"min. 90","start","m b")+dim(46,300,46,264,"",0,0)+lb(20,252,"maks. 19","start","m b")
b+=R(430,30,190,270,"mur")+R(462,70,126,110,"#d0ebff","#1864ab",3)+Ln(525,70,525,180,"#1864ab",3)+R(452,180,146,10,"#fff")+dim(525,190,525,300,"min. 85",0,0)
b+=N(20,284,1)+N(150,214,2)+N(268,34,3)+N(446,250,4)
jeden("l-schody-okna","Schody, balustrada i parapet (cm)",b,["Stopień ma najwyżej 19 cm. Wygodniej jest 16–18 cm.","Dwie wysokości i jedna szerokość stopnia: razem 60–65 cm. Bieg ma co najmniej 80 cm szerokości.","Balustrada: co najmniej 90 cm. Odstępów przepis w domu jednorodzinnym nie określa, ale przy dzieciach przyjmij najwyżej 12 cm.","Parapet: co najmniej 85 cm nad gotową podłogą. Niższe okno potrzebuje balustrady albo wytrzymałego szkła. Nie dotyczy wyjścia na taras ani okna nisko nad ziemią."],330)
# łazienka
b=R(0,300,640,20,"#8a6a45")+R(30,60,150,240,"#ffc9c9","#c92a2a",2,'opacity=".75"')+R(180,60,150,240,"#ffe8a3","#e67700",2,'opacity=".75"')+R(330,20,300,280,"#d3f9d8","#2b8a3e",2,'opacity=".6"')
b+=P([(36,230),(174,230),(164,294),(46,294)],"#fff","#495057",3)+dim(180,48,330,48,"60 cm",0,0)+dim(16,60,16,300,"",0,0)+lb(105,140,"225 cm","middle","m b")
b+=R(470,170,40,40,"#fff","#1d2327",3)+Ci(483,190,4,"#1d2327")+Ci(497,190,4,"#1d2327")+R(400,214,64,86,"#fff","#495057",3)+Ci(432,260,22,"#d0ebff","#495057",3)
b+=N(105,100,1)+N(255,160,2)+N(560,120,3)
jeden("l-strefy-lazienki","Łazienka: gdzie wolno dać gniazdko",b,["Nad wanną i prysznicem: żadnych gniazd.","Pas 60 cm wokół wanny lub kabiny, do wysokości 225 cm: też bez gniazd.","Dopiero tutaj może być gniazdko i pralka. Obwód chroni wyłącznik różnicowoprądowy 30 mA."],320)
# mur
b=""
w,h=128,60
for r in range(4):
    off=0 if r%2 else -48
    for i in range(-1,6):
        x=20+off+i*w
        x0,x1=max(20,x),min(420,x+w)
        if x1>x0: b+=R(x0,40+r*h,x1-x0,h,"#e08e6d","#fff",3)
b+=Ln(20+w,100,20+w,160,"#1d2327",4)+Ln(20+w-48,160,20+w-48,220,"#1d2327",4)+Pa(f"M{20+w-48} 232 V244 H{20+w} V232","#1d2327",3)+lb(20+w-24,266,"min. 10 cm","middle","m b")
b+=P([(520,280),(580,280),(596,40),(536,40)],"#e08e6d","#5a2417",2)+Pa("M520 280 V30","#1971c2",3,"none",'stroke-dasharray="8 6"')+dim(520,34,536,34,"",0,0)+lb(528,22,"do 2 cm","middle","m b")+N(200,130,1)+N(558,170,2)
jeden("l-mur","Mur: przesunięcie spoin i pion",b,["Pionowe spoiny w kolejnych warstwach mijają się. Dla bloczków wysokości ok. 25 cm: co najmniej 10 cm.","Ściana na jednym piętrze może odchylić się od pionu najwyżej o 2 cm. To granica, a nie cel: dobry murarz robi to dokładniej."],290)
# komin
b=R(0,30,640,240,"#f1f3f5","none",0)+R(270,20,100,260,"#adb5bd","#1d2327",2)+R(294,20,52,260,"#495057")+R(20,130,152,40,"#c98b4e","#5a3a1a",2)+R(446,130,174,40,"#c98b4e","#5a3a1a",2)+R(428,122,18,56,"#fff","#1d2327",2)
b+=dim(172,150,270,150,"30 cm",0,-12)+dim(370,150,428,150,"15 cm",0,-12)+N(90,104,1)+N(436,204,2)+N(320,150,3)+N(500,104,1)
jeden("l-komin","Drewno przy kominie",b,["Drewniana belka lub krokiew.","Osłona: tynk 25 mm na siatce lub równorzędna okładzina. Z nią wystarcza 15 cm, bez niej 30 cm.","Komin z piecem lub kominkiem. Komin systemowy ma własną instrukcję: jeśli dekarz powołuje się na mniejszy odstęp, poproś o nią i zapytaj kominiarza."],280)
# beton: dni
D=[("25°C i więcej",2.5,5),("15–25°C",4,9),("10–15°C",7,13),("5–10°C",9,18)]
b="";k=24.5
for d in range(0,19,3): b+=Ln(150+d*k,14,150+d*k,262,"#dee2e6",1.5)+T(150+d*k,282,str(d),"m","middle")
for i,(n,a,c) in enumerate(D):
    y=22+60*i; b+=T(140,y+30,n,"m b","end")+R(150,y,a*k,22,B)+R(150,y+24,c*k,22,"#0b4a86")+T(156+a*k,y+17,str(a).replace('.',','),"m b")+T(156+c*k,y+41,str(c),"m b")
b+=N(150+2.5*k+52,34,1)+N(150+5*k+40,60,2)
jeden("l-beton-dni","Ile dni chronić świeży beton",b,["Jasny pasek: minimum, gdy beton ma osiągnąć połowę wytrzymałości.","Ciemny pasek: gdy ma osiągnąć 70%. Dobry cel dla stropu i widocznych powierzchni.","Dla betonu o średnim tempie twardnienia. Wolny beton potrzebuje dłużej. Liczy się temperatura samego betonu, a poniżej 5°C dni się nie wliczają."],290)
