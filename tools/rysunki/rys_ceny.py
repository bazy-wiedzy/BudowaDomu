"""Wykresy cen opcji i wstawki "Ile to kosztuje". Ceny: 26.12.2026."""
import re,sys
from rys_jak import *
from rys_mierz import jeden
R0='/home/claude/budowadomu/'
f=lambda v:f"{v:,}".replace(","," ")
M='https://muratordom.pl/'
S={
'pw1':('uArchitekta: czy piwnica się opłaca w 2026','https://www.uarchitekta.pl/porada/piwnica-w-nowym-domu,490'),
'pw2':('Strzelec-Południe: piwnica 100 m²','https://strzelec-poludnie.pl/koszt-budowy-piwnicy-100m2'),
'pw3':('Bol-Trans: piwnica 100 m² w 2026','https://bol-trans.com.pl/ile-kosztuje-budowa-piwnicy-100-m2-w-2026'),
'sg1':('PlansPlace: koszt słabego gruntu 2026','https://plansplace.pl/blog/slaby-grunt-koszt-fundamentow-2026'),
'sg2':('Grunt to Fundament: wymiana gruntu','https://grunttofundament.pl/poradnik/wymiana-gruntu-pod-fundamenty/'),
'sg3':('Cenniki Budowlane: fundamenty 2026','https://cennikibudowlane.com.pl/blog/ile-kosztuja-fundamenty/'),
'm1':('Metcon: budowa domu 70 m²','https://metcon.com.pl/ile-kosztuje-budowa-domu-70m2/'),
'm2':('Dobrze Mieszkaj: dom 70 m² w 2026','https://www.dobrzemieszkaj.pl/najlepsze_domy/domy/331/dom_70_m_tyle_kosztuje_budowa_w_2026_roku,320908.html'),
'al':('tryX: cennik okien 2026','https://tryx.pl/wymiana-okien-cennik'),
'pi1':('Wilda Corner: izolacja termiczna 2026','https://wilda-corner.pl/izolacja-termiczna-cena-za-m2'),
'pi2':('Doradca Budowlany: ocieplenie domu 2026','https://doradca-budowlany.pl/ile-kosztuje-ocieplenie-domu-w-2026/'),
'ba1':('Tiny House Polska: koszt domu z bali 2026','https://tinyhousepolska.pl/koszt-budowy-domu-z-bali/'),
'ba2':('Krismag: dom z bali, przewodnik 2026','https://krismag.pl/marzysz-o-domu-z-bali-przewodnik-2026-koszty-formalnosci-budowa'),
'ba3':('Zajkowska: dom z bali 2026','https://zajkowska.com.pl/dom-z-bali-2026-oplacalna-inwestycja-czy-kosztowna-nostalgia'),
'wy1':('Bud-Dom: wylewki maszynowe 2026','https://www.bud-dom.com.pl/wylewki-maszynowe-cena-za-m%C2%B2-z-materialem-w-2026-roku/'),
'wy2':('Owens Corning: kosztorys wylewek','https://owenscorning.com.pl/koszt-wylewek-maszynowych-z-materialem/'),
'og4':('Market Jamar: ogrodzenie działki','https://marketjamar.pl/ogrodzenie-dzialki-materialy-przepisy-i-koszty'),
'og5':('Agamiro: ile kosztuje ogrodzenie','https://agamiro.pl/ile-kosztuje-ogrodzenie-sprawdz-realne-ceny-za-metr-z-montazem'),
'gr':('Cenauslug: podłogówka czy grzejniki, dom 120 m²','https://cenauslug.pl/poradniki/ogrzewanie-podlogowe-czy-grzejniki-wielka-bitwa-na-koszty-instalacji-komfort-i-wysokosc-rachunkow'),
'pf1':('Malsten: cennik domów prefabrykowanych 2026','https://malsten.pl/ile-kosztuje-dom-prefabrykowany-ceny-i-pelny-budzet-budowy'),
'pf2':('BudujDom24: zakres prac i ceny','https://budujdom24.pl/dom-prefabrykowany-pod-klucz-cennik-i-zakres-prac-w-2026/'),
'pf3':('Dekostera: realny budżet','https://dekostera.pl/ile-kosztuje-dom-prefabrykowany-realny-budzet-budowy'),
'mur':('Murator: koszt ścian 2026',M+'cenniki-budowlane/koszt-budowy-scian-domu-2026-aktualne-ceny-za-m2-porownanie-materialow-aa-MhR5-tqwN-ZCa4.html'),
'str':('KB.pl: cennik stropów drewnianych i betonowych','https://kb.pl/cenniki/uslugi/cennik-stropow-drewnianych'),
'str2':('KB.pl: koszty stropów','https://kb.pl/aktualnosci/architektura-i-budownictwo/ile-kosztuje-budowa-stropu-aktualne-ceny/'),
'da1':('Murator: dach dwuspadowy 2026, ceny materiałów',M+'budowa/dach/koszt-dachu-dwuspadowego-2025-ile-kosztuje-m2-pokrycia-dachu-cena-robocizny-dachu-za-m2-aa-kmwE-pztb-EQHe.html'),
'da2':('KB.pl: montaż pokryć dachowych','https://kb.pl/dachy/ceny-dachow/cennik-pokryc-dachowych-blacha-trapezowa-blachodachowka-dachowka-ceramiczna-gont-bitumiczny/'),
'ok1':('Murator: ceny okien 2026',M+'cenniki-budowlane/ile-kosztuje-wymiana-okien-w-2026-roku-przewodnik-po-cenach-rodzajach-i-montazu-aa-7cjp-aPgq-svoW.html'),
'ok2':('Murator: montaż okien, marzec 2026',M+'budowa/okna/ile-kosztuje-montaz-okien-w-marcu-2026-przewodnik-po-cenach-w-warszawie-krakowie-i-mniejszych-miejscowosciach-aa-RWFM-wiBb-Abpq.html'),
'oc1':('GLOBEnergia: ocieplenie domu 2026','https://globenergia.pl/ile-kosztuje-ocieplenie-domu-w-2026-roku-sprawdzamy-ceny-materialow-i-robocizny-pod-koniec-lata/'),
'oc2':('Murator: ocieplenie domu 200 m²',M+'budowa/elewacja/ile-kosztuje-ocieplenie-domu-200-m2-w-2026-aktualne-ceny-ocieplenia-z-materialami-i-robocizna-aa-taAD-SMhB-aXb3.html'),
'ty':('Murator: tynki i wylewki 2026',M+'cenniki-budowlane/tynki-wewnetrzne-i-wylewki-cementowe-2026-aktualny-cennik-z-robocizna-i-materialem-aa-vXme-fR3P-VUmt.html'),
'og1':('Super Express: koszt źródeł ciepła z montażem 2026','https://www.se.pl/wiadomosci/polska/porownanie-technologii-grzewczych-ktora-jest-najbardziej-efektywna-najtansza-czy-najbardziej-przyjazna-dla-srodowiska-sprawdz-aa-5tJo-FqEH-RyRV.html'),
'og2':('Murator: roczny koszt ogrzewania domu 150 m², jesień 2026',M+'instalacje/ogrzewanie-domu/gaz-pellet-czy-pompa-ciepla-ile-kosztuje-ogrzanie-tego-samego-domu-jesienia-2026-roku-aa-Vsio-h5tD-Br2B.html'),
'og3':('GLOBEnergia: ogrzewanie w sezonie 2026/2027','https://globenergia.pl/ile-zaplacisz-za-ogrzewanie-domu-w-sezonie-2026-2027-porownujemy-pompy-ciepla-pellet-wegiel-i-gaz/'),
'pd':('Murator: ogrzewanie podłogowe na 100 m²',M+'cenniki-budowlane/wodne-ogrzewanie-podlogowe-w-2026-roku-ile-kosztuje-wykonanie-instalacji-na-100-m2-aa-zFkV-FECU-T5mj.html'),
'kl1':('BiznesRadar: klimatyzator split, IV kwartał 2026','https://www.biznesradar.pl/a/175161,czy-elektryczne-ogrzewanie-podlogowe-sie-oplaca'),
'kl2':('GLOBEnergia: klimatyzacja 2026','https://globenergia.pl/ile-kosztuje-klimatyzacja-w-2026-roku-sprawdzilismy-ceny-urzadzen-i-montazu/'),
'pv1':('RynekPierwotny: instalacje 2026','https://rynekpierwotny.pl/wiadomosci-mieszkaniowe/odnawialne-zrodla-energii-w-domu-jednorodzinnym/11939/'),
'pv2':('Murator: magazyn energii, listopad 2026',M+'instalacje/fotowoltaika/fotowoltaika-bez-magazynu-energii-traci-sens-w-tych-domach-magazyn-zwroci-sie-najszybciej-aa-Zgkv-DFoj-qt6W.html'),
'po1':('KB.pl: panele i montaż','https://kb.pl/cenniki/uslugi/cennik-ukladania-paneli-podlogowych-w-calej-polsce/'),
'po2':('KB.pl: podłogi drewniane','https://kb.pl/cenniki/uslugi/podlogi-drewniane/'),
'po3':('Murator: układanie płytek i paneli',M+'cenniki-budowlane/tyle-kosztuje-ukladanie-podlogi-ceny-za-montaz-paneli-parkietu-gresu-czy-wykonanie-posadzki-zywicznej-aa-7dHp-crnw-Swvv.html'),
'po4':('Cenauslug: ceny gresu','https://cenauslug.pl/poradniki/czy-warto-inwestowac-w-podlogi-winylowe-porownanie-z-panelami-i-gresem'),
'bj1':('Murator: nawierzchnia podjazdu 2026',M+'ogrod/nawierzchnie/koszt-wymiany-nawierzchni-podjazdu-2026-ile-zaplacisz-za-remont-podjazdu-aa-aXPy-YQpN-YoJM.html'),
'sc1':('Murator: schody drewniane, luty 2026',M+'cenniki-budowlane/drewniane-schody-jakie-drewno-wybrac-i-ile-to-kosztuje-w-lutym-2026-aa-HXDN-EGAc-9wzx.html'),
'sc2':('Cenauslug: schody samonośne 2026','https://cenauslug.pl/poradniki/jak-wybrac-schody-samonosne-proste-vs-dywanowe-koszty-montaz-i-trendy'),
'tr1':('Murator: ile kosztuje ogród od zera','https://muratordom.pl/ogrod/aranzacja-ogrodu/patrzysz-na-ogrod-sasiada-i-myslisz-tez-taki-chce-sprawdz-ile-to-kosztuje-aa-i8wQ-1RdE-aQud.html'),
'tr2':('Cenniki Budowlane: prace ogrodowe 2026','https://cennikibudowlane.com.pl/cenniki/prace-ogrodowe/'),
'og6':('GreenQL: ile kosztuje założenie ogrodu','https://www.greenql.pl/ile-kosztuje-zalozenie-ogrodu-elementy-ktore-najmocniej-wplywaja-na-budzet/'),
'au1':('Megabajty: ile kosztuje smart home w 2026','https://megabajty.pl/blog/smart-home-lodz-warszawa-cena'),
'au2':('Home Systems: koszty Loxone (2024)','https://homesystems.pl/inteligentny-dom-koszty-instalacji/'),
'au3':('KoordynatorBudowy: KNX w domu','https://koordynatorbudowy.pl/wiedza/technologie/knx-smart-home-od-czego-zaczac/'),
'bs1':('Darlas: koszt basenu w 2026','https://darlas.pl/blog/ile-kosztuje-budowa-basenu-2026/'),
'bs2':('Ekolignum: realne koszty basenu','https://ekolignum.pl/ile-kosztuje-budowa-basenu-sprawdz-realne-ceny-i-ukryte-koszty'),
'sa1':('Kochany Dom: koszt sauny 2026','https://kochanydom.pl/budowa-i-remont/koszt-sauny-w-domu/'),
'sa2':('KoordynatorBudowy: sauna fińska w domu','https://koordynatorbudowy.pl/wiedza/technologie/sauna-finska-w-domu-jednorodzinnym/'),
'hb':('DobryPC: sprzęt do Home Assistanta w 2026','https://dobrypc.pl/smart-home/jaki-sprzet-do-home-assistant-2026/'),
}
# nazwa, strona, tytuł, jednostka, zakres, wiersze, wniosek, źródła
D=[
('sciany','19-technologia-scian/material-na-sciany-nosne','Ściana nośna','zł/m²','materiał i murowanie, bez ocieplenia i tynku',
 [('Silikat 18 cm',140,230),('Ceramika 25 cm',150,270),('Beton komórkowy 24 cm',170,250),('Ceramika 44 cm, jedna warstwa',250,350),('Beton komórkowy 42 cm, jedna warstwa',270,360)],
 'Trzy popularne materiały kosztują prawie tyle samo. Wybieraj według ciszy, ciepła i ekipy, a nie ceny. Gruby mur jednowarstwowy jest droższy, ale nie potrzebuje ocieplenia, które kosztuje 220–340 zł/m².',['mur','oc1']),
('strop','20-stropy-i-schody/rodzaj-stropu','Strop','zł/m²','materiał i robocizna',
 [('Drewniany',430,600),('Gęstożebrowy',550,800),('Monolityczny',600,850)],
 'Ceny stropów bardzo się różnią między źródłami. Inne zestawienie tego samego serwisu podaje dla stropów betonowych tylko 280–340 zł/m², bez wyjaśnienia zakresu. Wspólny wniosek: rodzaje betonowe kosztują podobnie. W ofercie sprawdź, czy są stal, beton, stemple i dźwig.',['str','str2']),
('dach','21-dach/pokrycie-dachu','Pokrycie dachu','zł/m²','materiał i montaż, bez więźby, membrany, rynien i obróbek',
 [('Gont bitumiczny',70,140),('Blacha na rąbek',110,210),('Dachówka betonowa',120,240),('Blachodachówka',125,235),('Dachówka ceramiczna',145,310)],
 'Kwoty to suma ceny materiału i osobno podanego montażu. Do gontu dolicz pełne deskowanie, a do dachówki mocniejszą więźbę. Skomplikowany dach podnosi koszt bardziej niż zmiana materiału.',['da1','da2']),
('okna','22-okna-drzwi-brama/material-okien','Okna','zł/m²','same okna, bez montażu',
 [('PVC, trzy szyby',650,1350),('Drewno',900,1500),('Aluminium',1200,2000)],
 'Różnice między cennikami są duże: dla aluminium trafiają się też kwoty 1100–2600 zł/m². Duże okna przesuwne wycenia się osobno. Montaż okien aluminiowych jest droższy o ok. 20%, a montaż warstwowy o 30–40% od zwykłego. Na montażu nie oszczędzaj.',['ok1','ok2','al']),
('ocieplenie','31-elewacja-i-ocieplenie/material-ocieplenia-scian','Ocieplenie ścian','zł/m²','cały system z robocizną',
 [('Styropian grafitowy 20 cm',220,295),('Styropian, różne rodzaje',220,340),('Wełna mineralna',300,450),('Płyty PIR, ok. 10–12 cm',180,310)],
 'Płyty PIR są cieńsze przy tej samej ochronie, ale ich ceny liczono dla mniejszej grubości (ok. 10–12 cm), więc porównuj oferty przy tym samym współczynniku U. Przy 180 m² ścian wełna jest droższa średnio o ok. 17 tys. zł. Sam materiał to mniejsza część: płacisz głównie za pracę i pozostałe warstwy, więc grubsza płyta podnosi cenę niewiele.',['oc1','oc2','pi1','pi2']),
('tynki','33-tynki-i-wylewki/tynki-wewnetrzne','Tynk wewnętrzny','zł/m²','materiał i robocizna, maszynowo',
 [('Gipsowy',46,70),('Cementowo-wapienny',47,70)],
 'Cena jest praktycznie taka sama. O wyborze decyduje miejsce: gipsowy jest gładki, cementowo-wapienny lepiej znosi wilgoć i uderzenia.',['ty']),
('ogrzewanie','27-zrodlo-ciepla/czym-ogrzewac-dom','Źródło ciepła','tys. zł','urządzenie z montażem',
 [('Kocioł gazowy',20,28),('Kocioł na pellet',22,32),('Pompa ciepła powietrzna',38,55),('Pompa ciepła gruntowa',55,85)],None,['og1','og2','og3']),
('podlogowka','28-ogrzewanie-i-chlodzenie/jak-rozprowadzic-cieplo','Instalacja grzewcza w domu 120 m²','tys. zł','rury, grzejniki lub podłogówka z robocizną, bez źródła ciepła',
 [('Grzejniki',13,23),('Ogrzewanie podłogowe',24,36)],
 'Inne źródło podaje dla samej podłogówki 170–260 zł/m², co dla 120 m² daje 20–31 tys. zł. Grzejniki są tańsze na starcie, ale potrzebują cieplejszej wody, więc przy pompie ciepła muszą być większe. Zapytaj, czy oferta obejmuje izolację, rozdzielacze, sterowanie i próbę szczelności.',['gr','pd']),
('chlodzenie','28-ogrzewanie-i-chlodzenie/chlodzenie-domu','Klimatyzacja','tys. zł','urządzenia z montażem',
 [('Jeden split 3,5 kW',4.5,7),('Większy zestaw na kilka pokoi',20,30)],
 'Jeden dobrze ustawiony split na piętrze często wystarcza. Rury i odpływ skroplin przygotuj przed tynkami, nawet jeśli klimatyzator kupisz później.',['kl1','kl2']),
('schody','20-stropy-i-schody/rodzaj-schodow','Schody gotowe','tys. zł','komplet, zwykle z montażem',
 [('Proste samonośne, np. na strych',7,12),('Stalowo-drewniane modułowe',8,15),('Dębowe na policzkach',28,38),('Dębowe dywanowe',42,60)],
 'Różnica między najprostszymi a ozdobnymi schodami to kilkadziesiąt tysięcy złotych. Przy żelbetowych pamiętaj o drugim wydatku: okładzinie i balustradzie.',['sc1','sc2']),
('wylewka','33-tynki-i-wylewki/wylewka','Wylewka','zł/m²','materiał i wykonanie, typowe warunki, bez izolacji',
 [('Cementowa z miksokreta',45,70),('Anhydrytowa',55,90)],
 'Źródła mocno się różnią: jeden z kosztorysów podaje 70–110 zł za cementową i 90–145 zł za anhydrytową. Porównuj oferty przy tej samej grubości i zapytaj o taśmy, dylatacje, zbrojenie i szlifowanie. Suchego jastrychu nie ma w tym zestawieniu.',['wy1','wy2']),
('ogrodzenie','38-podjazd-taras-ogrodzenie/ogrodzenie','Ogrodzenie','zł/m bieżący','materiał z montażem, bez bramy i furtki',
 [('Siatka',80,160),('Panele',130,280),('Murowane',400,1200)],
 'Przy 100 m granicy siatka to 8–16 tys. zł, a panele 13–28 tys. zł. Tylko front zrób droższy: 20 m muru zamiast 100 m to różnica dziesiątek tysięcy złotych. Bramę, furtkę i napęd licz osobno.',['og4','og5']),
('prefabrykat','51-dom-prefabrykowany/do-jakiego-stanu-zamowic-prefabrykat','Dom prefabrykowany','zł/m²','zależnie od firmy i technologii, często bez fundamentu i przyłączy',
 [('Stan surowy zamknięty',2800,5500),('Stan deweloperski',4000,7500),('Pod klucz',5500,10000)],
 'Widełki są bardzo szerokie, bo firmy wkładają do ceny różne rzeczy. Do kwoty dolicz fundament, transport, dźwig, przyłącza i ogrodzenie, jeśli nie ma ich w umowie. Dopiero wtedy porównuj z domem murowanym.',['pf1','pf2','pf3']),
('bale','52-dom-z-bali/rodzaj-bali','Dom z bali','zł/m²','zależnie od firmy, grubości bala i standardu',
 [('Stan surowy otwarty',1900,3200),('Stan surowy zamknięty',2800,5500),('Pod klucz',4500,9000)],
 'Producent zwykle podaje cenę stanu surowego otwartego, a to najmniejsza część wydatku. Dolicz fundament, dach, okna, ocieplenie i instalacje. Część cenników jest netto, więc zapytaj o VAT.',['ba1','ba2','ba3']),
('grunt','56-trudny-grunt-i-skarpa/jak-wzmocnic-slaby-grunt','Słaby grunt, dom ok. 100 m² rzutu','tys. zł','dopłata do zwykłego fundamentu; przy palach dochodzi ruszt lub płyta',
 [('Wymiana gruntu do 1 m',14,28),('Mocniejsza płyta',15,30),('Pale, same',10,30)],
 'Pale wyglądają tu tanio tylko dlatego, że to cena samych pali. Cały fundament na palach jedno ze źródeł wycenia na 60–120 tys. zł. Ostateczna kwota zależy od głębokości słabej warstwy, dlatego najpierw zamów badania.',['sg1','sg2','sg3']),
('dom70','57-maly-dom/jaki-maly-dom','Mały dom 70 m²','tys. zł','sam budynek, bez działki, przyłączy i ogrodzenia',
 [('Stan surowy zamknięty',250,310),('Stan deweloperski',350,520),('Pod klucz',420,680)],
 'Metr małego domu jest zwykle droższy niż metr dużego, bo kuchnia, łazienka, przyłącza i źródło ciepła kosztują podobnie. Oferty za połowę tej kwoty najczęściej nie obejmują części prac.',['m1','m2']),
('piwnica','62-piwnica/do-czego-ma-sluzyc-piwnica','Piwnica','zł/m²','stan surowy z izolacją',
 [('Większa, ok. 100–150 m²',2900,3600),('Mała, ok. 50 m²',3000,4200)],
 'Dom z pełną piwnicą kosztuje zwykle o 20–30% więcej niż bez niej. Dolicz wykończenie, schody i wentylację. Wysoka woda lub glina podnoszą cenę najbardziej. Dla porównania zapytaj o koszt tylu samych metrów na parterze.',['pw1','pw2','pw3']),
('podlogi','35-podlogi-drzwi-malowanie/podloga-w-pokojach','Podłoga','zł/m²','materiał i ułożenie, bez podkładu i listew',
 [('Panele laminowane',110,180),('Panele winylowe',165,290),('Płytki gresowe',160,350),('Drewno',200,350)],
 'Kwoty to suma ceny materiału i osobno podanego montażu; dla winylu przyjęto stawkę jak za panele. Przy 80 m² pokoi drewno zamiast laminatu to średnio ok. 10 tys. zł więcej.',['po1','po2','po3','po4']),
('podjazd','38-podjazd-taras-ogrodzenie/nawierzchnia-podjazdu','Podjazd','zł/m²','komplet z materiałem i robocizną',
 [('Żwir, kruszywo',100,200),('Płyty ażurowe',220,380),('Kostka betonowa',250,450),('Płyty premium',500,900)],
 'Źródło podaje ceny remontu podjazdu, więc na nowym gruncie poproś o osobną pozycję na podbudowę. To ona decyduje, czy podjazd się nie zapadnie.',['bj1']),
('pv','30-fotowoltaika-i-magazyn/fotowoltaika','Fotowoltaika','tys. zł','z montażem',[],
 'Instalacja 6 kWp bez magazynu kosztuje ok. 25–30 tys. zł z montażem. Magazyn 10 kWh to kolejne 20–30 tys. zł, więc te dwa wydatki licz osobno. Samo przygotowanie (rura z dachu do rozdzielnicy i miejsce na falownik) podczas budowy kosztuje niewiele, a później wymaga kucia.',['pv1','pv2']),
('mag','30-fotowoltaika-i-magazyn/magazyn-energii','Magazyn energii','tys. zł','z montażem',[],
 'Sam magazyn 10 kWh kosztuje ok. 6–18 tys. zł, a z montażem 20–30 tys. zł. Skoro urządzenie bywa mniejszą częścią rachunku, poproś o rozpisanie oferty: magazyn, falownik, zabezpieczenia, robocizna.',['pv2']),
('trawnik','40-woda-opadowa-i-ogrod/trawnik','Trawnik','zł/m²','materiał z robocizną i przygotowaniem podłoża',
 [('Z siewu',15,35),('Z rolki',35,70)],
 'Przy 300 m² siew kosztuje ok. 4,5–10,5 tys. zł, a rolka 10,5–21 tys. zł. Inne cenniki podają za siew nawet 30–48 zł/m², więc sprawdź, ile jest w ofercie przygotowania ziemi. Automatyczne podlewanie to zwykle kolejne 20–50 zł/m².',['tr1','tr2','og6']),
('automatyka','68-automatyka-od-czego-zaczac/ile-automatyki-potrzebujesz','Automatyka domu','tys. zł','cały dom ok. 150 m²; zakres funkcji różny w każdym źródle',
 [('Bezprzewodowo',8,25),('Loxone',20,60),('KNX',35,110)],
 'Rozsądny mały zestaw bez montażu to według naszego szacunku 4–8 tys. zł, a samo przygotowanie kabli 2–6 tys. zł. Cena systemu zależy głównie od liczby funkcji, więc wysyłaj wszystkim tę samą listę.',['au1','au2','au3']),
('basen','75-basen-i-sauna/jaki-basen','Basen ogrodowy','tys. zł','z montażem, zakres robót ziemnych bywa różny',
 [('Gotowa niecka, mała',55,120),('Murowany z folią 8 × 4 m',100,180)],
 'Basen betonowy zaczyna się od ok. 150 tys. zł. Starsze cenniki podają za małą nieckę tylko 20–60 tys. zł. Do każdej oferty dolicz wywóz ziemi, obrzeże, prąd, pokrywę i ok. 1,5–4 tys. zł rocznie na utrzymanie.',['bs1','bs2']),
('sauna','75-basen-i-sauna/jaka-sauna','Sauna','tys. zł','kabina; piec, prąd i montaż bywają osobno',
 [('Na podczerwień, gotowa',3.4,9),('Fińska, gotowa',6.5,25),('Fińska na wymiar',15,35)],
 'Najniższe ceny saun fińskich często nie obejmują pieca, obwodu trójfazowego i wentylacji. Poproś o cenę gotowej, działającej sauny.',['sa1','sa2']),
('serwer','73-automatyka-dla-hobbysty/na-czym-postawic-serwer','Domowy serwer','zł','sam sprzęt',
 [('Używany mały komputer',390,530),('Nowy mały komputer',850,1800),('Gotowe pudełko',1480,1510)],
 'Zestaw z Raspberry Pi to ok. 600 zł plus dysk. Do urządzeń Zigbee dolicz odbiornik za 100–200 zł.',['hb']),
]
OG='''**Rachunek na 10 lat** dla domu 150 m²: urządzenie plus ogrzewanie, bez serwisu, przyłącza gazu i wymiany części.

| Źródło ciepła | Montaż | Ogrzewanie rocznie | Razem 10 lat |
|---------------|--------|--------------------|--------------|
| Kocioł gazowy | 20–28 tys. | 3 600–3 960 zł | 56–68 tys. zł |
| Pompa powietrzna | 38–55 tys. | 3 120–3 960 zł | 69–95 tys. zł |
| Pompa gruntowa | 55–85 tys. | 2 400–3 120 zł | 79–116 tys. zł |
| Kocioł na pellet | 22–32 tys. | 6 200–7 100 zł | 84–103 tys. zł |

Do gazu dolicz przyłącze, komin i stałe opłaty. Od 1 stycznia 2030 r. nowe przepisy nie pozwalają na kotły gazowe w nowych domach. Inne modele podają wyższe rachunki, na przykład GLOBEnergia od 4 256 zł rocznie dla domu według norm z 2017 r., razem z ciepłą wodą, więc patrz na różnice między opcjami, a nie na same kwoty.'''
NOWE={'wylewka','ogrodzenie','podlogowka','prefabrykat'}
def dz(n): return 28 if n in ('trawnik','automatyka','basen','sauna','serwer','okna','ocieplenie','bale','grunt','dom70','piwnica') else 27 if n in NOWE else 26
def num(v): return (f"{v:.1f}".rstrip('0').rstrip('.').replace('.',',') if isinstance(v,float) else f(v))
def rys(n,_p,t,j,z,w,*r):
    mx=max(x[2] for x in w); st=next(s for s in (1,2,5,10,20,50,100,200,300,500,1000,2000,5000) if mx/s<=6); X0,W=24,540; k=W/(mx*1.12)
    b="";h=66*len(w)+34
    for i in range(0,int(mx*1.12/st)+1): b+=Ln(X0+i*st*k,8,X0+i*st*k,h-22,"#dee2e6",1.5)+T(X0+i*st*k,h-4,f(i*st),"m","middle")
    for i,(a,lo,hi) in enumerate(w):
        y=14+66*i; b+=T(X0,y+14,a,"m b")+R(X0+lo*k,y+23,max((hi-lo)*k,4),22,"#1c7ed6","#1864ab",1,'rx="4"')
        e=X0+hi*k+8; tx=f"{num(lo)}–{num(hi)}"
        b+=T(e,y+40,tx,"m b") if e+len(tx)*11<640 else T(X0+lo*k-8,y+40,tx,"m b","end")
    jeden("cena-"+n,f"{t}: {j}",b,[z[0].upper()+z[1:]+". Pasek pokazuje typowe widełki ze źródeł.",f"Stan na {dz(n)} grudnia 2026 r."],h)
def src(l,n): return "Źródła: "+", ".join(f"[{S[i][0]}]({S[i][1]})" for i in l)+f". Ceny z internetu, stan na {dz(n)} grudnia 2026 r."
def alt(d): return f"{d[2]}, {d[3]}: "+", ".join(f"{a} {num(l)}–{num(h)}" for a,l,h in d[5])
if __name__=="__main__":
    for d in D:
        if len(d[5])>1: rys(*d)
    if "wstaw" in sys.argv:
        for d in D:
            p=R0+'modules/'+d[1]+'.md'; s=open(p).read()
            if '## Ile to kosztuje' in s: s=re.sub(r"## Ile to kosztuje\n.*?(?=\n## )","",s,flags=re.S)
            o=f"![{alt(d)}](../../assets/schematy/cena-{d[0]}.svg)\n\n" if len(d[5])>1 else ""
            sec=f"## Ile to kosztuje\n\n{o}{d[6] or OG}\n\n{src(d[7],d[0])}\n"
            i=s.index("\n## ",s.index("## Opcje w skrócie")+5)+1; s=s[:i]+sec+"\n"+s[i:]
            open(p,'w').write(re.sub(r"\n{3,}","\n\n",s))
