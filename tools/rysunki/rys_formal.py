"""Formalności przy małych budowlach, stan 28.12.2026."""
from rys_auto import *
def kf(x,c,st,t,l): return R(x,12,306,300,c,st,3)+T(x+153,42,t,"t","middle")+"".join(T(x+14,76+29*i,a,"o b")+T(x+292,76+29*i,b,"o","end") for i,(a,b) in enumerate(l))
b=kf(8,JZ,ZI,"Bez formalności",[("wiata przy domu","do 50 m²"),("altana","do 35 m²"),("taras","do 35 m²"),("basen, oczko","do 50 m²"),("ogrodzenie","do 2,2 m"),("mur oporowy","do 0,8 m"),("deszczówka","do 5 m³"),("magazyn energii","do 30 kWh")])
b+=kf(326,JO,ZO,"Zgłoszenie",[("garaż","do 35 m²"),("budynek gospodarczy","do 35 m²"),("ganek, oranżeria","do 35 m²"),("taras","ponad 35 m²"),("ogrodzenie","ponad 2,2 m"),("deszczówka","5–15 m³"),("szambo","do 10 m³"),("zbiornik na gaz","do 7 m³")])
jeden("f-formalnosci","Co postawisz przy domu i jak",b,["Zielone: nie idziesz do urzędu, ale plan miejscowy i odległości nadal obowiązują.","Pomarańczowe: składasz zgłoszenie i czekasz 21 dni na ewentualny sprzeciw.","Więcej niż podane limity: zwykle pozwolenie na budowę. Liczy się też liczba budynków na działce."],326)
b=kar(10,14,190,60,"do 31 grudnia 2026",'#dee2e6')+kar(10,120,190,60,"od 1 stycznia 2027",JO,ZO)
b+=strz(204,44,252,44,SZ,4)+strz(204,150,252,150,ZO,4)+kar(258,14,372,60,"o WZ może wystąpić każdy",'#f1f3f5',SZ,"o b")
b+=kar(258,102,372,96,"tylko ten, kto ma prawo|do dysponowania działką|na cele budowlane",JO,ZO)
jeden("f-wz-2027","Kto może wystąpić o warunki zabudowy",b,["Liczy się dzień wszczęcia sprawy. Wcześniejsze wnioski idą starym trybem.","Kupujesz działkę? Wniosek składa sprzedający albo Ty, z umową, która daje Ci prawo do budowy.","Do wniosku dołącza się oświadczenie. Za nieprawdę grozi odpowiedzialność karna."],214)
