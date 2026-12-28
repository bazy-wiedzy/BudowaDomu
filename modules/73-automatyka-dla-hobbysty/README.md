# 73 — Automatyka dla hobbysty

> **Część XI** — Tematy, które łączą cały dom · **Kiedy to potrzebne:** po przeprowadzce

Ta część jest dla osób, które lubią grzebać: własny serwer, wykresy, czujniki lutowane w weekend. Dom ma działać także bez tego działu, więc traktuj go jak dodatek, a nie fundament.

![Mały komputer połączony z routerem, kopią danych, zasilaczem awaryjnym i urządzeniami radiowymi](../../assets/schematy/a-serwer.svg)

## Wybory

| Wybór | Opcje | Co zwykle warto | Najpóźniej |
|-------|-------|-----------------|------------|
| [Na czym postawić domowy serwer](na-czym-postawic-serwer.md) | Gotowe pudełko / Mały komputer / Raspberry Pi | Najlepszy stosunek ceny do możliwości daje używany mały komputer biurowy z dyskiem SSD. Gotowe pudełko jest najprostsze, ale w 2026 roku mocno podrożało. | gdy masz już kilka urządzeń |
| [Jak robić własne urządzenia](jak-robic-wlasne-urzadzenia.md) | Gotowe z lokalnym dostępem / Płytka ESP z gotowym programem / Własna elektronika od zera | Zacznij od gotowych urządzeń z lokalnym dostępem. Własne płytki rób wyłącznie na niskim napięciu, z zasilaczem ze sklepu. | gdy znasz już podstawy |
| [Jak łączyć się z domem z zewnątrz](jak-laczyc-sie-z-domem-z-zewnatrz.md) | Usługa w abonamencie / Własny VPN / Port otwarty w routerze | Użyj płatnej usługi projektu albo własnego VPN. Nie otwieraj w routerze portu wprost do domowego serwera. | zanim wyjedziesz na urlop |

## Na zdjęciach

![Ten sam czujnik po złożeniu. Zielone, żółte i czerwone światło mówi, kiedy przewietrzyć pokój.](../../assets/foto/czujnik-co2-gotowy.jpg)
*Ten sam czujnik po złożeniu. Zielone, żółte i czerwone światło mówi, kiedy przewietrzyć pokój.*

![Płytka stykowa z czujnikiem i małym ekranem. Działa na niskim napięciu, więc nadaje się do nauki.](../../assets/foto/plytka-z-czujnikiem.jpg)
*Płytka stykowa z czujnikiem i małym ekranem. Działa na niskim napięciu, więc nadaje się do nauki.*

## Co jeszcze warto wiedzieć

### Pomysły na weekend

*Co daje frajdę, a co się przydaje?*

| Projekt | Trudność | Przydatność |
|---------|----------|-------------|
| wykres temperatury i wilgotności w pokojach | łatwy | duża, pokazuje problemy z wentylacją |
| powiadomienie o śmieciach wieczorem | łatwy | zaskakująco duża |
| pralka wysyła wiadomość po praniu | łatwy | średnia |
| poziom wody w zbiorniku na deszczówkę | średni | duża w ogrodzie |
| otwarcie okna wyłącza chłodzenie | średni | duża |
| dane z pompy ciepła na jednym ekranie | średni | duża, łatwiej ustawić pompę |
| kamera rozpoznaje kuriera, bez chmury | trudny | średnia |
| rozmowa z domem bez wysyłania głosu do internetu | trudny | mała, ale ciekawa |
| śledzenie, w którym pokoju kto jest | trudny | mała, budzi sprzeciw domowników |
| tablet w ramce przy wejściu | średni | średnia, szybko się nudzi |

### Zasada bezpiecznego hobby

*Jak nie zepsuć domu rodzinie?*

- [ ] każde światło działa ze ściany, gdy serwer leży
- [ ] ogrzewanie, woda i drzwi mają własne, fabryczne sterowanie
- [ ] duże zmiany robisz w sobotę rano, a nie w niedzielę wieczorem
- [ ] przed aktualizacją powstaje kopia
- [ ] nowe zasady przez tydzień tylko wysyłają wiadomość, zanim zaczną działać
- [ ] w teczce domu leży kartka „jak wyłączyć automatykę”
- [ ] ktoś poza Tobą umie ją wykonać

### Kopia i aktualizacje

*Ile pracy to wymaga?*

Codzienna kopia robi się sama i trafia na inny dysk oraz poza dom. Raz na kwartał sprawdź, czy da się ją odtworzyć. Program aktualizuj co miesiąc lub dwa, po przeczytaniu listy zmian. Licz mniej więcej godzinę lub dwie w miesiącu, a w pierwszym roku znacznie więcej.

### Prywatność i sieć

*Jak nie wpuścić obcych?*

- osobna sieć lub sieć gościnna dla urządzeń
- własne, długie hasła i drugi składnik logowania
- automatyczne aktualizacje routera
- żadnych kamer w sypialni i łazience
- wyłączone funkcje, z których nie korzystasz
- urządzenia bez aktualizacji od lat trafiają do wymiany
- przy sprzedaży domu: usuń konta, a nowemu właścicielowi oddaj czyste urządzenia

### Ile kosztuje hobby

*Od czego zacząć najtaniej?*

| Etap | Co kupić | Koszt |
|------|----------|-------|
| próba | używany mały komputer | 390–530 zł |
| radio | odbiornik Zigbee na USB | 100–200 zł |
| pierwsze czujniki | 3 czujniki ruchu i 2 zalania | ok. 300 zł |
| **Start razem** | | **ok. 800–1000 zł** |
| rozwój | moduły, czujniki obecności, zasilacz awaryjny | 1–3 tys. zł rocznie, jeśli się wciągniesz |

Ostatni wiersz to szacunek. Ustal roczny limit, bo „jeszcze jeden czujnik” nie ma końca.

### Kiedy przestać

*Po czym poznać, że to już za dużo?*

Domownicy boją się dotknąć łącznika. Po powrocie z pracy najpierw naprawiasz dom. Gość nie umie zgasić światła w łazience. To dobry moment, żeby usunąć połowę zasad. Najlepsze domy mają ich kilkanaście, a nie dwieście.

## Źródła

- [DobryPC: sprzęt do Home Assistanta w 2026](https://dobrypc.pl/smart-home/jaki-sprzet-do-home-assistant-2026/)
- [SmartInHome: co to jest Home Assistant](https://smartinghome.pl/home-assistant-co-to-jest/)
- [SANS OUCH!: urządzenia smart home, po polsku (PDF)](https://assets.contentstack.io/v3/assets/blt36c2e63521272fdc/blt80399cba18f6c527/675af406bbb2f68de839bca9/ouch!_polish_january_2025_smart_home_devices.pdf)
- [Chip: bezpieczny smart home](https://www.chip.pl/2026/01/bezpieczny-smart-home-jak-chronic-kamery-zamki)

---

[← Energia pod kontrolą](../72-energia-pod-kontrola/README.md) · [wszystkie działy](../../README.md#mapa-modułów) · [Dom na wynajem →](../74-dom-na-wynajem/README.md)
