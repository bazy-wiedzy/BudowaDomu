"""Obrazkowy słowniczek: sześć plansz po sześć słów. Pomarańczowe = to słowo. Oraz oś dotacji."""
import textwrap
from rys_auto import *
from rys_jak import *
from rys import zapisz
from html import escape as esc
G="#ced4da";H="#ffa94d";HS="#d9480f";ZM="#a9845a"
def g(x,y,w,h,c=G,s="#868e96"): return R(x,y,w,h,c,s,1.5)
def o(x,y,w,h): return R(x,y,w,h,H,HS,3)
def po(p): return P(p,H,HS,3)
def ln(*a,c="#868e96",w=5): return Ln(*a,c,w)
def slowa(naz,tyt,pan):
    b="";y=60
    for i in range(0,len(pan),2):
        ile=1
        for j,(sl,d,op) in enumerate(pan[i:i+2]):
            x=8+j*316;l=textwrap.wrap(op,32);ile=max(ile,len(l))
            b+=f'<svg x="{x}" y="{y}" width="308" height="170" viewBox="0 0 308 170"><rect width="308" height="170" fill="#f4f7fa"/>{d}</svg><rect x="{x}" y="{y}" width="308" height="170" fill="none" stroke="#adb5bd" stroke-width="2" rx="4"/>'
            b+=f'<text x="{x+2}" y="{y+196}" style="font-size:21px;font-weight:bold">{esc(sl)}</text>'
            for q,s in enumerate(l): b+=f'<text x="{x+2}" y="{y+220+q*22}" style="font-size:18px">{esc(s)}</text>'
        y+=170+30+ile*22+26
    zapisz(naz,tyt,b,y,tyt+". "+" ".join(f"{s}: {t}" for s,_,t in pan))
gr=R(0,60,308,110,ZM,"none",0)
wyk=gr+R(70,60,168,90,"#f4f7fa","none",0)
slowa("s-fundament","Słowa: fundament",[
("Ława",wyk+g(130,30,48,90)+o(96,120,116,30),"betonowy pas pod ścianami, niesie cały ich ciężar"),
("Chudziak",wyk+g(70,132,168,18,"#e9d8a6")+o(70,112,168,20),"cienka warstwa słabego betonu, równe podłoże pod resztę"),
("Szalunek",wyk+g(112,84,84,66)+o(98,74,12,76)+o(198,74,12,76)+ln(90,150,60,100)+ln(218,150,248,100),"forma z desek lub płyt, do której wlewa się beton"),
("Zbrojenie",g(40,40,228,96)+"".join(Ln(56,62+50*i,252,62+50*i,HS,7) for i in(0,1))+"".join(Ln(76+40*i,56,76+40*i,118,HS,4) for i in range(5)),"stalowe pręty w betonie, chronią przed pękaniem"),
("Otulina",g(60,24,190,120)+Ci(110,104,13,"#495057")+Ci(200,104,13,"#495057")+o(60,120,190,24)+strz(278,96,278,118,HS,3)+strz(278,168,278,146,HS,3),"beton między prętem a brzegiem, chroni stal przed rdzą"),
("Hydroizolacja",gr+g(120,20,48,130)+o(166,20,9,130)+"".join(Ci(210+30*(i%3),84+24*(i//3),5,NB) for i in range(9)),"warstwa, która nie wpuszcza wody z ziemi do ściany"),
])
okno=R(110,64,88,70,"#d0ebff","#1864ab",2)
slowa("s-sciana","Słowa: ściana",[
("Nadproże",g(20,16,268,150)+okno+o(92,44,124,20),"belka nad oknem lub drzwiami, trzyma mur powyżej"),
("Wieniec",g(20,46,268,120)+o(20,24,268,24)+g(20,8,268,16,"#e9ecef"),"betonowa obręcz na szczycie ścian, spina cały dom"),
("Trzpień",g(20,16,268,150)+o(138,16,30,150),"betonowy słupek w murze, wzmacnia ścianę"),
("Ościeże",g(20,16,268,150)+okno+P([(98,52),(110,64),(110,134),(98,146)],H,HS,3)+P([(210,52),(198,64),(198,134),(210,146)],H,HS,3),"boczna krawędź otworu, w którym siedzi okno"),
("Ściana kolankowa",Pa("M20 100 L154 14 L288 100",CZ,8)+g(20,130,268,14)+o(40,92,20,38)+o(248,92,20,38),"niska ścianka na poddaszu, na niej opiera się dach"),
("Mostek cieplny",g(110,10,40,150)+R(80,10,30,60,"#ffec99","#f08c00",2)+R(80,100,30,60,"#ffec99","#f08c00",2)+o(20,72,130,26)+strz(60,50,16,50,CZ,5)+T(230,90,"ciepło","m b","middle"),"miejsce, którym ciepło ucieka szybciej niż obok"),
])
def kro(c="#c9a27a",s="#5c3d1e"): return Pa("M20 140 L154 24 L288 140",s,13)+Pa("M20 140 L154 24 L288 140",c,8)
slowa("s-dach","Słowa: dach",[
("Kalenica",P([(30,140),(80,40),(270,40),(290,140)],"#c0562f","#7a2e12",2)+Ln(76,40,274,40,HS,12),"najwyższa, pozioma krawędź dachu"),
("Krokiew",Pa("M154 24 L288 140","#868e96",9)+Pa("M20 140 L154 24",HS,14)+g(40,140,28,28)+g(240,140,28,28),"ukośna belka, na której leży pokrycie"),
("Jętka",kro()+o(92,78,124,14),"pozioma belka, która spina dwie krokwie"),
("Murłata",Pa("M10 128 L190 20","#5c3d1e",15)+Pa("M10 128 L190 20","#c9a27a",10)+g(66,118,56,50)+o(72,94,44,26),"belka na szczycie ściany, trzyma dół krokwi"),
("Łaty i kontrłaty",P([(20,20),(288,20),(288,160),(20,160)],"#dbe4ff",NB,1.5)+"".join(R(60+90*i,20,14,140,"#c9a27a","#5c3d1e",1.5) for i in range(3))+"".join(o(20,36+44*i,268,12) for i in range(3)),"listwy pod dachówką, robią szczelinę na powietrze"),
("Okap",Pa("M300 20 L40 120","#c0562f",16)+g(150,96,40,74)+P([(150,78),(150,96),(110,104),(40,130),(40,112)],H,HS,3)+Ci(30,130,12,G),"część dachu wystająca poza ścianę, osłania ją przed deszczem"),
])
slowa("s-strop","Słowa: strop i schody",[
("Strop",g(30,10,24,150)+g(254,10,24,150)+o(30,74,248,24),"pozioma konstrukcja między piętrami"),
("Podciąg",g(30,40,248,18)+g(30,58,20,110)+g(258,58,20,110)+o(50,58,208,28),"gruba belka pod stropem, zastępuje ścianę"),
("Stempel",g(20,30,268,22)+g(20,154,268,14,ZM)+"".join(o(60+88*i,52,12,102) for i in range(3)),"podpora, stoi pod świeżym stropem, aż beton stwardnieje"),
("Spocznik",P([(20,160),(20,138),(50,138),(50,116),(80,116),(80,94),(110,94),(110,160)],G,"#868e96",2)+P([(190,72),(218,72),(218,50),(246,50),(246,28),(288,28),(288,50),(262,50),(262,72),(236,72),(236,94),(190,94)],G,"#868e96",2)+o(104,76,96,20),"płaska część schodów między dwoma biegami"),
("Wylewka",g(20,132,268,30)+R(20,96,268,36,"#ffec99","#f08c00",2)+o(20,70,268,26)+g(20,58,268,12,"#c9a27a"),"równa warstwa na ociepleniu, na niej leży podłoga"),
("Dylatacja",g(20,70,122,60)+g(166,70,122,60)+o(142,70,24,60)+strz(100,46,136,46,HS,4)+strz(208,46,172,46,HS,4),"celowa szczelina, dzięki której materiał nie pęka"),
])
slowa("s-instalacje","Słowa: instalacje",[
("Peszel",g(20,16,268,140)+Pa("M40 40 C140 40 120 130 270 130",HS,18)+Pa("M40 40 C140 40 120 130 270 130",H,12)+Pa("M22 40 H44 M266 130 H290","#212529",4),"karbowana rurka w ścianie, chroni przewody"),
("Rozdzielacz",o(50,46,208,16)+o(50,84,208,16)+"".join(Pa(f"M{74+38*i} 62 V160",CZ,5)+Pa(f"M{88+38*i} 100 V160",NB,5) for i in range(5)),"miejsce, z którego rury rozchodzą się do pokoi"),
("Pion",g(20,76,268,16)+o(140,4,26,162)+Pa("M140 60 H50 M140 140 H50",SZ,8),"pionowa rura przez piętra, zbiera ścieki z łazienek"),
("Rewizja",Pa("M154 4 V168",SZ,30)+o(132,70,44,40)+Ci(154,90,10,"#fff",HS,3),"zamykany otwór w rurze, przez który usuwa się zator"),
("Rozdzielnica",o(80,14,148,142)+"".join(R(92+21*(i%6),30+42*(i//6),16,28,"#fff",SZ,1.5) for i in range(18)),"szafka z bezpiecznikami, stąd wychodzi prąd do domu"),
("Uziom",wyk+g(130,20,48,100)+g(96,120,116,30)+Pa("M104 140 H204",HS,9)+Pa("M204 140 H226 V30",HS,6),"metalowa taśma w fundamencie, odprowadza prąd do ziemi"),
])
slowa("s-warstwy","Słowa: ziemia i warstwy",[
("Humus",R(0,60,308,110,ZM,"none",0)+o(0,42,308,34),"żyzna wierzchnia ziemia, odkłada się ją do ogrodu"),
("Zasypka",wyk+g(96,120,116,30)+g(130,40,48,80)+o(178,60,60,60)+o(70,60,60,60),"piasek ubijany warstwami wokół fundamentu"),
("Drenaż",gr+g(90,20,40,120)+Ci(180,140,15,H,HS,4)+"".join(strz(230+20*i,92+14*i,200,132,NB,3) for i in range(2)),"rura z dziurkami, odprowadza wodę od domu"),
("Paroizolacja",R(60,14,120,142,"#ffec99","#f08c00",2)+o(182,14,9,142)+g(191,14,22,142)+T(256,50,"pokój","m b","middle")+strz(290,96,204,96,NB,4),"folia od strony pokoju, nie wpuszcza pary do ocieplenia"),
("Membrana",R(60,40,190,100,"#ffec99","#f08c00",2)+o(60,28,190,10)+"".join(strz(90+60*i,100,90+60*i,14,NB,3) for i in range(3)),"folia od zewnątrz: zatrzymuje deszcz, wypuszcza parę"),
("Wysadzina",P([(0,70),(90,70),(154,40),(218,70),(308,70),(308,170),(0,170)],ZM,"none",0)+P([(90,70),(154,40),(218,70),(200,110),(108,110)],H,HS,3)+strz(154,150,154,112,NB,6)+T(154,166,"lód","m b","middle"),"grunt podniesiony przez mróz, potrafi złamać fundament"),
])
# oś dotacji
X=[8,220,432];b=""
for x,t,c,s,l in zip(X,("przed budową","w budowie","po odbiorze"),(JN,JO,JZ),(NB,ZO,ZI),(["gwarancja wkładu","do 100 tys. zł","VAT 8% od firmy"],["Moje Ciepło","do 7 lub 21 tys. zł","do 26.02.2027"],["deszczówka: 8 tys. zł","magazyn: 16 tys. zł","ulga podatkowa*"])):
    b+=R(x,14,200,150,c,s,3)+T(x+100,44,t,"t","middle")+"".join(T(x+100,82+30*i,a,"o b" if i==0 else "o","middle") for i,a in enumerate(l))
b+=strz(210,184,424,184,SZ,4)
jeden("f-dotacje","Kiedy jakie wsparcie przy nowym domu",b,["Przed budową liczy się głównie finansowanie, a nie dotacja.","Moje Ciepło: pompa musi już działać i być opłacona w dniu wniosku.","Większość dopłat zwraca pieniądze już wydane. Najpierw płacisz całość.","* Tylko za prace zrobione po zakończeniu budowy, nigdy w jej trakcie."],196)
