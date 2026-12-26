# Płyta czy ławy: dokładniej

> **Dział:** [Fundamenty](README.md) · **Krótsza wersja:** [Płyta fundamentowa czy ławy](plyta-fundamentowa-czy-lawy.md)
>
> **Potrzebne:** opinia geotechniczna ([grunt i woda](../06-grunt-i-woda/README.md)) i wstępny wybór ogrzewania ([źródło ciepła](../27-zrodlo-ciepla/README.md))

[spis modułu](README.md) · [lista decyzji](../../DECYZJE.md)

## W skrócie

- **Dobry, równy grunt i woda głęboko** — oba rozwiązania są dobre. Ławy zwykle wychodzą taniej, płyta szybciej.
- **Grunt słaby, niejednorodny albo woda wysoko** — najczęściej płyta.
- **Duży spadek terenu** — zwykle ławy, układane schodkowo.
- **Piwnica** — to osobny przypadek, o którym decyduje konstruktor.

Najpierw badanie gruntu, potem wybór. Bez opinii geotechnicznej nikt, także wykonawca z trzydziestoletnim stażem, nie wie, co jest pod Twoją działką.

## Po ludzku

Dom waży kilkaset ton. Fundament ma przekazać ten ciężar ziemi tak, żeby dom nie osiadał, a przede wszystkim, żeby **nie osiadał nierówno**. Równe osiadanie o centymetr jest niezauważalne. Gdy jeden róg siądzie bardziej niż reszta, pękają ściany.

Wyobraź sobie, że idziesz po śniegu:

- **Ławy to buty.** Ciężar skupia się na wąskich pasach pod ścianami. Na twardym podłożu to w zupełności wystarcza.
- **Płyta to rakieta śnieżna.** Ten sam ciężar rozkłada się na całą powierzchnię, więc na miękkim się nie zapadasz.

Drugi problem to **mróz**. Woda w gruncie po zamarznięciu zwiększa objętość i potrafi podnieść fundament. Ławy uciekają przed mrozem w dół, poniżej głębokości przemarzania. Płyta leży płytko, ale jest ocieplona od spodu i z boków, więc mróz pod nią nie dociera.

## Jak to wygląda

![Dwa przekroje obok siebie. Po lewej ława: wąski pas betonu poniżej granicy przemarzania, na nim ściana fundamentowa, a między ścianami zasypka, beton podkładowy, ocieplenie i wylewka. Po prawej płyta: na podbudowie warstwa ocieplenia, na niej jednolita płyta żelbetowa, z boku opaska z izolacji chroniąca przed mrozem](../../assets/schematy/16-lawy-a-plyta.svg)
*Na co patrzeć: przy ławach podłoga parteru jest osobną konstrukcją na zasypce. Przy płycie to płyta jest nośną podłogą.*

## Pojęcia

| Pojęcie | Po ludzku |
|---------|-----------|
| Ława | Betonowy pas ze zbrojeniem pod ścianami nośnymi |
| Ściana fundamentowa | Murek od ławy do poziomu parteru, w większości pod ziemią |
| Zasypka | Piasek między ścianami fundamentowymi, zagęszczany warstwami |
| Podkład, „chudziak” | Warstwa słabszego betonu pod warstwami podłogi |
| Płyta | Jeden zbrojony blok betonu pod całym domem |
| Podbudowa | Zagęszczone kruszywo pod płytą |
| Opaska przeciwwysadzinowa | Pozioma izolacja w ziemi wokół płyty, która nie wpuszcza mrozu pod krawędź |
| Grunt wysadzinowy | Taki, który mróz podnosi: pyły, gliny pylaste, iły. Czysty piasek i żwir zachowują się dużo lepiej |
| Stan zero | Wszystko do poziomu podłogi parteru |

## Porównanie

| Kryterium | Ławy i ściany fundamentowe | Płyta |
|-----------|----------------------------|-------|
| Słaby lub niejednorodny grunt | ryzyko nierównego osiadania, często wymiana gruntu | lepiej rozkłada obciążenie, choć bardzo słaby grunt i tak wymaga wzmocnienia |
| Wysoka woda | głębszy wykop, czasem odwadnianie | płytki wykop |
| Duży spadek terenu | łatwiej, ławy schodkowe | drożej: nasyp, mury oporowe |
| Liczba etapów | dużo, w tym kilka przerw | mało |
| Czas | ok. 3–4 tygodni | ok. 1,5–2,5 tygodnia |
| Mostki cieplne | trudniejsze miejsce na styku ściany i podłogi | ciągła izolacja pod całym domem |
| Ogrzewanie podłogowe | w wylewce, reaguje szybciej | w wylewce albo w samej płycie, wtedy reaguje bardzo wolno |
| Dostępność ekip | niemal każda ekipa | ekipa z doświadczeniem w płytach |
| Zmiana położenia rur później | trudna | bardzo trudna |
| Najgroźniejszy błąd | źle zagęszczona zasypka: podłoga siada, ściany stoją | źle zagęszczona podbudowa lub zły materiał pod płytą: nie do naprawienia |

## Co wybrać

```mermaid
graph TD
  A{"Masz opinię<br/>geotechniczną?"} -->|nie| B["Zleć badania.<br/>Dopiero potem wybieraj"]
  A -->|tak| C{"Grunt słaby,<br/>niejednorodny<br/>lub woda wysoko?"}
  C -->|tak| D["Zwykle płyta.<br/>Decyduje konstruktor"]
  C -->|nie| E{"Duży spadek<br/>terenu?"}
  E -->|tak| F["Zwykle ławy schodkowe"]
  E -->|nie| G["Oba warianty są dobre.<br/>Porównaj oferty<br/>na cały stan zero"]
```

Gdy oba warianty są możliwe, rozstrzygają:

- **za płytą:** krótki termin, wysoki standard energetyczny, sprawdzona ekipa od płyt w okolicy,
- **za ławami:** niższa oferta na ten sam zakres, dobra lokalna ekipa murarska, niepewny układ łazienek i odpływów.

Projekt gotowy ma zwykle narysowane ławy dla przeciętnych warunków. Zamiana na płytę jest możliwa, ale wymaga projektu konstrukcyjnego.

## Koszt

Orientacyjnie, 2026 r., materiał z robocizną, za metr kwadratowy **powierzchni zabudowy**:

| Wariant | Widełki | Dom o zabudowie 100 m² |
|---------|---------|------------------------|
| Ławy i ściany fundamentowe | 400–950 zł/m² | ok. 45–80 tys. zł |
| Płyta 20–25 cm | 550–850 zł/m² | ok. 60–100 tys. zł |

Źródło: Murator. Różnica w pełnych kosztorysach wynosi zwykle od kilku do kilkunastu procent, a na trudnym gruncie może zniknąć.

> **Najczęstsza pułapka:** porównanie samych ław z płytą. Płyta jest od razu nośną podłogą. Do ław trzeba doliczyć ściany fundamentowe, zasypkę z zagęszczeniem, podkład betonowy i ocieplenie podłogi. Porównuj **cały stan zero**.

**Przykład, liczby zmyślone dla pokazania metody.** Oferta na ławy: 42 000 zł. Oferta na płytę: 72 000 zł. Różnica wygląda na 30 000 zł. W ofercie na ławy brakuje jednak zasypki z zagęszczeniem (9 000 zł), podkładu (8 000 zł) i ocieplenia podłogi (7 000 zł), które płyta już zawiera. Po dodaniu ławy kosztują 66 000 zł, a różnica maleje do 6 000 zł.

## O co zapytać

**Geotechnika**

1. Jakie warstwy są pod domem i czy są jednakowe w każdym odwiercie?
2. Na jakiej głębokości jest woda i ile może się podnieść wiosną?
3. Czy grunt jest wysadzinowy?
4. Jaki sposób posadowienia Pan lub Pani zaleca i dlaczego?

**Konstruktora**

1. Czy projekt uwzględnia wyniki badań z tej działki?
2. Jaka izolacja przeciwwodna jest potrzebna przy tym poziomie wody?
3. Jak ma być wykonany uziom? Przy płycie odizolowanej styropianem od gruntu trzeba to zaplanować osobno.

**Wykonawcę**

1. Co dokładnie obejmuje cena: wykop, wywóz ziemi, podsypka, izolacje, kanalizacja, przepusty, projekt?
2. Jak sprawdza zagęszczenie i czy przekaże wynik pomiaru?
3. Ile takich fundamentów wykonał i czy można któryś obejrzeć?

## Błędy

- ⚠️ **Wybór przed badaniem gruntu.** Kilka odwiertów pod dom to wydatek rzędu 1–3 tys. zł. Wymiana gruntu odkryta w wykopie kosztuje wielokrotnie więcej i zatrzymuje budowę.
- ⚠️ **Zasypka wrzucona jedną grubą warstwą.** Zagęszczarka nie sięga w głąb. Po roku podłoga opada i przy listwach robi się szczelina.
- ⚠️ **Zwykły styropian pod płytą.** Potrzebny jest materiał o wytrzymałości na ściskanie z projektu, bo leży na nim cały dom.
- **Niepewne położenie rur przed zalaniem płyty.** Przesunięcie prysznica o pół metra oznacza potem kucie konstrukcji.
- **Płyta bez izolacji na krawędzi i bez opaski**, jeśli przewiduje ją projekt. Mróz wchodzi pod brzeg domu.

Przed zalaniem przejdź listę [Przed betonowaniem fundamentów](../../listy-kontrolne/przed-betonowaniem-fundamentow.md).

## Sprawdź się

1. Działka jest płaska. Dwa odwierty pokazują piasek średni, trzeci, w rogu domu, dwa metry torfu. Co to oznacza?

<details>
<summary>Odpowiedź</summary>

Podłoże jest niejednorodne, a torf należy do gruntów słabych. Na zwykłych ławach ten róg osiadałby bardziej. Potrzebne są dodatkowe odwierty, żeby ustalić zasięg torfu, i decyzja konstruktora: przesunięcie domu, wymiana gruntu, płyta albo posadowienie głębokie. Sama płyta położona na torfie nie musi wystarczyć.
</details>

2. Wykonawca mówi: „tu wszyscy mają ławy i nic się nie dzieje, badania to strata pieniędzy”. Co odpowiedzieć?

<details>
<summary>Odpowiedź</summary>

Doświadczenie sąsiadów to cenna wskazówka, ale grunt potrafi zmienić się w obrębie jednej działki. Poza tym opinia geotechniczna jest wymagana przepisami dla każdej kategorii geotechnicznej (§ 7 ust. 1 rozporządzenia z 25 kwietnia 2012 r.), a projektant potrzebuje jej do projektu.
</details>

3. Dlaczego płyta może leżeć płytko, mimo że grunt zimą zamarza?

<details>
<summary>Odpowiedź</summary>

Bo izolacja pod płytą, na jej krawędzi i w opasce wokół domu nie pozwala, żeby grunt pod płytą przemarzł. Ławy takiej ochrony nie mają, dlatego schodzą poniżej głębokości przemarzania: w Polsce od 0,8 do 1,4 m, zależnie od strefy.
</details>

## Źródła

- [Płyta fundamentowa czy tradycyjne ławy? Koszty, czas i ryzyko błędów — Murator](https://muratordom.pl/budowa/fundamenty/plyta-fundamentowa-czy-tradycyjne-lawy-porownujemy-koszty-czas-i-ryzyko-bledow-aa-h7CN-UtGQ-bQqD.html)
- [Głębokość przemarzania gruntu — Murator](https://muratordom.pl/budowa/fundamenty/glebokosc-przemarzania-gruntu-jak-gleboko-kopac-fundamenty-i-instalacje-by-uniknac-szkod-zima-aa-hm1u-1qbz-ZfQB.html)
- [Głębokość posadowień fundamentów, wymagania a rzeczywistość — Inżynier Budownictwa](https://inzynierbudownictwa.pl/glebokosc-posadowien-fundamentow-wymagania-a-rzeczywistosc/) (strefy z PN-81/B-03020)
- [Rozporządzenie z 25 kwietnia 2012 r. w sprawie geotechnicznych warunków posadawiania, § 4 i § 7](https://eli.gov.pl/api/acts/DU/2012/463/text.html)
- [Koszt badań geotechnicznych — formularze.net](https://formularze.net/sprawy/nieruchomosci-badania-geotechniczne)

---

[spis modułu](README.md) · [lista decyzji](../../DECYZJE.md)
