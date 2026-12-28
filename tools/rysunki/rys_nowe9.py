"""Rysunki do działów 74-75: wynajem, basen i sauna."""
from rys_auto import *
b=R(20,20,600,34,JZ,ZI,2)+T(320,43,"roczny czynsz: 42 000 zł","o b","middle")
x=20
for w,c,s,t in((50,"#ffe3e3",CZ,"3,5"),(51,JO,ZO,"3,6"),(43,JO,ZO,"3"),(29,JO,ZO,"2"),(427,JZ,ZI,"zostaje ok. 29,9 tys. zł")): b+=R(x,84,w,60,c,s,2)+T(x+w/2,120,t,"m b" if w<100 else "o b","middle"); x+=w
b+=N(45,166,1)+N(95,166,2)+N(142,166,3)+N(178,166,4)+N(406,166,5)
jeden("o-najem","Ile zostaje z czynszu 3500 zł, tys. zł rocznie",b,["Jeden miesiąc w roku mieszkanie stoi puste.","Podatek: 8,5% czynszu do 100 tys. zł rocznie. Tu liczony z zapasem, od pełnej kwoty.","Odkładasz na naprawy i odświeżenie.","Ubezpieczenie, podatek od nieruchomości, przeglądy.","To dopiero wynik przed ratą kredytu i bez wliczania własnej pracy."],190)
b=R(0,0,640,290,"#e7f5ff","none",0)+R(0,120,640,170,"grunt")+Pa("M210 120 V214 L360 238 H500 V120Z",NB,4,"#74c0fc")+R(190,108,20,12,"beton")+R(500,108,24,12,"beton")
b+=Ln(210,108,500,108,"#343a40",6)+R(556,64,66,56,"#dee2e6",SZ,2)+T(589,96,"filtr","m b","middle")+Pa("M500 134 H590 V120 M500 220 H610 V120",SZ,5)
b+="".join(Ln(24+16*i,56,24+16*i,120,SZ,3) for i in range(9))+Ln(20,62,156,62,SZ,4)+Ln(20,100,156,100,SZ,3)+R(150,54,12,66,ZI)
b+=dim(238,124,238,212,"1,2 m",34,4)+dim(470,124,470,234,"1,5 m",-34,4)
b+=R(196,222,320,16,"none","none",0)+Pa("M196 222 L356 250 H514","#e8590c",5,"none",'stroke-dasharray="10 5"')
b+=N(176,78,1)+N(355,92,2)+N(640-22,48,3)+N(300,250,4)+N(350,180,5)
jeden("o-basen","Basen bezpieczny i wygodny",b,["Ogrodzenie i furtka zamykana sama. Dziecko tonie cicho i szybko.","Pokrywa: mniej liści, mniej ciepła ucieka i mniej chemii.","Filtr i pompa blisko, w suchym miejscu, z prądem od elektryka.","Równe, zagęszczone dno. Przy wodzie w gruncie także drenaż.","Stopniowa głębokość. Na 1,5 metra większości dorosłych w zupełności starczy."],290)
b=R(70,20,500,236,"#c9a27a","#5c3d1e",8)+R(88,38,464,200,"#f3e3c8","none",0)
b+=R(300,150,240,12,"drewno")+R(400,100,140,12,"drewno")+Ln(310,162,310,238,"#5c3d1e",5)+Ln(530,112,530,238,"#5c3d1e",5)
b+=R(110,176,70,62,"#495057","#1d2327",2)+"".join(Ci(120+17*i,170,9,"#868e96","#1d2327",1.5) for i in range(4))+R(196,160,8,78,"#5c3d1e")
b+=strz(30,226,108,226,NB,7)+strz(540,54,622,54,CZ,7)+Pa("M145 156 Q160 70 300 60 T520 54",CZ,3,"none",'stroke-dasharray="7 6"')
b+=R(74,24,492,8,"#ced4da","none",0)
b+=N(48,200,1)+N(604,30,2)+N(222,176,3)+N(470,80,4)+N(320,28,5)
jeden("o-sauna","Sauna: skąd wchodzi i dokąd uchodzi powietrze",b,["Świeże powietrze wchodzi nisko, przy piecu.","Zużyte uchodzi wysoko, po przeciwnej stronie.","Barierka z drewna chroni przed oparzeniem.","Na górze jest najgoręcej, dlatego początkujący siadają niżej.","Pod deskami folia aluminiowa i wełna. Bez nich para wejdzie w ścianę."],276)
