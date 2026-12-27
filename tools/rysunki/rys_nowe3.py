from rys_jak import *
from rys_mierz import jeden,dim
from rys_nowe2 import box
ZI="#2b8a3e";DR="#e0b070";DK="#8a5a2b"
# bale: osiadanie
b=R(0,284,640,26,"grunt")+R(40,256,560,30,"beton")
for i in range(7):
    y=228-28*i
    for x,w in ((50,150),(360,230)): b+=R(x,y,w,28,DR,DK,2,'rx="9"')
b+=R(50,18,540,42,DR,DK,2,'rx="9"')+R(200,60,160,34,"#ffe066","#e6b800",2)+R(208,94,144,128,"#d0ebff","#1864ab",5)+Ln(280,94,280,222,"#1864ab",4)
for x in(200,352): b+=R(x,94,8,134,"#adb5bd","#495057",1.5)
b+="".join(R(200,y,160,28,DR,DK,2,'rx="9"') for y in (228,))
b+=R(536,60,26,196,"#fff","#495057",2)+R(543,84,12,172,"#868e96","#343a40",1.5)+R(532,68,34,16,"#343a40","none",0)
b+=strz(470,72,470,150,"#c92a2a")+T(456,118,"osiada","m b","end")+N(280,77,1)+N(192,150,2)+N(549,160,3)+N(120,40,4)
jeden("d-bale","Ściana z bali się zniża",b,["Luz nad oknem, zwykle 5–8 cm, wypełniony miękkim ociepleniem i zakryty listwą.","Prowadnica: okno trzyma się jej, a bale mogą się przesuwać w dół.","Śruba pod słupem. Co kilka miesięcy obniża się ją o tyle, o ile osiadła ściana.","Osiadają bale lite, najwięcej w pierwszych dwóch latach. Rury i schody też potrzebują luzu."],310)
# gospodarczy
cols=(("SAMEMU","#d3f9d8",ZI,["sprzątanie","malowanie","panele, listwy","ogród, płot","noszenie, cięcie"]),("Z FACHOWCEM","#fff3bf","#e67700",["murowanie","ocieplenie","płyty gipsowe","rozkład rur","płytki"]),("TYLKO FACHOWIEC","#ffe3e3","#c92a2a",["gaz i komin","prąd: pomiary","dach, wysokość","zbrojenie, strop","głęboki wykop"]))
b=""
for i,(n,c,k,l) in enumerate(cols):
    x=12+208*i; b+=R(x,12,200,226,c,k,2.5,'rx="12"')+T(x+100,42,n,"o b","middle")+"".join(T(x+100,80+34*j,t,"m","middle") for j,t in enumerate(l))
jeden("d-gospodarczy","Co zrobić własnymi rękami",b,["Zielone: błąd widać od razu i łatwo go poprawić.","Żółte: naucz się przy fachowcu albo rób pod jego okiem.","Czerwone: grozi życiu, domowi albo wymaga uprawnień i protokołu."],250)
# kierunki rozbudowy
b=R(0,250,640,40,"grunt")
b+=R(210,130,200,120,"#f1f3f5","#495057",3)+Pa("M196 130 L310 50 L424 130 Z","#7a2e12",3,"#c0562f")+R(236,164,44,44,"#d0ebff","#1864ab",3)+R(336,176,42,74,"#8a5a2b","#495057",3)
b+=R(414,160,150,90,"#d3f9d8",ZI,3,'stroke-dasharray="9 6"')+strz(576,205,622,205,ZI)
b+=Pa("M210 128 V62 L310 0 L410 62 V128","#1864ab",3,"none",'stroke-dasharray="9 6"')
b+=R(262,92,96,36,"#fff3bf","#e67700",3,'stroke-dasharray="9 6"')
b+=N(488,205,1)+N(190,90,2)+N(310,110,3)+R(26,190,150,60,"#e9ecef","#868e96",2,'rx="6"')+T(101,226,"granica i media","m","middle")+N(26,190,4)
jeden("d-rozbudowa","Trzy kierunki powiększenia domu",b,["W bok: potrzebne miejsce do granicy i wolny teren bez rur.","W górę: ściany, strop i fundament trzeba było policzyć na większy ciężar.","Do środka: poddasze lub garaż przerobione na pokoje. Najmniej formalności i kopania.","Od tej strony nie rozbudujesz: tu są przyłącza albo zbyt mała odległość od sąsiada."],290)
# styk
b=R(0,214,640,86,"grunt")+R(40,150,230,64,"#f1f3f5","#495057",3)+R(296,150,300,64,"#d3f9d8",ZI,3)
b+=R(230,40,40,174,"#ced4da","#495057",3)+R(296,40,40,174,"#b2f2bb",ZI,3)+R(270,40,26,174,"#ffe066","#e6b800",2)
b+=R(206,214,88,40,"beton")+R(294,214,88,40,"beton")+Pa("M222 40 L283 22 L346 40","#343a40",5,"none")
b+=T(130,186,"stary dom","o b","middle")+T(460,186,"dobudowa","o b","middle")+strz(560,60,560,130,"#c92a2a")+T(546,100,"osiada","m b","end")+N(283,110,1)+N(250,234,2)+N(283,18,3)
jeden("d-styk","Jak łączyć nowe ze starym",b,["Szczelina, czyli dylatacja, z miękkim wypełnieniem. Każda część osiada po swojemu.","Nowy fundament na tej samej głębokości co stary. Odkopuje się go krótkimi odcinkami.","Elastyczna osłona i obróbka na styku dachu i elewacji. Tu najłatwiej o przeciek."],300)
