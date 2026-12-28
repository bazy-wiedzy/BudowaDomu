# 69 — Systemy automatyki: który wybrać

> **Część XI** — Tematy, które łączą cały dom · **Kiedy to potrzebne:** przed projektem instalacji elektrycznej

Wybierasz cztery rzeczy: kable czy radio, markę systemu przewodowego, rodzaj łączności radiowej i mózg całości. Najlepszy system to taki, który za dziesięć lat ktoś w okolicy nadal umie naprawić.

![Trzy schematy: urządzenia połączone kablami, radiem oraz w sposób mieszany](../../assets/schematy/a-trzy-budowy.svg)

## Wybory

| Wybór | Opcje | Co zwykle warto | Najpóźniej |
|-------|-------|-----------------|------------|
| [Przewodowa czy radiowa](automatyka-przewodowa-czy-radiowa.md) | Przewodowa / Radiowa / Mieszana | W nowym domu najlepiej sprawdza się układ mieszany: kablem rolety, światło i ogrzewanie, radiem czujniki i dodatki. | przed układaniem przewodów |
| [Który system przewodowy](ktory-system-przewodowy.md) | KNX / Loxone / Grenton lub Ampio | Najpierw znajdź dobrego integratora w promieniu godziny jazdy, dopiero potem markę. Kto ma go obsługiwać przez lata, jest ważniejsze niż katalog. | przed projektem instalacji |
| [Jaka łączność bezprzewodowa](jaka-lacznosc-bezprzewodowa.md) | Wi-Fi / Zigbee / Thread z Matter / Z-Wave | Czujniki na baterie kupuj w Zigbee albo Thread, moduły w ścianie mogą być na Wi-Fi. Szukaj znaku Matter, jeśli nie chcesz wiązać się z jedną aplikacją. | przed zakupem pierwszych urządzeń |
| [Jaka centrala](jaka-centrala.md) | Aplikacja producenta / Gotowa bramka / Home Assistant / Centrala systemu przewodowego | Wybierz centralę, która działa bez internetu. Dla większości domów dobra jest gotowa bramka, dla ciekawych Home Assistant. | przed zakupem urządzeń |

## Co jeszcze warto wiedzieć

### Co ma działać, gdy coś się zepsuje

*Jak sprawdzić system przed zakupem?*

![Tabela: przy braku internetu działają łączniki, sceny i czujniki, przy awarii centrali tylko łączniki, bez prądu nic](../../assets/schematy/a-awaria.svg)

Poproś o pokaz: instalator wyjmuje kabel internetu, a potem wyłącza centralę. Światło z łącznika musi działać za każdym razem. Schody, brama i ogrzewanie nie mogą zależeć od telefonu.

### Porównanie na jednej kartce

*Czym różnią się popularne rozwiązania?*

| | KNX | Loxone | Grenton | Ampio | Fibaro | Home Assistant |
|---|---|---|---|---|---|---|
| połączenie | kabel | kabel i radio | kabel i radio | kabel | radio Z-Wave | dowolne |
| producentów | wielu | jeden | jeden | jeden | jeden, plus urządzenia Z-Wave | setki |
| kto zmienia ustawienia | instalator | instalator lub Ty | głównie instalator | instalator | Ty | Ty |
| najlepszy moment | przed tynkami | przed tynkami | przed tynkami | przed tynkami | gotowy dom | zawsze |
| dla kogo | dom na dekady | spójny dom z energią | serwis po polsku | bez jednego słabego punktu | remont bez kucia | hobbysta |

To skrót. Oferta zmienia się co roku, więc szczegóły potwierdź u producenta.

### Matter bez reklamy

*Czy jedna naklejka rozwiązuje wszystko?*

Matter sprawia, że żarówka jednej firmy działa w aplikacji drugiej, i to bez chmury. Nie jest to jednak osobne radio: urządzenie z Matter korzysta z Wi-Fi, Threadu albo kabla. Bardziej wyszukane funkcje często zostają tylko w aplikacji producenta. Starsze czujniki Zigbee też mogą dołączyć, jeśli ich bramka umie je przetłumaczyć na Matter.

### Umowa z integratorem

*Co zapisać, zanim zapłacisz zaliczkę?*

- [ ] lista funkcji, pokój po pokoju, a nie sama nazwa systemu
- [ ] kto kładzie kable, kto montuje rozdzielnicę, kto programuje
- [ ] projekt, plik z ustawieniami i hasła przechodzą na Ciebie
- [ ] ile zmian po przeprowadzce jest w cenie
- [ ] czas reakcji na awarię i koszt dojazdu
- [ ] szkolenie domowników i instrukcja na jednej kartce
- [ ] ostatnia rata po miesiącu mieszkania

### Czerwone flagi w ofercie

*Kiedy podziękować?*

- „wszystko zrobimy w aplikacji, łączniki są niepotrzebne”
- jedna kwota bez listy urządzeń
- brak odpowiedzi na pytanie, co działa bez internetu
- hasła i projekt „zostają u nas ze względów bezpieczeństwa”
- system znany tylko tej jednej firmie
- obietnica zwrotu inwestycji w dwa lata

### Gdy firma zniknie

*Jak się zabezpieczyć na dziesięć lat?*

Poproś o tradycyjne przewody do lamp i rolet, tak żeby w razie czego włożyć zwykły łącznik lub prosty sterownik. Miej w teczce domu schemat rozdzielnicy i listę urządzeń z numerami. Dwa zapasowe moduły najczęściej używanego typu to tania polisa.

## Źródła

- [Loxem: KNX, Loxone, Fibaro i Grenton w 2026](https://loxem.pl/knx-vs-loxone-vs-fibaro-vs-grenton-porownanie-systemow-inteligentnego-domu-2026/)
- [IGVEL: Ampio czy Loxone](https://www.igvel.pl/blog/porownania-i-technologie/ampio-czy-loxone-co-wybrac-2026/)
- [SmartHomeBudget: Matter i Zigbee](https://smarthomebudget.pl/blog/matter-vs-zigbee/)
- [Pickedtech: Matter i Thread (ang.)](https://pickedtech.com/smart-home/matter-thread-setup-guide/)
- [Biano: Home Assistant, jak zacząć](https://www.biano.com/pl/article-list/home-assistant-co-to-jest-i-jak-zaczac)

---

[← Automatyka domu: od czego zacząć](../68-automatyka-od-czego-zaczac/README.md) · [wszystkie działy](../../README.md#mapa-modułów) · [Przewody i rozdzielnica pod automatykę →](../70-przewody-pod-automatyke/README.md)
