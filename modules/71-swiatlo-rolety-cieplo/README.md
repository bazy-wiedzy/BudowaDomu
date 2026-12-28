# 71 — Światło, rolety, ciepło i woda na automacie

> **Część XI** — Tematy, które łączą cały dom · **Kiedy to potrzebne:** przed rozmieszczeniem łączników i czujników

Tu są konkretne zasady, które sprawdzają się w zwykłym domu: kiedy światło ma się zapalić samo, kiedy roleta ma zjechać i jak ogrzewanie dogaduje się z oknem.

![Sześć kadrów z jednego dnia: poranek, wyjście, upał, powrót, dobranoc i noc](../../assets/schematy/a-dzien.svg)

## Wybory

| Wybór | Opcje | Co zwykle warto | Najpóźniej |
|-------|-------|-----------------|------------|
| [Jak sterować światłem](jak-sterowac-swiatlem.md) | Zwykłe łączniki / Czujnik ruchu z limitem jasności / Sceny i ściemnianie | Czujniki tam, gdzie przechodzisz, zwykłe łączniki tam, gdzie mieszkasz, a sceny tylko w salonie z kuchnią. | przed rozmieszczeniem łączników |
| [Jak zautomatyzować rolety i żaluzje](jak-zautomatyzowac-rolety.md) | Przycisk, pilot i zegar / Słońce i temperatura / Pogodynka z wiatrem i deszczem | Rolety od południa i zachodu połącz z czujnikiem słońca i temperatury. Przy żaluzjach i markizach czujnik wiatru jest konieczny. | przed zamówieniem osłon |
| [Jaki czujnik do pokoju](jaki-czujnik-do-pokoju.md) | Czujnik ruchu / Czujnik obecności / Bez czujnika | Czujnik ruchu wystarcza w przejściach. W łazience i biurze potrzebny jest czujnik obecności, a w sypialni najlepszy jest brak czujnika. | przed tynkami, jeśli ma być na kablu |
| [Jak połączyć ogrzewanie z resztą domu](jak-polaczyc-ogrzewanie-z-domem.md) | Każde osobno / Prosta współpraca / Jeden system steruje wszystkim | Zostaw pompie lub kotłowi własny sterownik. Z domem połącz go lekko: niższa temperatura, gdy wyjeżdżasz, i cień przed włączeniem chłodzenia. | przed zakupem źródła ciepła |

## Na zdjęciach

![Zamek zakładany od środka na zwykłą wkładkę. Z zewnątrz nadal działa klucz.](../../assets/foto/zamek-z-telefonem.jpg)
*Zamek zakładany od środka na zwykłą wkładkę. Z zewnątrz nadal działa klucz.*

## Co jeszcze warto wiedzieć

### Gotowe zasady do przepisania

*Od których zacząć?*

| Zasada | Co jest potrzebne | Poziom |
|--------|-------------------|--------|
| wyciek: zakręć wodę i wyślij wiadomość | czujniki i zawór | warto |
| upał: rolety od słońca w dół do połowy | moduły rolet, czujnik temperatury | warto |
| wychodzę: światła, żelazko i gniazda wyłączone, sprawdź okna | przycisk przy drzwiach, czujniki okien | warto |
| noc: słabe światło w drodze do łazienki | czujnik ruchu, taśma LED | warto |
| wilgoć ponad 65%: mocniejsza wentylacja | czujnik wilgotności, sygnał do rekuperatora | warto |
| brama otwarta po 22: wyślij wiadomość | czujnik bramy | warto |
| wiatr: schowaj markizę i żaluzje | pogodynka | warto przy osłonach |
| zmierzch: rolety w dół, ciepłe światło | zegar słoneczny w centrali | wygoda |
| film: przygaś salon, zasłoń okno | ściemniacz, rolety | wygoda |
| wyjazd: światło włącza się jak co dzień | kilka modułów | wygoda |
| pralka skończyła: wiadomość | gniazdo z pomiarem | hobby |
| podlej ogród, jeśli jutro nie będzie padać | zawory, prognoza | wygoda, przy dużym ogrodzie |

### Dlaczego światło gaśnie, gdy siedzisz

*Czym różnią się oba czujniki?*

![Po lewej czujnik ruchu gasi światło siedzącej osobie, po prawej czujnik obecności utrzymuje je włączone](../../assets/schematy/a-ruch-obecnosc.svg)

### Woda pod kontrolą

*Jak zrobić to dobrze?*

Zawór montuje hydraulik zaraz za wodomierzem, z obejściem lub ręcznym otwarciem. Czujniki leżą na podłodze tam, gdzie woda pojawi się najpierw: pod zmywarką, za pralką, przy toalecie, zasobniku i rozdzielaczu.

Wybierz zawór z siłownikiem, który zostaje w swojej pozycji przy braku prądu. Elektrozawór może zamykać wodę przy każdym zaniku napięcia. Zestaw kosztuje ok. 1200 zł, z montażem ok. 1900 zł i więcej. Raz na kwartał zrób próbę: wilgotna szmatka na czujnik, a woda ma przestać płynąć. Podlewanie ogrodu może potrzebować osobnej gałęzi, żeby działało przy zakręconym domu.

### Drzwi, brama i furtka

*Co automatyzować ostrożnie?*

- brama nie zamyka się sama bez fotokomórki i czujnika przeszkody
- drzwi nie otwierają się same tylko dlatego, że telefon jest blisko
- zamek elektroniczny ma zwykły klucz na zewnątrz, u sąsiada lub w sejfie
- od środka drzwi otwierają się zawsze, bez kodu i prądu
- goście i ekipy dostają własny kod z datą ważności
- bateria zamka jest wpisana w kalendarz

Więcej o wyborze: [wejście do domu](../26-smart-i-bezpieczenstwo/wejscie-do-domu.md).

### Tryb „pusty dom”

*Co ma się stać, gdy wyjeżdżasz na dwa tygodnie?*

- [ ] woda zakręcona, zasobnik w trybie urlopowym
- [ ] ogrzewanie obniżone o 2–3°C, zimą nigdy wyłączone
- [ ] wentylacja na niskim biegu
- [ ] gniazda z urządzeniami grzejnymi odłączone
- [ ] rolety poruszają się o zwykłych porach
- [ ] wiadomość przy zalaniu, dymie, otwarciu drzwi i spadku poniżej 12°C
- [ ] sąsiad ma klucz, bo wiadomość w telefonie nikogo nie wpuści

### Czego nie automatyzować

*Gdzie prostota wygrywa?*

Nie włączaj zdalnie grzejników elektrycznych, żelazka, sauny ani płyty kuchennej, bo bez człowieka w pobliżu grożą pożarem. Czujki dymu i czadu mają piszczeć same, a połączenie z systemem to tylko dodatek. Nie uzależniaj od telefonu wyjścia z domu, światła na schodach i spłuczki.

### Jak ustawiać, żeby nie zwariować

*Dlaczego domownicy wyłączają automatykę?*

Dodawaj jedną zasadę na tydzień. Zapytaj wszystkich, czy pomaga. Każda zasada ma mieć sposób na przerwanie: naciśnięcie łącznika wyłącza automat na godzinę. Zapisuj, co zmieniłeś i po co. Jeśli ktoś trzeci raz pyta, dlaczego światło zgasło, zasada jest zła, a nie człowiek.

## Źródła

- [ABB: rolety a energia ze słońca](https://new.abb.com/news/pl/detail/103491/wykorzystaj-lepiej-energie-ze-slonca-aktywne-oszczedzanie-ze-stacja-pogodowa)
- [Loxone: automatyczne zacienianie](https://www.loxone.com/plpl/smart-home/zacienianie/)
- [Steramo: czujnik zalania z zaworem](https://steramo.pl/poradnik/czujnik-zalania-z-zaworem/)
- [Hydroprzerwa: systemy antyzalaniowe, ceny](https://hydroprzerwa.pl/inteligentny-system-antyzalaniowy-zabezpieczenie-domu/)
- [HomeBrainz: czujniki ruchu i obecności, ceny](https://www.homebrainz.pl/czujniki-obecnosci-i-ruchu)
- [Pomoc-instalacja: przewody do rolet](https://pomoc-instalacja.pl/instalacja-elektryczna-do-rolet-zewnetrznych)

---

[← Przewody i rozdzielnica pod automatykę](../70-przewody-pod-automatyke/README.md) · [wszystkie działy](../../README.md#mapa-modułów) · [Energia pod kontrolą →](../72-energia-pod-kontrola/README.md)
