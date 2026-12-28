"""Im później wykryty błąd, tym droższa poprawka."""
from rys_auto import *
E=[("na papierze","gumka",36,JZ,ZI),("na budowie","dzień pracy",90,"#fff3bf","#f08c00"),("pod tynkiem","kucie i nowy tynk",160,JO,ZO),("po przeprowadzce","remont",216,"#ffe3e3",CZ)]
b=Ln(14,262,626,262,SZ,3)
for i,(a,t,h,c,s) in enumerate(E):
    x=20+i*153; b+=R(x,262-h,140,h,c,s,3)+T(x+70,262-h-10,t,"o b" if len(t)<14 else "n","middle")+T(x+70,286,a,"n","middle")
jeden("f-bledy","Ten sam błąd, cztery różne ceny",b,["Przykład: gniazdko w złym miejscu.","Dlatego najtaniej poprawia się projekt, a nie dom.","Przed każdym zakryciem zatrzymaj się i sprawdź."],300)
