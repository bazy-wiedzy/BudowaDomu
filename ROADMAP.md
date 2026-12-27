# Roadmapa

Kolejność, w jakiej warto się uczyć. Nie jest identyczna z kolejnością robót: o wielu rzeczach trzeba zdecydować kilka etapów wcześniej, niż pojawią się na budowie.

[← README](README.md) · [Wszystkie wybory](DECYZJE.md) · [Kiedy zdecydować](KIEDY.md)

---

## Cała droga

```mermaid
graph TD
  A["I. Obraz całości<br/>etapy, budżet, fizyka domu"] --> B["II. Działka<br/>plan, grunt, media, zakup"]
  B --> C["III. Projekt i formalności"]
  C --> D["IV. Organizacja budowy<br/>wykonawca, umowy, nadzór"]
  D --> E["V. Stan zero<br/>fundamenty"]
  E --> F["VI. Stan surowy<br/>ściany, strop, dach, okna"]
  F --> G["VII. Instalacje"]
  G --> H["VIII. Wykończenie"]
  H --> I["IX. Otoczenie domu"]
  I --> J["X. Odbiory i mieszkanie"]
  C -. "decyzje o instalacjach zapadają już tutaj" .-> G
  C -. "projekt kuchni i łazienek wyprzedza instalacje" .-> H
```

Pełny przebieg z kontrolą każdego etapu: [Proces budowy](proces/README.md).

## Cztery punkty startu

### Nie mam jeszcze działki

1. [Budowa domu od A do Z](modules/00-budowa-od-a-do-z/README.md)
2. [Budżet i finansowanie](modules/01-budzet-i-finansowanie/README.md)
3. [Wybór działki](modules/03-wybor-dzialki/README.md)
4. [Co wolno tu zbudować: plan miejscowy, plan ogólny i WZ](modules/04-plan-miejscowy-i-wz/README.md)
5. [Grunt i woda: badania geotechniczne](modules/06-grunt-i-woda/README.md)
6. [Media i przyłącza](modules/07-media-i-przylacza/README.md)
7. [Stan prawny i zakup działki](modules/05-stan-prawny-i-zakup/README.md)

Na pustej działce, gdzie trzeba załatwić wszystko, prowadzi osobny dział: [Działka od zera](dzialka-od-zera/README.md).

Zanim zapłacisz, przejdź listę [Przed zakupem działki](listy-kontrolne/przed-zakupem-dzialki.md).

### Mam działkę, wybieram projekt

1. [Fizyka domu po ludzku](modules/02-fizyka-domu/README.md)
2. [Grunt i woda: badania geotechniczne](modules/06-grunt-i-woda/README.md)
3. [Układ i bryła domu](modules/08-uklad-i-bryla-domu/README.md)
4. [Koncepcja energetyczna](modules/11-koncepcja-energetyczna/README.md)
5. [Fundamenty](modules/17-fundamenty/README.md)
6. [Technologia ścian](modules/19-technologia-scian/README.md)
7. [Dach](modules/21-dach/README.md)
8. [Źródło ciepła](modules/27-zrodlo-ciepla/README.md) oraz [Wentylacja](modules/29-wentylacja/README.md)
9. [Projekt domu](modules/10-projekt-domu/README.md)
10. [Pozwolenie na budowę i zgłoszenie](modules/12-pozwolenie-i-zgloszenie/README.md)

Przed spotkaniem z projektantem przeczytaj [Rozmowy z architektem](architekt/README.md).

### Mam projekt, zaraz ruszam

Przeczytaj też [Wybór ekip](ekipy/README.md) i [Kontrolę inwestora](inwestor/README.md).

1. [Jak zlecić budowę](modules/13-system-zlecenia/README.md)
2. [Umowy, płatności i odpowiedzialność](modules/14-umowy-i-odpowiedzialnosc/README.md)
3. [Plac budowy, nadzór i bezpieczeństwo](modules/15-plac-budowy-i-nadzor/README.md)
4. Działy części V i VI, każdy przed wejściem kolejnej ekipy

### Mam stan surowy

1. [Kuchnia i zabudowa stała](modules/36-kuchnia-i-zabudowa/README.md) i [Łazienki](modules/34-lazienki/README.md), bo ich projekty są potrzebne instalatorom
2. [Woda i kanalizacja w domu](modules/24-woda-i-kanalizacja/README.md) i [Instalacja elektryczna](modules/25-instalacja-elektryczna/README.md)
3. [Rozprowadzenie ciepła i chłodzenie](modules/28-ogrzewanie-i-chlodzenie/README.md) i [Fotowoltaika, magazyn energii i ładowarka](modules/30-fotowoltaika-i-magazyn/README.md)
4. [Tynki i wylewki](modules/33-tynki-i-wylewki/README.md)
5. Pozostałe działy części VIII, potem IX i X

---

## Decyzje, które zapadają wcześniej, niż się wydaje

| O tym… | …trzeba wiedzieć już tutaj | Dlaczego | Dział |
|--------|----------------------------|----------|-------|
| Badania gruntu | przed zakupem działki | słaby grunt potrafi zjeść całą „okazję” cenową | [Grunt i woda: badania geotechniczne](modules/06-grunt-i-woda/README.md) |
| Rekuperacja | przed projektem | kanały potrzebują miejsca w stropie i pod dachem, a kominy wentylacyjne stają się zbędne | [Wentylacja](modules/29-wentylacja/README.md) |
| Źródło ciepła | przed projektem | od niego zależą komin, przyłącze gazu, pomieszczenie techniczne i ogrzewanie podłogowe | [Źródło ciepła](modules/27-zrodlo-ciepla/README.md) |
| Położenie łazienek, kuchni i odpływów | przed fundamentami | kanalizacja idzie pod podłogą, a w płycie zostaje na zawsze | [Woda i kanalizacja w domu](modules/24-woda-i-kanalizacja/README.md) |
| Uziom | przed betonowaniem fundamentów | później trzeba kopać wokół domu | [Instalacja elektryczna](modules/25-instalacja-elektryczna/README.md) |
| Taras bez progu | przed fundamentami | wymaga zaplanowania poziomów i warstw | [Podjazd, taras i ogrodzenie](modules/38-podjazd-taras-ogrodzenie/README.md) |
| Rolety lub żaluzje fasadowe | przed nadprożami | kaseta musi mieć miejsce nad oknem | [Okna, drzwi i brama](modules/22-okna-drzwi-brama/README.md) |
| Pomieszczenie techniczne | przed projektem | później nie ma gdzie zmieścić zasobnika i rekuperatora | [Pomieszczenie techniczne](modules/44-pomieszczenie-techniczne/README.md) |
| Dom z fabryki albo szkielet | przed wyborem projektu | projekt i fundament dopasowuje się do producenta, a gniazdka zatwierdza przed produkcją | [Dom prefabrykowany](modules/51-dom-prefabrykowany/README.md) |
| Rozbudowa w przyszłości | przed projektem | dom ustawia się tak, by z jednej strony został wolny pas bez rur | [Dom gotowy na rozbudowę](modules/54-rozbudowa-w-przyszlosci/README.md) |
| Drzwi 90 cm i prysznic bez brodzika na parterze | przed projektem | zmiana w gotowym domu oznacza kucie | [Dom bez barier](modules/47-dom-na-lata/README.md) |
| Rodzaj pokrycia dachu | przed projektem więźby | dachówka jest wielokrotnie cięższa od blachy | [Dach](modules/21-dach/README.md) |
| Drzwi ukryte i przesuwne | przed ścianami działowymi | ościeżnicę lub kasetę wbudowuje się w ścianę | [Podłogi, drzwi wewnętrzne i malowanie](modules/35-podlogi-drzwi-malowanie/README.md) |
| Projekt kuchni i łazienek | przed instalacjami | instalator potrzebuje wymiarów, a nie „mniej więcej tutaj” | [Kuchnia i zabudowa stała](modules/36-kuchnia-i-zabudowa/README.md) |
| Rodzaj podłogi w każdym pokoju | przed wylewkami | różna grubość podłóg oznacza różną wysokość wylewki | [Podłogi, drzwi wewnętrzne i malowanie](modules/35-podlogi-drzwi-malowanie/README.md) |
| Prąd do bramy, samochodu i ogrodu | przed podjazdem | kostkę kładzie się raz | [Podjazd, taras i ogrodzenie](modules/38-podjazd-taras-ogrodzenie/README.md) |
