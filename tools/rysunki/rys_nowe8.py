from rys_jak import *
from rys_mierz import jeden,dim
ZI="#2b8a3e";CZ="#c92a2a";NB="#1971c2"
def os(x,y,c): return Ci(x,y,13,c,"#1d2327",2)+Pa(f"M{x-20} {y+48} Q{x-20} {y+16} {x} {y+16} Q{x+20} {y+16} {x+20} {y+48}Z","#1d2327",2,c)
# budowa na odległość
b=R(0,220,640,50,"grunt")+Pa("M392 112 L506 40 L620 112Z","#7a2e12",3,"#c0562f")+R(412,112,188,108,"mur","#495057",3)+R(440,134,50,44,"#a5d8ff","#1864ab",2)+R(530,150,40,70,"drewno")
b+=R(330,96,8,124,"#495057")+R(318,80,40,20,"#343a40")+Pa("M358 90 L412 70 M358 92 L412 128",NB,2)+T(338,68,"kamera","m b","middle")
b+=os(90,70,"#74c0fc")+R(124,72,34,54,"#343a40","#1d2327",2)+R(128,78,26,40,"#d0ebff","none",0)+T(96,146,"Ty","o b","middle")
b+=os(360,168,"#ffd43b")+T(248,212,"ktoś na miejscu","o b","middle")
b+=strz(330,150,170,96,ZI)+strz(170,122,318,176,CZ)+T(222,82,"raport i zdjęcia","m b","middle")+T(150,184,"decyzje i zgoda","m b","middle")
b+=N(108,30,1)+N(388,150,2)+N(250,104,3)+N(256,160,4)+N(294,90,5)
jeden("o-na-odleglosc","Budowa, gdy Ciebie nie ma",b,["Masz jedną godzinę w tygodniu tylko na budowę.","Jedna osoba na miejscu ma pisemną umowę i pełnomocnictwo.","Co tydzień dostajesz zdjęcia, listę prac i pytania.","Odpowiadasz na piśmie. Bez Twojej zgody nie ma zmian ani zapłaty.","Kamera pokazuje postęp, ale nie zastąpi inspektora."],270)
# dwupokoleniowy
b=R(0,236,640,34,"grunt")+Pa("M96 74 L320 8 L544 74Z","#7a2e12",3,"#c0562f")+R(120,74,400,162,"#fff","#495057",5)+R(120,148,400,14,"beton")
b+=R(123,77,394,71,"#e7f5ff","none",0)+R(123,162,394,71,"#fff3bf","none",0)+T(330,118,"mieszkanie młodszych","o b","middle")+T(330,204,"mieszkanie rodziców","o b","middle")
b+=R(140,184,32,49,"drewno")+R(468,184,32,49,"drewno")+Pa("M470 162 L450 176 V190 H430","none",0)
b+="".join(R(540+18*i,236-16*i-16,18,16*(i+1),"beton") for i in range(0))
b+=R(528,162,92,8,"#495057")+"".join(R(604-13*i,170+9*i,14,6,"#868e96") for i in range(7))+R(486,100,30,48,"drewno")+Ln(528,118,528,162,"#495057",3)+Ln(528,120,620,120,"#495057",3)+Ln(620,120,620,162,"#495057",3)
b+=R(24,150,60,76,"#dee2e6","#495057",2)+Ci(54,172,11,"#fff",NB,3)+Ci(54,202,11,"#fff",CZ,3)+T(54,142,"liczniki","m b","middle")
b+=R(196,150,60,10,"#ffd43b","none",0)
b+=N(156,172,1)+N(560,146,2)+N(226,155,3)+N(74,226,4)+N(410,226,5)
jeden("o-dwupokoleniowy","Jeden dom, dwa niezależne mieszkania",b,["Osobne wejście dla rodziców, bez stopni.","Drugie wejście: schody zewnętrzne albo wspólna, zamykana klatka.","Strop z warstwą tłumiącą kroki. To najważniejszy element spokoju.","Osobne liczniki albo przygotowane na nie miejsce.","Na dole pełne życie: kuchnia, sypialnia i prysznic bez progu."],270)
# dzieci
b=R(20,16,600,238,"#fff8ec","#495057",5)+R(20,244,600,12,"drewno")
b+="".join(R(60+26*i,244-22*(i+1),26,22*(i+1),"beton") for i in range(6))+Ln(60,170,216,38,"#495057",5)+"".join(Ln(66+13*i,(170-11*i),66+13*i,(238-11*i) if 0 else 244-22*((i*13+6)//26+1)+4,"#868e96",3) for i in range(12))+R(44,186,10,58,ZI)
b+=R(276,60,90,92,"#a5d8ff","#fff",8)+R(276,60,90,92,"none","#1d2327",2)+R(352,102,12,18,CZ)
b+=R(410,164,110,80,"#e9ecef","#495057",2)+R(410,156,110,8,"#495057")+Ci(436,150,9,"#868e96")+Ln(436,150,470,150,"#495057",5)+R(420,176,90,34,"#343a40")+R(454,214,22,8,CZ)
b+=R(548,110,56,134,"#c9a27a","#5c3d1e",2)+R(560,84,30,18,"#fff","#495057",1)+Ln(576,110,576,92,"#495057",4)+R(568,86,18,8,"#343a40")
b+=R(290,226,22,16,"#fff","#495057",2)+Ci(296,234,2,"#1d2327")+Ci(306,234,2,"#1d2327")
b+=N(150,60,1)+N(36,200,2)+N(384,110,3)+N(472,138,4)+N(560,140,5)+N(328,232,6)
jeden("o-dzieci","Gdzie dziecko może zrobić sobie krzywdę",b,["Balustrada: pionowe szczeble, odstępy najwyżej 10–12 cm.","Bramka na dole i na górze schodów, przykręcona, a nie wciśnięta.","Klamka z kluczykiem lub blokadą. Pod oknem nic do wspinania.","Garnki uchem do ściany, blokada piekarnika i płyty.","Regał przykręcony do muru. Szuflady działają jak drabina.","Gniazda z przesłonami i osobne zabezpieczenie obwodów."],266)
