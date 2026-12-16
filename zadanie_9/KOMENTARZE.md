# Zadanie 9 - komentarze

Pliki z danymi (`.txt`, `.csv`) leza obok programow, juz wypelnione przykladami
z polecen. Programy trzeba uruchamiac z tego samego folderu, bo otwieraja pliki
po samej nazwie. Wszystkie pliki sa otwierane przez `with` i `encoding="utf-8"`.

## Rozgrzewka

**01_argo.py** - skrypt z wykladu (W9), bez docstringow. Dopisane sa tylko dwa
`print()` w `else`, zeby bylo widac liste krotek i ich liczbe.

Przewidywania:
1. **4 krotki**: probe/NO REPLY, antenna/OK, probe/NO REPLY, camera/NO REPLY.
   Pusty wiersz jest pomijany (`if not text: continue`), a `probe ; NO REPLY`
   po `strip()` na calym wierszu i na obu polach jest normalnym wpisem.
2. **Wiersz 4** (`camera`) - nie ma srednika, wiec `split(";")` daje `["camera"]`,
   czyli 1 pole zamiast 2. Wypisze sie `Line 4: expected two fields`.
   Numer liczy `enumerate(..., start=1)`, wiec pusty wiersz 3 tez sie liczy.
3. `argo_report.csv`:
   ```
   module,missed_replies
   probe,2
   camera,1
   ```
   antenna nie ma w raporcie, bo `count_missed_replies` dodaje do slownika
   tylko moduly z NO REPLY.
4. Wyswietli sie `probe: 2 missed replies` (jedyny z co najmniej 2 brakami).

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
  ostatnie znaki sa cyframi. Numer wiersza daje `enumerate(plik, start=1)`, jak
  w `load_events` z wykladu, i liczy tez puste wiersze, dlatego
  MOD-7 jest w wierszu 4, a nie 3.
- **08** - slownik od razu ma trzy klucze z zerami, wiec ERROR ma 0 mimo ze nie
  wystapil. `debug` nie jest w slowniku, wiec jest pomijany. Pusty wiersz tez.
- **09** - `newline=""` przy csv, zeby na Windowsie nie robily sie puste linie
  miedzy wierszami. Naglowek zapisuje sie zawsze, zanim cokolwiek bedzie czytane.
  Wynik idzie do `alerts.csv`.
- **10** - antenna (tested = 0) pominieta przez `continue`, zeby nie dzielic przez 0.
  Relay ma 0%, wiec nie spelnia progu.
