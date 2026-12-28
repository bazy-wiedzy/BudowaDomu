# 72 — Energia pod kontrolą

> **Część XI** — Tematy, które łączą cały dom · **Kiedy to potrzebne:** przed wyborem falownika, pompy i ładowarki

Gdy dom ma fotowoltaikę, pompę ciepła albo samochód elektryczny, automatyka może naprawdę obniżyć rachunek. Bez tych urządzeń wystarczy zwykły pomiar i zdrowy rozsądek.

![Panele i sieć zasilają sterownik energii, który dzieli prąd na dom, ciepłą wodę, magazyn i samochód](../../assets/schematy/a-energia.svg)

## Wybory

| Wybór | Opcje | Co zwykle warto | Najpóźniej |
|-------|-------|-----------------|------------|
| [Jak mierzyć zużycie prądu](jak-mierzyc-zuzycie-pradu.md) | Licznik operatora / Miernik główny i kilka obwodów / Każdy obwód osobno | Jeden dobry miernik na wejściu i osobny na pompie ciepła wystarczą. Pomiar każdego gniazda to już hobby. | przed zamknięciem projektu rozdzielnicy |
| [Czym zarządzać energią](czym-zarzadzac-energia.md) | Ustawienia urządzeń / Gotowy sterownik energii (HEMS) / Własny system | Zacznij od zegarów wbudowanych w pompę, bojler i ładowarkę. Osobny sterownik ma sens od trzech dużych odbiorników. | przed wyborem falownika i pompy |
| [Jaka taryfa do automatyki](jaka-taryfa-do-automatyki.md) | Stała cena / Strefowa, tańsza nocą / Dynamiczna | Taryfa strefowa jest najłatwiejsza do wykorzystania. Dynamiczna opłaca się tylko temu, kto umie przesunąć duże zużycie i ma do tego automat. | po pierwszym roku pomiarów |

## Co jeszcze warto wiedzieć

### Ile można zaoszczędzić

*Komu wierzyć?*

Źródła podają bardzo różne liczby. Firmy sprzedające sterowniki mówią o 30–40%. Ostrożniejsze szacunki dla samej pompy ciepła w taryfie dynamicznej to ok. 15–20% kosztu ogrzewania. Są też wyliczenia, że duży magazyn kupiony tylko dla różnicy cen zwraca się bardzo długo, a przy fotowoltaice taryfa dynamiczna często niewiele daje.

**Policz sam:** kWh, które możesz przesunąć × różnica ceny. Przykład: 2500 kWh × 0,30 zł = 750 zł rocznie. Sterownik za 3000 zł zwróci się wtedy po czterech latach.

### Kolejność oszczędzania

*Co zrobić, zanim kupisz elektronikę?*

1. Ustaw dobrze pompę ciepła: niska temperatura wody, bez grzałki.
2. Podgrzewaj wodę w południe albo w taniej strefie.
3. Rolety w dół w upał, zanim włączysz chłodzenie.
4. Znajdź urządzenia, które biorą prąd całą noc.
5. Pralkę i zmywarkę włączaj z opóźnieniem.
6. Dopiero teraz rozważ sterownik i magazyn.

### Co musi ze sobą rozmawiać

*O co zapytać przed zakupem dużych urządzeń?*

| Urządzenie | O co zapytać sprzedawcę |
|------------|--------------------------|
| pompa ciepła | czy ma wejście SG Ready i połączenie Modbus lub otwarte API |
| falownik | czy dane są dostępne w domu, a nie tylko w chmurze |
| magazyn | kto decyduje o ładowaniu: falownik czy sterownik |
| ładowarka auta | czy umie ograniczyć moc, gdy dom dużo zużywa |
| licznik operatora | czy ma port dla domowego odbiornika |

SG Ready to prosty sygnał „teraz prąd jest tani, grzej mocniej”. Wystarczy do większości zadań.

### Żeby nie wybiło korków

*Jak pilnować mocy?*

Płyta, piekarnik, pompa i ładowarka włączone naraz mogą przekroczyć moc umowną. Sterownik lub sama ładowarka zmniejsza wtedy ładowanie auta. To nazywa się równoważeniem obciążenia i często pozwala uniknąć zwiększania mocy przyłączeniowej. Zobacz [moc przyłączeniową](../07-media-i-przylacza/moc-przylaczeniowa.md) i [ładowanie samochodu](../30-fotowoltaika-i-magazyn/ladowanie-samochodu.md).

### Przykład jednego dnia

*Jak to wygląda w praktyce?*

| Godzina | Co robi dom |
|---------|-------------|
| 4.00 | dogrzewa podłogę w taniej strefie |
| 9.00 | rusza zmywarka z opóźnionym startem |
| 12.00 | słońce grzeje wodę w zasobniku |
| 14.00 | nadwyżka ładuje magazyn, potem auto |
| 18.00 | dom korzysta z magazynu, pompa ogranicza pracę |
| 22.00 | auto ładuje się resztą taniej strefy |

## Źródła

- [Gramwzielone: pompa, magazyn i auto a taryfa dynamiczna](https://www.gramwzielone.pl/trendy/20391440/pompa-ciepla-magazyn-fotowoltaika-i-auto-elektryczne-jak-zgrac-je-z-taryfa-dynamiczna)
- [WP Dom: pompa sama wybiera tani prąd](https://dom.wp.pl/pompa-ciepla-sama-wybiera-najtanszy-prad-inteligentnie-obniza-rachunki-nawet-o-20-proc-7359804465666080a)
- [Prometeo Smart: taryfa dynamiczna czy strefowa](https://prometeosmart.pl/taryfa-dynamiczna-czy-strefowa/)
- [Łódzkie Centrum OZE: taryfa dynamiczna i pompa](https://www.lodzkiecentrumoze.pl/taryfa-dynamiczna-pradu-pompa-ciepla-magazyn-energii/)
- [Grze-je: sterowniki HEMS, ceny](https://grze-je.pl/system-zarzadzania-energia-hems-i-ems-jak-realnie-obnizyc-rachunki)

---

[← Światło, rolety, ciepło i woda na automacie](../71-swiatlo-rolety-cieplo/README.md) · [wszystkie działy](../../README.md#mapa-modułów) · [Automatyka dla hobbysty →](../73-automatyka-dla-hobbysty/README.md)
