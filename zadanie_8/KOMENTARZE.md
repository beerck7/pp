# Zadanie 8 - komentarze

Kazdy plik to osobny program, uruchamiany z folderu, w ktorym lezy
(np. `python 01_zamkniecie.py`). Programy z `input()` trzeba odpalic kilka razy
dla roznych danych z polecenia.

## Rozgrzewka

**01_czas_ciszy.py**
- `input()` zawsze zwraca tekst, wiec `"120" + "145"` skleja napisy i daje `120145`.
- Odejmowanie tekstow konczy sie bledem `TypeError`. Jest to zlapane w `try/except`,
  zeby program dzialal dalej i pokazal wynik po zamianie na liczby.
- Po `int()` wychodzi `145 - 120 = 25`.

**02a_alarm.py / 02b_alarm.py**
- 02a: drugi `print()` jest poza `if`, wiec "Pomiar zapisany" wypisuje sie zawsze.
- 02b: drugi `print()` przesuniety do srodka `if`. Dla 69 operator nie dostaje
  zadnego komunikatu, czyli traci potwierdzenie zapisu. Dla 70 dalej dostaje oba.

**03_ktory_modul.py**
- Program sam przechodzi przez 4 kombinacje (69/70 i True/False).
- Kolejnosc: najpierw `and` (Pilne), potem `or` (Sprawdz), na koncu `else`.
- Gdy `or` jest pierwsze, przypadek 70 + nie odpowiada lapie sie juz na "Sprawdz",
  wiec "Pilne" nigdy sie nie wypisze. Bardziej szczegolowy warunek musi byc wyzej.

**04_odliczanie.py**
- `while` wykonuje sie 3 razy (3, 2, 1), potem licznik = 0 i petla konczy.
- `range(0, 15, 3)` daje 5 obrotow: 0, 3, 6, 9, 12. 15 nie wchodzi, bo koniec
  w `range` jest zawsze bez tej liczby.

**05_korekta.py**
- `NONE` przed korekta: 1, po korekcie: 2.
- Jesli traktowac jako brak zarowno `NONE` jak i `BRAK`, to przed bylo 2 braki
  (NONE + BRAK) i po tez 2 (dwa NONE). Dziennik sie zmienil, a liczba brakow nie,
  bo jeden brak zostal poprawiony, a jeden doszedl.

**06_moduly.py**
- Krotek nie da sie zmieniac (`events[1][0] = 4` daje blad), wiec podmieniam caly
  element listy na nowa krotke: `events[1] = (4, "probe", "NONE")`. Lista jest
  zmienialna, krotka nie.

**07_ile_razy.py**
- `get("camera", 0)` zwraca 0, ale NIE dodaje kamery do slownika. Slownik
  wypisany przed i po odczycie jest taki sam.

**08_dwa_raporty.py**
- Na dyzurze A sa 2 rozne moduly (probe, antenna), na obu dyzurach jest tylko probe.
- "Ile razy zgloszono sonde?" - do tego slownik z licznikami (zad. 7).
- "Czy sonde zgloszono na obu dyzurach?" - do tego zbior, bo liczy sie tylko
  czy cos jest, a nie ile razy.

## Wprawki

Wprawki 1-20 byly juz w repo (`zadanie_8/wprawki.py`, zakomentowane). Tu sa
poprawione wersje w osobnych plikach. Co sie zmienilo wzgledem starej wersji:

- **01** - brakowalo `print("Gate closed")`. Dla 0 petla sie nie wykona i program
  wypisze od razu Gate closed.
- **03** - zamiast `:=` zwykly `input()` przed petla i na koncu petli, prostsze.
  Dla 0 na start: Deposits: 0, Total points: 0.
- **04** - komunikat ma dwukropek: `Late packet: 3`. Petla `for` zamiast `while`.
- **05** - stara wersja nadpisywala ostatni element (`queue[-1] = "router"`),
  a mialo byc dopisanie na koniec, wiec teraz `append`. Dodana tez dlugosc kolejki.
- **07** - stara wersja wypisywala wszystkie otwarcia, a mialo byc tylko pierwsze,
  wiec jest `break`. Sprawdzony tez pusty dziennik.
- **08** - stara wersja liczyla `abs()`, czyli brala tez spadki. Teraz liczy sie
  tylko wzrost i jest "No increase" (sprawdzone na liscie malejacej i jednym pomiarze).
- **15** - druga lista z remisem: help 2, next 2.
- **18** - dodana pusta lista, ktora daje No results.
- **20** - zbiory zamiast list do dyzurow, i "1 failure" w liczbie pojedynczej
  tak jak w oczekiwanym wyniku.

Reszta (02, 06, 09-14, 16, 17, 19) robi to samo co wczesniej.

Zeby sprawdzic wprawki z `input()`:
- 01: 3, potem 0
- 03: 5, 2, 8, 0, potem samo 0
- 04: 85, 100, 120, 99, 145
- 13: B, A, D (osobne uruchomienia)
