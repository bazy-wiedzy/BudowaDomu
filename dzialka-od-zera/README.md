# Działka od zera

[← README](../README.md) · [Listy kontrolne](../listy-kontrolne/README.md)

Zakładamy najtrudniejszy przypadek: pusta działka bez planu miejscowego, bez zjazdu, prądu, wody i kanalizacji, z drzewami i linią nad głową. Jeśli coś już masz, pomijasz tę stronę.

![Co trzeba załatwić na pustej działce: zjazd, prąd, woda, ścieki, gaz, internet, deszczówka, drzewa, linia, granice, badania gruntu](../assets/schematy/dz-mapa.svg)

## Wszystkie sprawy

| Sprawa | Pytanie | Strona |
|--------|---------|--------|
| Prawo i plan | Czy wolno tu postawić dom? | [Plan, warunki zabudowy, odrolnienie, podział](prawo-i-plan.md) |
| Granice i grunt | Gdzie kończy się działka i co jest pod trawą? | [Geodeta i badania gruntu](geodeta-i-grunt.md) |
| Dojazd | Jak wjedzie betoniarka? | [Zjazd i droga](zjazd-i-droga.md) |
| Prąd | Skąd i kiedy? | [Prąd krok po kroku](prad.md) |
| Woda | Wodociąg czy studnia? | [Woda krok po kroku](woda.md) |
| Ścieki | Kanalizacja, szambo, oczyszczalnia? | [Ścieki krok po kroku](scieki.md) |
| Gaz | Czy w ogóle? | [Gaz krok po kroku](gaz.md) |
| Internet i deszczówka | Co jeszcze idzie w ziemię? | [Internet i deszczówka](internet-i-deszczowka.md) |
| Porządki w terenie | Drzewa, stary dom, śmieci, nierówności | [Oczyszczenie i wyrównanie](oczyszczenie-terenu.md) |
| Przeszkody | Linia, rura, dreny, rów, archeolog | [Kolizje](kolizje.md) |
| Trudny teren | Mokro, stromo, las, powódź, kopalnia | [Trudne działki](trudne-dzialki.md) |
| Układanie w ziemi | Jak głęboko i w jakiej kolejności? | [Wykopy pod przyłącza](wykopy.md) |
| Zaplecze | Co musi stać przed pierwszą ekipą? | [Zaplecze budowy](zaplecze.md) |
| Odmowa lub brak sieci | Co wtedy? | [Gdy nie ma sieci](gdy-nie-ma-sieci.md) |
| Pieniądze | Ile na to odłożyć? | [Koszty](koszty.md) |
| Papiery | Co wysłać i do kogo? | [Terminy i dokumenty](terminy-i-dokumenty.md), [wzory pism](wzory-pism.md) |

Do wydruku: [lista „Działka od zera”](../listy-kontrolne/dzialka-od-zera.md).

## Kiedy co załatwiać

![Oś czasu: sprawdzenie działki, warunki zabudowy, badania, warunki przyłączenia, zjazd, projekt, pozwolenie, przyłącze prądu, zaplecze i wykopy na tle piętnastu miesięcy](../assets/schematy/dz-czas.svg)

## Co blokuje co

```mermaid
graph TD
  A["Plan miejscowy albo<br/>warunki zabudowy"] --> P["Projekt"]
  B["Droga: dostęp i zjazd"] --> A
  C["Warunki lub zapewnienia:<br/>prąd, woda, ścieki"] --> A
  D["Mapa do celów projektowych"] --> P
  E["Badania gruntu"] --> P
  F["Odrolnienie, jeśli wymagane"] --> Z["Pozwolenie lub zgłoszenie"]
  P --> Z
  C --> U["Umowa na prąd"]
  U --> W["Prąd na budowie"]
  Z --> S["Start robót"]
  W --> S
  G["Zjazd tymczasowy, ogrodzenie"] --> S
```

Trzy rzeczy najczęściej zatrzymują całość:

1. **Brak planu i brak warunków zabudowy.** Bez tego nie powstanie projekt.
2. **Prąd.** Umowa przewiduje zwykle długi termin budowy przyłącza.
3. **Dostęp do drogi przez cudzą działkę.** Ustna zgoda sąsiada nie wystarcza.

## Trzy sposoby prowadzenia spraw

| Opcja | Jak to działa | Koszt | Wybierz, gdy |
|-------|---------------|-------|--------------|
| **A. Sam** | składasz wnioski, pilnujesz terminów | niski | masz czas i spokojną działkę |
| **B. Architekt z pełnomocnictwem** | projektant występuje o dokumenty potrzebne do projektu | średni | i tak zamawiasz u niego projekt |
| **C. Firma od formalności i przyłączy** | jedna firma projektuje i buduje przyłącza | wysoki | masz kilka kolizji albo mieszkasz daleko |

**Co zwykle warto:** B, ale wnioski o media złóż sam od razu. Są proste i nie trzeba czekać na projekt domu. W umowie zapisz, kto odpowiada za każdy dokument.

## Pierwsze 14 dni

1. Pobierz numer księgi wieczystej i przeczytaj [wszystkie cztery działy](../modules/05-stan-prawny-i-zakup/README.md).
2. Sprawdź w gminie plan miejscowy i plan ogólny.
3. Obejrzyj działkę w Geoportalu z włączoną warstwą uzbrojenia terenu.
4. Zapytaj sąsiadów o wodę w piwnicach, prąd, wodociąg i historię działki.
5. Złóż wnioski o warunki przyłączenia prądu, wody i kanalizacji.
6. Zadzwoń do geodety i geotechnika po wycenę i termin.
7. Ustal, kto zarządza drogą, i zapytaj o zjazd.

⚠️ Dopóki nie masz odpowiedzi z punktów 2, 5 i 7, nie kupuj gotowego projektu domu.
