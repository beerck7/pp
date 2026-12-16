# Zadanie 9 - komentarze

Pliki z danymi (`.txt`, `.csv`) leza obok programow, juz wypelnione przykladami
z polecen. Programy trzeba uruchamiac z tego samego folderu, bo otwieraja pliki
po samej nazwie. Wszystkie pliki sa otwierane przez `with` i `encoding="utf-8"`.

## Rozgrzewka

**01_argo.py** - nie mam skryptu z wykladu, wiec odtworzylem go: `load_events`,
`count_missed`, `save_report` (csv.writer), `show_problems` (csv.DictReader).
Jesli na wykladzie wygladal inaczej, podmien na tamten i porownaj.

Przewidywania:
1. **4 krotki**: probe/NO REPLY, antenna/OK, probe/NO REPLY, camera/NO REPLY.
   Pusty wiersz jest pomijany, a `probe ; NO REPLY` po `strip()` jest normalnym wpisem.
2. **Wiersz 4** (`camera`) - nie ma srednika, wiec `split(";")` daje 1 pole
   zamiast 2 i jest komunikat o bledzie. Pusty wiersz 3 to nie blad, tylko pominiecie.
3. `argo_report.csv`:
   ```
   module,missed
   probe,2
   camera,1
   ```
   antenna nie ma w raporcie, bo liczone sa tylko NO REPLY. Jesli skrypt z
   wykladu wpisywal tez moduly z zerem, to doszedlby wiersz `antenna,0`.
4. Wyswietli sie **probe** (jedyny z co najmniej 2 brakami).

**02_count_replies.py** - zwykle dwa liczniki w petli. Dla nieistniejacego modulu
i pustej listy petla nic nie zliczy, wiec wychodzi (0, 0) bez dodatkowego `if`.

**03_ostrzezenia.py** - `upper()` jest uzyte tylko w warunku, a wypisywany jest
oryginalny `komunikat`, dlatego camera wypisuje sie z malym `warning:`.
Relay nie wchodzi, bo slowo warning jest w srodku, a nie na poczatku.
Wiersze z samymi spacjami tez sa pomijane, bo `strip()` robi z nich "".

## Wprawki

- **01** - licznik w petli. Dla pustej listy petla sie nie wykona i zwroci 0.
- **02** - `strip()` i `lower()` jedno po drugim. Wynik jest wypisany przez
  `repr()`, zeby bylo widac cudzyslowy i pusty napis.
- **03** - liczone sa wszystkie wiersze, rowniez pusty, wiec wychodzi 4.
- **04** - tryb `"w"` czysci plik przy kazdym otwarciu, wiec po ponownym
  uruchomieniu w pliku sa tylko 3 nazwy, a nie 6. (Tryb `"a"` by dopisywal.)
- **05** - pliku nie sprawdzam w funkcji pod katem pustej listy, tylko w kodzie
  ktory ja wywoluje. W `temperatures.txt` jest tez pusty wiersz i wiersz ze spacjami.
- **06** - dla modulu, ktorego nie ma (relay), zwraca `[]`.
- **07** - sprawdzam dlugosc (dokladnie 6 znakow), poczatek `MOD-` i czy dwa
  ostatnie znaki sa cyframi. Numer wiersza liczy tez puste wiersze, dlatego
  MOD-7 jest w wierszu 4, a nie 3.
- **08** - slownik od razu ma trzy klucze z zerami, wiec ERROR ma 0 mimo ze nie
  wystapil. `debug` nie jest w slowniku, wiec jest pomijany. Pusty wiersz tez.
- **09** - `newline=""` przy csv, zeby na Windowsie nie robily sie puste linie
  miedzy wierszami. Naglowek zapisuje sie zawsze, zanim cokolwiek bedzie czytane.
  Wynik idzie do `alerts.csv`.
- **10** - antenna (tested = 0) pominieta przez `continue`, zeby nie dzielic przez 0.
  Relay ma 0%, wiec nie spelnia progu.
