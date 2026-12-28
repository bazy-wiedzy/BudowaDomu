import glob,re
R='/home/claude/budowadomu/'
D={
'ciesla-na-wiezbie.jpg':('Cieśla ustawia krokwie. Dopóki nie ma pokrycia, wszystkie złącza widać jak na dłoni: to najlepszy moment na odbiór.',['proces/12','modules/21/konstrukcja-dachu']),
'wiazary-na-domu.jpg':('Dach z gotowych wiązarów na domu szkieletowym. Trójkąty stoją gęsto i wypełniają strych.',['modules/21/konstrukcja-dachu','modules/50/jak-budowac-szkielet']),
'laty-i-kontrlaty.jpg':('Czarna membrana, na niej kontrłaty wzdłuż dachu i łaty w poprzek. Dachówka zawiśnie na łatach, a pod nią przepłynie powietrze.',['proces/13','modules/21/warstwa-pod-pokryciem','materialy/dach.md#Łaty i kontrłaty']),
'okap-warstwy.png':('Warstwy dachu przy okapie: krokiew, membrana, kontrłaty, łaty, dachówka i rynna.',['modules/21/rynny','proces/13']),
'szczyt-dachu-warstwy.png':('Ten sam układ przy szczycie: dachówka wystaje poza ścianę i osłania ją przed deszczem.',['modules/21/okap-czy-dach-bez-okapu']),
'uszczelnienie-rury-w-membranie.jpg':('Rura przechodzi przez membranę. Niebieska taśma otula ją dookoła bez żadnej przerwy. Tak ma wyglądać każde przejście.',['materialy/hydroizolacje-folie-i-tasmy.md#Membrana dachowa','modules/21/warstwa-pod-pokryciem']),
'dach-zielony.jpg':('Zielony dach z rozchodnikami. Na dole widać szeroki odpływ, który nie może zarosnąć.',['modules/21/hydroizolacja-dachu-plaskiego']),
'brama-rolowana.jpg':('Brama rolowana: wąskie listwy zwijają się nad otworem, więc sufit garażu zostaje wolny.',['modules/22/brama-garazowa']),
'okna-dostawa.jpg':('Okna czekają na montaż oparte pionowo, w folii. Tak samo powinny stać u Ciebie, nigdy na płasko.',['proces/15','materialy/okna-i-szklo.md#Szyba zespolona']),
'narzedzia-pex.jpg':('Narzędzia i złączki do rur PEX: zaciskarka (1), złączki (2–4), pierścienie (5–7) i nożyce (8). Muszą pasować do jednego systemu.',['materialy/instalacje.md#Rura PEX']),
'rury-pex-zawory.jpg':('Niebieska rura PEX z zaworami. Osobny zawór przy każdej gałęzi pozwala naprawić jeden kran bez zakręcania całego domu.',['modules/24/rury-do-wody','proces/17']),
'prety-zbrojeniowe.jpg':('Żebrowane pręty z lekkim nalotem rdzy. Taki nalot jest dopuszczalny, łuszcząca się rdza i błoto już nie.',['materialy/beton-stal-i-roboty-ziemne.md#Stal zbrojeniowa']),
'siatka-zbrojenia.jpg':('Gotowe zbrojenie płyty: pręty w dwóch kierunkach, a z góry wystają rury na instalacje. Policz je z rysunkiem przed betonem.',['proces/11','modules/20/rodzaj-stropu']),
'betonowanie-kosz.jpg':('Beton podawany z kosza na dźwigu do szalunku. Jedna osoba od razu zagęszcza go wibratorem.',['proces/08']),
'betonowanie-pompa.jpg':('Pompa podaje beton na siatkę zbrojenia. Pręty leżą na podkładkach, a nie na ziemi.',['modules/17/beton-z-wytworni-czy-z-betoniarki','materialy/beton-stal-i-roboty-ziemne.md#Beton']),
'mur-silikatowy.jpg':('Mur z cegły silikatowej: biały, ciężki i dobrze tłumiący hałas. Spoiny w kolejnych warstwach mijają się.',['modules/19/material-na-sciany-nosne','modules/45/sciana-sypialni-i-lazienki']),
'cegla-silikatowa.jpg':('Pojedyncza cegła silikatowa z miarką. Wymiary sprawdzisz sam zaraz po dostawie.',['materialy/materialy-na-sciany.md#Silikat']),
'paleta-silikatow.jpg':('Paleta bloczków silikatowych. Waży ponad tonę, dlatego stawia się ją na twardym gruncie.',['materialy/README.md#Każda dostawa: 5 minut']),
'pustaki-poryzowane.jpg':('Pustaki z ceramiki poryzowanej. Boki wchodzą w siebie jak puzzle, więc pionowej spoiny się nie robi.',['materialy/materialy-na-sciany.md#Ceramika poryzowana']),
'pustak-stropowy.jpg':('Ceramiczny pustak stropowy. Opiera się bokami na belkach, a z góry przykrywa go beton.',['modules/20/rodzaj-stropu']),
'peszel-w-sciance.jpg':('Zielona rurka na kabel w ściance z profili. Montuje się ją, zanim ściana dostanie drugą płytę.',['modules/25/gdzie-poprowadzic-przewody','proces/14']),
'plyty-gk-i-welna.jpg':('Płyty gipsowo-kartonowe leżą na płasko, a w ścianach jest już wełna. Zanim znikną pod płytami, obejrzyj szczeliny.',['proces/23','modules/19/sciany-dzialowe']),
'narzedzia-gk.jpg':('Taśma i szpachelki do łączeń płyt. Bez taśmy po pierwszej zimie pokażą się rysy.',['modules/32/wykonczenie-sufitu','materialy/tynki-wylewki-i-sucha-zabudowa.md#Płyta gipsowo-kartonowa']),
'plytki-poziomowanie.jpg':('Duża płytka na przyssawce i czarne klipsy, które wyrównują krawędzie, dopóki klej nie zwiąże.',['proces/25','modules/34/rozmiar-i-rodzaj-plytek']),
'fugowanie.jpg':('Fugowanie: masa trafia we wszystkie szczeliny, a nadmiar zmywa się, zanim stwardnieje.',['materialy/wykonczenie.md#Fuga i silikon']),
'podloga-na-klik.jpg':('Podłoga na zatrzask, a obok cienki podkład. Podkład wyrównuje i wycisza, ale musi pasować do ogrzewania podłogowego.',['modules/35/podloga-w-pokojach','proces/26']),
'deski-tarasowe.jpg':('Deski po kilku latach bez oleju. Szary kolor jest naturalny i sam w sobie nie szkodzi.',['modules/38/taras','materialy/otoczenie-domu.md#Drewno i kompozyt na taras']),
'grys-podjazd.jpg':('Ostry, łamany kamień klinuje się i trzyma pod kołami lepiej niż okrągły żwir.',['modules/38/nawierzchnia-podjazdu','materialy/otoczenie-domu.md#Żwir, grys i kora']),
'gabion-skarpa.jpg':('Gabiony, czyli kosze z kamieniem, podtrzymują skarpę. Woda przecieka między kamieniami i nie napiera na mur.',['modules/56/jak-zatrzymac-ziemie']),
'gabion-mur.jpg':('Gabion jako osłona w ogrodzie. Zatrzymuje spojrzenia i część hałasu, ale zajmuje sporo miejsca.',['modules/38/ogrodzenie','modules/40/oslona-od-sasiadow']),
'beczka-na-deszczowke.jpg':('Beczka podłączona do rynny. Stoi na podwyższeniu, żeby zmieściła się konewka, i ma przelew na nadmiar wody.',['modules/40/woda-z-dachu']),
'falowniki.jpg':('Falowniki na ścianie pomieszczenia technicznego. Potrzebują odstępów, wentylacji i miejsca na serwis.',['modules/30/README']),
'koza-na-drewno.jpg':('Wolnostojąca koza na niepalnej podłodze. Rura dymowa jest krótka i łatwo ją wyczyścić.',['modules/23/kominek']),
'kociol-pellet.jpg':('Kocioł na pellet w kotłowni. Obok widać czerwone naczynie, które przejmuje zmiany objętości wody w instalacji.',['modules/27/czym-ogrzewac-dom']),
'czujka-dymu.jpg':('Czujka dymu na suficie. Raz w miesiącu naciśnij przycisk testu.',['modules/26/wykrywanie-zagrozen','modules/60/jak-wykryc-awarie-wczesniej']),
'czujka-czadu.jpg':('Czujka tlenku węgla z wyświetlaczem. Ten model pokazuje też temperaturę, dlatego liczba na ekranie nie musi oznaczać czadu.',['modules/26/wykrywanie-zagrozen']),
'sciana-piwnicy-izolacja.jpg':('Ściana piwnicy przed zasypaniem: różowe płyty ocieplenia, a niżej czarna warstwa ochronna. Teraz jest ostatnia chwila na zdjęcia i poprawki.',['modules/62/jak-uszczelnic-piwnice','modules/18/rodzaj-hydroizolacji']),
'poziomice.jpg':('Poziomice różnych długości. Do ścian wybierz co najmniej metrową, a najlepiej dwumetrową łatę.',['inwestor/README']),
'domek-ogrodowy.jpg':('Drewniany domek na narzędzia. Stoi na utwardzonym podłożu, więc podłoga nie ciągnie wody z ziemi.',['modules/39/budynek-gospodarczy']),
}
for n,(c,cele) in D.items():
    for t in cele:
        sek=None
        if '#' in t: t,sek=t.split('#',1)
        if t.startswith('modules/'):
            _,nr,sl=t.split('/');g=glob.glob(f'{R}modules/{nr}-*/{sl}.md');pre='../../'
        elif t.startswith('proces/'): g=glob.glob(f'{R}{t}-*.md');pre='../'
        else: g=glob.glob(R+(t if t.endswith('.md') else t+'.md'));pre='../'
        if not g: print('BRAK',n,t);continue
        s=open(g[0]).read()
        if n in s: continue
        b=f'![{c}]({pre}assets/foto/{n})\n*{c}*\n\n'
        if sek:
            i=s.find(f'## {sek}\n')
            if i<0: print('BRAK sekcji',t,sek);continue
            j=s.index('\n\n',i+len(sek)+5)+2
        elif '## Na zdjęciach\n' in s:
            i=s.index('## Na zdjęciach\n');j=s.index('\n## ',i)+1
        else:
            b='## Na zdjęciach\n\n'+b
            for k in ('## Twoja sytuacja','## Co sprawdzić jako inwestor','## Co jeszcze warto'):
                j=s.find(k)
                if j>0: break
            if j<0:
                j=s.find('\n## ')+1; j=s.find('\n## ',j)+1
        s=s[:j].rstrip('\n')+'\n\n'+b+s[j:].lstrip('\n');open(g[0],'w').write(s)
