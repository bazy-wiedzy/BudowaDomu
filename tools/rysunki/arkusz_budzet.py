from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
from openpyxl.utils import get_column_letter as L
import datetime
A='Arial'; F=lambda **k: Font(name=A,size=k.pop('size',11),**k)
HD=PatternFill('solid',fgColor='1F4E5F'); GR=PatternFill('solid',fgColor='DCE6EA'); IN=PatternFill('solid',fgColor='FFFFE0'); EX=PatternFill('solid',fgColor='F3F3F3')
br=Border(bottom=Side(style='thin',color='C9CED1')); ZL='#,##0" zł";[Red]-#,##0" zł";"-"'
wb=Workbook()
def ark(t,w): 
    s=wb.create_sheet(t); s.sheet_view.showGridLines=False
    for i,x in enumerate(w,1): s.column_dimensions[L(i)].width=x
    s.page_setup.orientation='landscape'; s.page_setup.paperSize=9; s.page_setup.fitToWidth=1; s.page_setup.fitToHeight=0; s.sheet_properties.pageSetUpPr.fitToPage=True
    return s
def c(s,a,v,font=None,fill=None,nf=None,wrap=False,al=None):
    x=s[a]; x.value=v; x.font=font or F(); 
    if fill: x.fill=fill
    if nf: x.number_format=nf
    x.alignment=Alignment(wrap_text=wrap,vertical='center',horizontal=al); return x
def head(s,r,hs):
    for i,h in enumerate(hs,1): c(s,f'{L(i)}{r}',h,F(bold=True,color='FFFFFF'),HD,wrap=True)
    s.row_dimensions[r].height=34
wb.remove(wb.active)
# 1 start
s=ark('Szacunek',[44,18,18,60]); c(s,'A1','Pierwszy szacunek kosztu domu',F(size=16,bold=True))
c(s,'A2','Żółte pola zmień na swoje. Reszta liczy się sama.',F(color='555555'))
head(s,4,['Założenia','Wartość','','Skąd ta liczba'])
z=[('Powierzchnia użytkowa domu (m²)',120,'0','Przykład. Weź liczbę ze swojego projektu.'),('Stawka do stanu deweloperskiego (zł netto za m²)',6014,ZL,'Sekocenbud, III kw. 2026, średnia krajowa. Cytat: budovlanka.pl i murowane.com, stan na 26.12.2026.'),('VAT, gdy buduje firma',0.08,'0%','8% dla domu do 300 m². Materiały kupowane samodzielnie mają zwykle 23%.'),('Dodatek na wykończenie wnętrz (zł brutto za m²)',2000,ZL,'Założenie: 180–300 tys. zł na dom 120 m² według warsztatdomowy.pl, czyli 1500–2500 zł za m².'),('Koszty poza domem (zł brutto)',130000,ZL,'Projekt, przyłącza, kierownik, ogrodzenie, podjazd. Założenie: środek widełek 85–190 tys. zł z warsztatdomowy.pl.'),('Rezerwa na niespodzianki',0.15,'0%','Zwykle 10–20%.')]
for i,(a,v,nf,n) in enumerate(z,5):
    c(s,f'A{i}',a); c(s,f'B{i}',v,F(color='0000FF'),IN,nf); c(s,f'D{i}',n,F(size=10,color='555555'),wrap=True); s.row_dimensions[i].height=30
head(s,12,['Etap','Udział','Kwota brutto','Co obejmuje'])
et=[('Stan zero',0.08,'wykopy, fundamenty, izolacje'),('Stan surowy otwarty',0.35,'ściany, stropy, dach'),('Stan surowy zamknięty',0.18,'okna, drzwi, brama'),('Stan deweloperski',0.39,'instalacje, tynki, wylewki, elewacja')]
for i,(a,u,n) in enumerate(et,13):
    c(s,f'A{i}',a); c(s,f'B{i}',u,F(color='0000FF'),IN,'0%'); c(s,f'C{i}',f'=$B$5*$B$6*(1+$B$7)*B{i}',nf=ZL); c(s,f'D{i}',n,F(size=10,color='555555'))
c(s,'A17','Razem stan deweloperski',F(bold=True),GR); c(s,'B17','=SUM(B13:B16)',F(bold=True),GR,'0%'); c(s,'C17','=SUM(C13:C16)',F(bold=True),GR,ZL); c(s,'D17','=IF(ROUND(B17,4)=1,"Udziały przybliżone według kalkulato.pl","Popraw udziały: suma ma wynosić 100%")',F(size=10,color='555555'),GR)
for r,a,f in((18,'Wykończenie wnętrz','=B5*B8'),(19,'Koszty poza domem','=B9'),(20,'Rezerwa','=SUM(C17:C19)*B10')): c(s,f'A{r}',a); c(s,f'C{r}',f,nf=ZL)
c(s,'A21','Razem bez działki',F(bold=True,size=13),GR); c(s,'B21',None,fill=GR); c(s,'C21','=SUM(C17:C20)',F(bold=True,size=13),GR,ZL); c(s,'D21','Szacunek do rozmowy z bankiem i architektem, a nie oferta.',F(size=10,color='555555'),GR)
# 2 budżet
P={'Przygotowanie':['Działka','Notariusz, podatek, księga wieczysta','Mapa do celów projektowych','Badania gruntu','Projekt i adaptacja','Opłaty za przyłącza','Kierownik budowy','Inspektor nadzoru','Geodeta','Ubezpieczenie budowy'],
'Plac budowy':['Ogrodzenie tymczasowe','Prąd i woda na budowie','Toaleta, kontener, narzędzia','Wywóz ziemi i odpadów'],
'Stan zero':['Roboty ziemne','Fundament lub płyta','Izolacje i ocieplenie','Kanalizacja podposadzkowa i przepusty'],
'Konstrukcja':['Ściany nośne','Strop i wieńce','Schody','Ściany działowe','Kominy'],
'Dach':['Więźba','Pokrycie i membrana','Obróbki i rynny','Okna dachowe'],
'Okna i drzwi':['Okna z montażem','Drzwi wejściowe','Brama garażowa','Rolety lub żaluzje'],
'Instalacje':['Elektryczna i internet','Wodna i kanalizacyjna','Wentylacja z odzyskiem','Ogrzewanie podłogowe','Źródło ciepła','Fotowoltaika','Klimatyzacja'],
'Tynki, podłogi, ocieplenie':['Tynki wewnętrzne','Ocieplenie podłogi i wylewki','Ocieplenie poddasza i płyty gipsowe','Elewacja'],
'Wykończenie':['Łazienki: materiały','Łazienki: robocizna i armatura','Podłogi','Gładzie i malowanie','Drzwi wewnętrzne','Kuchnia ze sprzętem','Szafy i zabudowa','Oświetlenie'],
'Wokół domu':['Podjazd','Ogrodzenie i brama','Taras','Ogród i podlewanie','Deszczówka'],
'Koniec budowy':['Odbiory i dokumenty','Meble i przeprowadzka']}
s=ark('Budżet',[34,40,16,16,16,16,16,34]); c(s,'A1','Budżet budowy',F(size=16,bold=True)); c(s,'A2','Wpisuj w żółte pola. Szary wiersz to przykład: skasuj jego kwoty, gdy zaczniesz.',F(color='555555'))
head(s,4,['Etap','Pozycja','Plan','Umowa lub oferta','Zapłacono','Zostało do zapłaty','Ponad plan','Uwagi'])
r=5; first=r; grp=[]
for g,it in P.items():
    for p in it:
        ex=(p=='Badania gruntu'); c(s,f'A{r}',g); c(s,f'B{r}',p)
        for k,v in zip('CDE',(2500,2300,2300) if ex else (None,)*3): c(s,f'{k}{r}',v,F(color='0000FF'),EX if ex else IN,ZL)
        c(s,f'F{r}',f'=IF(D{r}<>"",D{r},C{r})-E{r}',nf=ZL); c(s,f'G{r}',f'=IF(AND(C{r}<>"",MAX(D{r},E{r})>C{r}),MAX(D{r},E{r})-C{r},0)',nf=ZL); c(s,f'H{r}','przykład' if ex else None,F(size=10),wrap=True)
        for k in 'ABCDEFGH': s[f'{k}{r}'].border=br
        r+=1
    grp.append(g)
last=r-1
c(s,f'A{r}','Razem',F(bold=True),GR); c(s,f'B{r}',None,fill=GR)
for k in 'CDEFG': c(s,f'{k}{r}',f'=SUM({k}{first}:{k}{last})',F(bold=True),GR,ZL)
c(s,f'H{r}',None,fill=GR); s.freeze_panes='C5'; s.auto_filter.ref=f'A4:H{last}'; s.print_title_rows='4:4'
s.conditional_formatting.add(f'G{first}:G{last}',FormulaRule(formula=[f'G{first}>0'],font=Font(name=A,color='C00000',bold=True)))
t=ark('Podsumowanie',[34,18,18,18,18]); c(t,'A1','Podsumowanie według etapów',F(size=16,bold=True)); head(t,3,['Etap','Plan','Umowy lub oferty','Zapłacono','Ponad plan'])
for i,g in enumerate(grp,4):
    c(t,f'A{i}',g)
    for k,b in zip('BCDE','CDEG'): c(t,f'{k}{i}',f"=SUMIFS(Budżet!{b}${first}:{b}${last},Budżet!$A${first}:$A${last},$A{i})",F(color='008000'),nf=ZL)
e=3+len(grp); c(t,f'A{e+1}','Razem',F(bold=True),GR)
for k in 'BCDE': c(t,f'{k}{e+1}',f'=SUM({k}4:{k}{e})',F(bold=True),GR,ZL)
c(t,f'A{e+3}','Mam na budowę (zł)'); c(t,f'B{e+3}',None,F(color='0000FF'),IN,ZL); c(t,f'A{e+4}','Zostaje po planie i przekroczeniach',F(bold=True)); c(t,f'B{e+4}',f'=IF(B{e+3}="","wpisz kwotę wyżej",B{e+3}-B{e+1}-E{e+1})',F(bold=True),nf=ZL)
# 3 oferty
s=ark('Porównanie ofert',[46,20,20,20,44]); c(s,'A1','Porównanie trzech ofert na ten sam zakres',F(size=16,bold=True)); c(s,'A2','Jeśli czegoś nie ma w ofercie, wpisz w żółte pole koszt dokupienia. Jeśli jest w cenie, wpisz 0.',F(color='555555'))
head(s,4,['','Oferta 1','Oferta 2','Oferta 3','Podpowiedź'])
c(s,'A5','Nazwa firmy'); c(s,'A6','Cena z oferty (brutto)',F(bold=True))
for k,v,p in zip('BCD',('Firma A (przykład)','Firma B (przykład)',None),(42000,72000,None)): c(s,f'{k}5',v,F(color='0000FF'),IN); c(s,f'{k}6',p,F(color='0000FF'),IN,ZL)
c(s,'E5','Przykład: A to ławy, B to płyta. Liczby są zmyślone.',F(size=10,color='555555'),wrap=True)
IT=[('Wykop i wywóz ziemi','Dopytaj, ile kursów wywrotki.',0,0),('Podsypka i zagęszczanie z pomiarem','Poproś o wynik na piśmie.',9000,0),('Podkład betonowy','W płycie zwykle niepotrzebny.',8000,0),('Ocieplenie podłogi lub płyty','Sprawdź grubość i rodzaj.',7000,0),('Izolacja przeciwwodna','Jaki materiał i ile warstw.',0,0),('Kanalizacja i przepusty','Kto to układa.',0,0),('Pompa do betonu i transport','Częsta dopłata.',0,0),('Rusztowania, dźwig, sprzęt','Częsta dopłata.',0,0),('Sprzątanie i wywóz odpadów','',0,0),('Projekt zamienny lub konstrukcyjny','Gdy zmieniasz technologię.',0,0)]
for i,(a,n,x,y) in enumerate(IT,7):
    c(s,f'A{i}','Brakuje: '+a[0].lower()+a[1:]); c(s,f'E{i}',n,F(size=10,color='555555'))
    for k,v in zip('BCD',(x,y,None)): c(s,f'{k}{i}',v,F(color='0000FF'),IN,ZL)
q=7+len(IT); c(s,f'A{q}','Prawdziwa cena',F(bold=True,size=13),GR); c(s,f'E{q}','Tę liczbę porównuj.',F(size=10),GR)
for k in 'BCD': c(s,f'{k}{q}',f'=IF({k}6="","",SUM({k}6:{k}{q-1}))',F(bold=True,size=13),GR,ZL)
for j,(a,o1,o2) in enumerate((('Termin rozpoczęcia',None,None),('Czas pracy (tygodnie)',4,2),('Zaliczka (zł)',None,None),('Płatność po odbiorach (tak/nie)','tak','tak'),('Gwarancja (lata)',None,None),('Obejrzane wcześniejsze realizacje',None,None)),q+2):
    c(s,f'A{j}',a)
    for k,v in zip('BCD',(o1,o2,None)): c(s,f'{k}{j}',v,F(color='0000FF'),IN)
# 4 harmonogram
s=ark('Harmonogram',[42,11,11,13,13]+[3]*78); c(s,'A1','Harmonogram budowy',F(size=16,bold=True)); c(s,'A2','Zmień datę startu, czas trwania i przerwę. Kolorowe paski przesuną się same.',F(color='555555'))
c(s,'A3','Start prac na działce',F(bold=True)); c(s,'B3',datetime.date(2027,4,5),F(color='0000FF'),IN,'dd.mm.yyyy'); s.merge_cells('B3:C3')
head(s,5,['Etap','Tygodnie','Przerwa przed','Początek','Koniec'])
c(s,'F4','Kolejne tygodnie od startu',F(size=10,color='555555'))
H=[('06. Plac i tyczenie',2,0),('07. Roboty ziemne',1,0),('08. Fundamenty',4,0),('09. Izolacje, koniec stanu zero',2,1),('10. Ściany parteru',3,0),('11. Strop, wieńce, schody',4,0),('12. Konstrukcja dachu',2,1),('13. Pokrycie dachu',3,0),('14. Ściany działowe i kominy',2,0),('15. Okna, drzwi, brama',1,0),('16. Instalacja elektryczna',3,0),('17. Woda i kanalizacja',2,0),('18. Kanały wentylacji',2,0),('19. Tynki wewnętrzne',2,0),('20. Podłogówka i warstwy podłogi',2,2),('21. Wylewki',1,0),('22. Ocieplenie i elewacja',5,1),('23. Poddasze i sufity',3,0),('24. Źródło ciepła',1,0),('25. Łazienki',5,0),('26. Gładzie, malowanie, podłogi',5,0),('27. Drzwi, kuchnia, zabudowa',2,0),('28. Teren wokół domu',4,0),('29. Odbiory i dokumenty',4,0)]
for i in range(78): c(s,f'{L(6+i)}5',f'=$B$3+{7*i}',F(size=8,color='FFFFFF'),HD,'dd.mm'); s[f'{L(6+i)}5'].alignment=Alignment(textRotation=90)
s.row_dimensions[5].height=44
for i,(a,w,p) in enumerate(H,6):
    c(s,f'A{i}',a); c(s,f'B{i}',w,F(color='0000FF'),IN,'0'); c(s,f'C{i}',p,F(color='0000FF'),IN,'0'); c(s,f'D{i}',f'=$B$3+7*C{i}' if i==6 else f'=E{i-1}+1+7*C{i}',nf='dd.mm.yyyy'); c(s,f'E{i}',f'=D{i}+7*B{i}-1',nf='dd.mm.yyyy')
n=5+len(H); s.conditional_formatting.add(f'F6:{L(83)}{n}',FormulaRule(formula=['AND(F$5<=$E6,F$5+6>=$D6)'],fill=PatternFill('solid',bgColor='2A9D8F')))
c(s,f'A{n+2}','Koniec całości',F(bold=True)); c(s,f'D{n+2}',f'=E{n}',F(bold=True),nf='dd.mm.yyyy'); c(s,f'A{n+3}','Czasy to założenia na podstawie stron etapów. W praktyce część prac idzie równolegle, a ekipy bywają spóźnione, więc dodaj zapas. Okna i kuchnię zamawiaj kilka miesięcy wcześniej.',F(size=10,color='555555')); s.freeze_panes='F6'; s.print_title_rows='5:5'
wb.save(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/../../arkusze/budzet-oferty-harmonogram.xlsx')
