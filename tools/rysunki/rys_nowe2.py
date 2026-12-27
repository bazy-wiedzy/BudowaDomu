from rys_jak import *
from rys_mierz import jeden,dim
ZI="#2b8a3e"
def box(x,y,w,h,s,c="#e7f5ff",k="#1864ab"):
    L=s.split("|"); return R(x,y,w,h,c,k,2,'rx="8"')+"".join(T(x+w/2,y+h/2+6+(i-(len(L)-1)/2)*20,l,"m b","middle") for i,l in enumerate(L))
# reklamacja
b=box(20,20,180,60,"wada|zdjęcie, data")+strz(204,50,232,50)+box(236,20,180,60,"pismo z żądaniem|i terminem")+strz(420,50,446,50)+box(450,20,170,60,"firma ma 14 dni|na odpowiedź")
b+=strz(535,84,535,122)+box(440,126,184,60,"naprawia","#d3f9d8",ZI)+strz(440,84,344,122)+box(236,126,180,60,"odmawia","#ffe3e3","#c92a2a")+strz(326,190,326,222)+box(236,226,180,56,"ekspertyza,|mediacja, sąd","#fff3bf","#e67700")+strz(446,82,190,122)+box(20,126,180,60,"brak odpowiedzi:|reklamacja uznana","#d3f9d8",ZI)
b+=N(20,20,1)+N(236,20,2)+N(450,20,3)+N(236,226,4)
jeden("r-reklamacja","Co się dzieje po zgłoszeniu wady",b,["Najpierw dowody, dopiero potem telefon do wykonawcy.","Pismo wysłane tak, żeby mieć potwierdzenie odbioru.","Termin dotyczy przedsiębiorcy i klienta, który buduje dom dla siebie (konsumenta).","Zanim naprawi to inna firma, wadę musi obejrzeć ktoś niezależny."],300)
# kalendarz
b=""
for i,(n,c,k,l) in enumerate((("WIOSNA","#d3f9d8",ZI,["dach i rynny","taras, elewacja","woda w ogrodzie","filtry wentylacji"]),("LATO","#fff3bf","#e67700",["klimatyzacja","drewno i fugi","fotowoltaika","drzewa przy domu"]),("JESIEŃ","#ffe8cc","#d9480f",["liście z rynien","komin i gaz","kran ogrodowy","ogrzewanie"]),("ZIMA","#e7f5ff","#1864ab",["wilgotność 40–60%","śnieg na dachu","test czujników","filtry wentylacji"]))):
    x=14+156*i; b+=R(x,14,146,200,c,k,2,'rx="10"')+T(x+73,42,n,"o b","middle")+"".join(T(x+73,78+34*j,t,"m","middle") for j,t in enumerate(l))
b+=box(14,230,300,46,"co roku: komin i gaz","#ffe3e3","#c92a2a")+box(326,230,300,46,"co 5 lat: budynek i elektryka","#ffe3e3","#c92a2a")
jeden("r-kalendarz","Dom przez cały rok",b,["Czerwone pola to kontrole wymagane prawem. Robi je osoba z uprawnieniami i zostawia protokół.","Komin i gaz dotyczą Cię tylko wtedy, gdy są w domu.","Reszta to zwykła troska: kilka godzin na kwartał."],290)
# szkielet
b=R(0,262,640,38,"grunt")+R(30,226,580,40,"beton")+R(30,218,580,8,"#111","none",0)+R(30,204,580,14,"#6b8e23","#3b4d12",1.5)+R(30,30,580,14,"#e0b070","#8a5a2b",1.5)+R(30,16,580,14,"#e0b070","#8a5a2b",1.5)
for i in range(11): b+=R(30+56.6*i,44,14,160,"#e0b070","#8a5a2b",1.5)
b+="".join(R(44+56.6*i,44,42.6,160,"#ffe066","#e6b800",1) for i in range(3,6))+R(383,44,227,160,"#d9b382","#8a5a2b",2)+R(480,44,130,160,"#74c0fc","#1864ab",2,'opacity=".85"')
b+=dim(37,120,93.6,120,"",0,0)+lb(66,108,"40–60","middle","m b")+N(16,211,1)+N(170,120,2)+N(264,120,3)+N(430,120,4)+N(545,120,5)+N(624,222,6)
jeden("r-szkielet","Z czego składa się ściana szkieletowa",b,["Podwalina: dolna belka, impregnowana, przykręcona do fundamentu. Równa z dokładnością do 5 mm.","Słupki co 40–60 cm, z suchego drewna konstrukcyjnego.","Wełna wypełnia pola bez szczelin i nie może być mokra.","Płyta poszycia usztywnia dom. Bez niej ściana złoży się jak ramka.","Wiatroizolacja chroni przed wodą i wiatrem. Od środka domu osobno: paroizolacja.","Papa oddziela drewno od betonu, żeby nie ciągnęło wilgoci."],300)
# prefabrykat
b="";u=40;x0=30
for t in range(0,15,2): b+=Ln(x0+t*u,20,x0+t*u,250,"#dee2e6",1.5)
def ps(y,s,d,t,c,k): return R(x0+s*u,y,d*u,34,c,k,2,'rx="6"')+T(x0+s*u+d*u/2,y+23,t,"m b","middle")
b+=T(x0,16,"w fabryce","m b")+ps(26,0,5,"projekt i zmiany","#e5dbff","#5f3dc4")+ps(26,5.2,4.6,"produkcja ścian","#e5dbff","#5f3dc4")
b+=T(x0,96,"na działce","m b")+ps(106,1,4,"formalności","#fff3bf","#e67700")+ps(106,6.2,3.2,"fundament","#ffe8cc","#d9480f")+ps(150,9.9,0.9,"","#d3f9d8",ZI)+ps(194,10.9,3.9,"wykończenie","#e7f5ff","#1864ab")
b+=Pa(f"M{x0+5.1*u} 14 V250","#c92a2a",3,"none",'stroke-dasharray="8 6"')+T(x0+11*u,173,"montaż: dni","m b")+N(x0+5.1*u,262,1)+N(x0+9.4*u,106,2)+N(x0+10.35*u,167,3)
jeden("r-prefabrykat","Dom z fabryki: dwie prace naraz",b,["Czerwona linia: koniec zmian. Od tego dnia gniazdko w innym miejscu kosztuje.","Fundament mierzy geodeta. Ściany z fabryki nie wybaczą krzywej płyty.","Sam montaż trwa zwykle od jednego do kilku dni. Reszta prac zajmuje kolejne miesiące."],280)
