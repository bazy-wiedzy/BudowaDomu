"""Pogoda, oględziny używanego domu, wnętrza."""
from rys_auto import *
from rys_slowa import slowa,g,G,H,HS,ZM
# dom i pogoda
b=R(0,250,640,40,"#d3f9d8","none",0)+R(190,120,260,130,"#fff",SZ,3)+P([(160,120),(320,36),(480,120)],"#c0562f","#7a2e12",3)+R(230,150,50,50,"#a5d8ff",NB,2)+R(360,150,50,50,"#a5d8ff",NB,2)+Pa("M470 124 V250",SZ,7)+P([(400,74),(440,95),(424,104),(384,83)],"#364fc7",SZ,2)+R(0,274,640,16,ZM,"none",0)+Pa("M300 274 H420",CZ,8)
for i,(x,y,cx,cy) in enumerate([(166,60,210,92),(560,60,428,90),(560,170,474,180),(80,230,200,244),(360,226,360,272),(110,150,228,170)]):
    b+=Ln(x,y,cx,cy,SZ,2)+Ci(x,y,17,"#fff",SZ,3)+T(x,y+7,str(i+1),"o b","middle")
jeden("f-pogoda","Dom i zła pogoda: sześć miejsc",b,["Brzegi dachu: tu wiatr szarpie najmocniej. Klamry i wkręty.","Panele i okna dachowe: grad. Pytaj o klasę odporności.","Rynny i rury: muszą zabrać ulewę i odprowadzić ją od domu.","Teren ze spadkiem od ścian i zapas nad ziemią.","Odpływ w najniższym pomieszczeniu: zawór przeciw cofaniu.","Okna: rolety chronią, ale przy wichurze czasem lepiej je podnieść."],290)
# wiatr na dachu
b=P([(20,20),(620,20),(620,230),(20,230)],"#ffc9c9",CZ,3)+R(80,60,480,130,"#b2f2bb",ZI,2)+R(400,90,50,40,G,SZ,2)+R(388,78,74,64,"none",CZ,4)+T(240,132,"środek dachu","t","middle")+T(320,48,"brzegi: 2–3 razy silniej","o b","middle")+T(425,164,"komin","n","middle")
jeden("f-wiatr-dach","Dach z góry: gdzie wiatr szarpie",b,["Czerwone pola: każda dachówka przymocowana.","Tak samo wokół komina, okien dachowych i w koszach.","W wietrznej okolicy przymocuj także środek."],250)
# oględziny
K=[("0:00","Okolica","hałas, sąsiedzi, dojazd"),("0:15","Z zewnątrz","dach, rysy, rynny"),("0:35","Piwnica i dół","zapach, plamy, woda"),("0:55","Strych","latarka, drewno, komin"),("1:15","Pokoje","okna, podłogi, narożniki"),("1:35","Instalacje","prąd, woda, ogrzewanie"),("1:50","Papiery","rachunki i dokumenty")]
b=Ln(64,20,64,404,SZ,5)
for i,(h,t,o) in enumerate(K):
    y=8+i*58; b+=R(110,y,520,50,(JN,JZ)[i%2],(NB,ZI)[i%2],2)+Ci(64,y+25,27,"#fff",SZ,3)+T(64,y+31,h,"n","middle")+T(126,y+32,t,"o b")+T(290,y+32,o,"o")
jeden("f-ogledziny-domu","Używany dom: oględziny w dwie godziny",b,["Zacznij od dołu i od strychu. Salon obejrzysz na końcu.","Przyjdź drugi raz, po deszczu i wieczorem.","Na drugą wizytę zabierz fachowca."],420)
# światło
b=R(10,10,620,230,"#343a40",SZ,3)+R(10,214,620,26,"#5c3d1e","none",0)
def st(x,y,w,h): return P([(x-10,y),(x+10,y),(x+w,y+h),(x-w,y+h)],"#ffe066","none",0).replace("<polygon",'<polygon opacity=".55"') 
b+=st(200,34,120,180)+R(180,18,40,16,"#fff",SZ,2)+st(440,96,46,84)+Pa("M480 214 V80 L440 90",G,5)+Ci(440,94,9,"#ffe066","#f08c00",2)+R(520,60,90,50,"#74c0fc",SZ,2)+R(516,50,98,8,"#ffe066","#f08c00",2)+R(380,180,70,34,"#ffa94d",SZ,2)+R(90,190,120,24,"#adb5bd",SZ,2)
for i,(x,y) in enumerate([(200,60),(500,170),(566,130)]): b+=Ci(x,y,16,"#fff",SZ,3)+T(x,y+7,str(i+1),"o b","middle")
jeden("f-trzy-swiatla","Trzy światła w jednym pokoju",b,["Ogólne: żeby niczego nie szukać i nie potknąć się.","Do pracy: tam, gdzie czytasz, gotujesz, kroisz.","Dla nastroju: pasek za obrazem, mała lampka, półka.","Każde na osobnym włączniku."],250)
# kolory
b="".join([R(20,20,360,150,"#f1e9dc",SZ,2),R(380,20,180,150,"#8aa399",SZ,2),R(560,20,60,150,"#d9480f",SZ,2)])+T(200,90,"60%","t","middle")+T(200,120,"ściany, duże meble","o","middle")+T(470,90,"30%","t","middle")+T(470,120,"sofa, zasłony","o","middle")+T(590,90,"10%","t","middle")
jeden("f-kolory","Kolory w pokoju: 60, 30 i 10",b,["Najwięcej spokojnego koloru, bo patrzysz na niego codziennie.","Drugi kolor na większych rzeczach, które da się wymienić.","Mocny kolor tylko w dodatkach: poduszka, obraz, krzesło."],190)
# kolejność
Z=[("1","Plan w skali","meble na rzucie"),("2","Światło i prąd","przed tynkami"),("3","Podłogi i drzwi","jeden kolor bazowy"),("4","Zabudowy","kuchnia, szafy"),("5","Duże meble","łóżko, sofa, stół"),("6","Dodatki","po miesiącu mieszkania")]
b=""
for i,(n,t,o) in enumerate(Z):
    x=8+(i%2)*316;y=8+(i//2)*92
    b+=R(x,y,308,82,(JN,JO,JZ)[i//2],(NB,ZO,ZI)[i//2],3)+Ci(x+32,y+41,19,"#fff",SZ,3)+T(x+32,y+48,n,"o b","middle")+T(x+64,y+36,t,"o b")+T(x+64,y+62,o,"o")
jeden("f-kolejnosc-wnetrz","Urządzanie domu: sześć kroków",b,["Dekoracje na końcu. Najpierw to, czego nie da się przesunąć.","Zostaw część budżetu na rzeczy, których brak zauważysz później."],288)
