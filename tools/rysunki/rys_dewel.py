"""Dom od dewelopera: droga i zegar odbioru. Trzy budżety. Kalendarz zamówień."""
from rys_auto import *
# droga
K=[("Prospekt","przeczytaj cały"),("Rezerwacja","najwyżej 1% ceny"),("Umowa u notariusza","rachunek powierniczy"),("Wpłaty","za ukończone etapy"),("Odbiór z listą wad","przed aktem"),("Akt i klucze","dom jest Twój")]
b=""
for i,(t,o) in enumerate(K):
    x=8+(i%2)*316;y=8+(i//2)*96; c=(JO,ZO) if i==4 else (JN,NB)
    b+=R(x,y,308,86,c[0],c[1],3)+Ci(x+30,y+43,19,"#fff",c[1],3)+T(x+30,y+50,str(i+1),"o b","middle")+T(x+60,y+36,t,"o b")+T(x+60,y+64,o,"o")
jeden("f-deweloper","Dom od dewelopera: sześć kroków",b,["Pomarańczowe: jedyny moment, gdy masz w ręku dom i jeszcze nie akt.","Pieniądze wpłacasz na rachunek powierniczy, a nie na zwykłe konto.","Dom gotowy, kupowany od razu aktem, ma słabszą ochronę."],300)
# zegar
b=Ln(30,120,610,120,SZ,6)
for x,t,o,c in [(50,"dzień 0","protokół|z listą wad",NB),(250,"dzień 14","odpowiedź|na piśmie",ZO),(450,"dzień 30","wady|usunięte",ZI)]:
    b+=Ci(x+20,120,16,c,SZ,2)+T(x+20,90,t,"t","middle")+"".join(T(x+20,162+26*k,q,"o","middle") for k,q in enumerate(o.split("|")))
b+=T(320,44,"Zegar rusza po podpisaniu protokołu","o b","middle")
jeden("f-zegar-odbioru","Odbiór od dewelopera: 14 i 30 dni",b,["Cisza po 14 dniach znaczy, że deweloper uznał wady.","Nie zdąży w 30 dni? Musi podać nową datę i powód.","Minie też Twój dodatkowy termin? Możesz naprawić na jego koszt."],206)
# budżety
D=[("Oszczędna","100 m²",[560,120,90,116],886),("Średnia","122 m²",[792,244,130,175],1341),("Wygodna","150 m²",[1125,450,220,269],2064)]
F=[("dom","#a5d8ff",NB),("wykończenie","#ffd8a8",ZO),("wokół domu",JZ,ZI),("rezerwa","#e9ecef","#868e96")]
b=""
for i,(t,m,v,s) in enumerate(D):
    x=40+i*200;y=330
    for w,(n,c,q) in zip(v,F):
        h=w*.13;y-=h;b+=R(x,y,150,h,c,q,2)
        if h>17:b+=T(x+75,y+h/2+6,str(w),"n","middle")
    b+=T(x+75,y-10,f"{s:,}".replace(","," ")+" tys.","t","middle")+T(x+75,356,t,"o b","middle")+T(x+75,380,m,"n","middle")
for i,(n,c,q) in enumerate(F): b+=R(20+[0,90,250,400][i],396,18,18,c,q,2)+T(44+[0,90,250,400][i],411,n,"n")
jeden("f-trzy-budzety","Trzy domy, trzy budżety (tys. zł, bez działki)",b,["Metraż i standard mnożą się nawzajem.","Rezerwa to w każdej wersji 15%.","Liczby są przykładem policzonym ze stawek z 2026 roku."],422)
# zamówienia
Z=[("ekipa stanu surowego",26,40),("duże okna przesuwne",8,16),("schody na wymiar",8,12),("okna z PVC",4,8),("kuchnia",6,10),("drzwi wewnętrzne",4,10),("drewno na dach",4,6),("szafy na wymiar",4,8)]
b="";sx=lambda w:624-w*9.6
for w in (0,8,16,26,40): b+=Ln(sx(w),10,sx(w),326,"#ced4da",1.5)+T(min(sx(w),606) if w else 610,348,str(w),"n","middle")
for i,(t,a,z) in enumerate(Z):
    y=14+i*39; b+=R(sx(z),y,(z-a)*9.6,28,"#ffc078",ZO,2)+Ln(sx(a),y+14,622,y+14,ZO,2)
    if i==0: b+=T(sx(a)+10,y+8,"","n")
    b+=T(12,y+20,t,"n")
b+=T(320,372,"ile tygodni przed montażem","o b","middle")
jeden("f-zamowienia","Kiedy najpóźniej zamówić",b,["Pasek pokazuje typowe czekanie. Zamawiaj na jego lewym końcu.","Przykład: okna z PVC zamów około 8 tygodni przed montażem.","Najdłużej czeka się na dobrą ekipę, nie na materiał."],380)
