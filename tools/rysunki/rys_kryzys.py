"""Gdy budowa staje: osiem sytuacji i pierwszy ruch."""
from rys_auto import *
S=[("Ktoś jest ranny","Dzwoń 112.|Nic nie ruszaj",CZ,JN if False else "#ffe3e3"),("Coś się zawaliło","Odsuń ludzi,|112, kierownik",CZ,"#ffe3e3"),
("Ekipa zniknęła","Zdjęcia, spis robót,|pismo z terminem",ZO,JO),("Firma upada","Wstrzymaj wpłaty,|idź do prawnika",ZO,JO),
("Kończą się pieniądze","Zadzwoń do banku|przed terminem",ZO,JO),("Kierownik odszedł","Stop robotom|do czasu następcy",ZO,JO),
("Przyszła kontrola","Wpuść, pokaż|dokumenty",NB,JN),("Burza lub kradzież","Zdjęcia, policja,|ubezpieczyciel",NB,JN)]
b=""
for i,(t,r,c,j) in enumerate(S):
    x=8+(i%2)*316;y=8+(i//2)*122
    b+=R(x,y,308,112,j,c,3)+T(x+154,y+32,t,"t","middle")+"".join(T(x+154,y+64+26*k,q,"o","middle") for k,q in enumerate(r.split("|")))
jeden("f-kryzys","Gdy budowa staje: pierwszy ruch",b,["Czerwone: najpierw ludzie, dopiero potem dom i papiery.","Pomarańczowe: masz kilka dni. Zbierz dowody, zanim zaczniesz dzwonić.","Niebieskie: spokojnie, to rutyna. Potrzebne są zdjęcia i dokumenty."],500)
