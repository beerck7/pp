# 1. Ostatnie sekundy przed zamknięciem  

# Wczytaj nieujemną liczbę sekund. Za pomocą while wypisz kolejne wartości od podanej liczby do 1, a potem komunikat Gate closed. Dla 3 oczekujemy 3, 2, 1 i komunikatu. Sprawdź też, co program wypisze dla 0.

# co_co_co = int(input("Podaj co co co: "))
# while(co_co_co>0):
#     print(co_co_co)
#     co_co_co -= 1
    

# 2. Harmonogram kopii zapasowych  

# Pierwsza kopia powstaje w 5. minucie, a kolejne co 7 minut. Okno serwisowe kończy się w 30. minucie. Użyj for i range(), żeby wypisać minuty rozpoczęcia kopii przed końcem okna. Oczekiwany wynik to 5, 12, 19, 26.

# for i in range(5,30,7):
#     print(i, end=" ")
    
# 3. Punkty na automacie  

# Automat przyjmuje dodatnie liczby punktów. Wczytuj kolejne wartości, aż gracz poda 0. Na koniec wypisz liczbę wpłat i sumę punktów. Dla 5, 2, 8, 0 oczekujemy Deposits: 3 i Total points: 15. Sprawdź też przypadek, w którym pierwszą wartością jest 0.

# deposits = 0
# total_points = 0
# while(liczba := int(input("Podaj liczbe: ")))!=0:
#     deposits += 1
#     total_points += liczba
    
# print(f"Deposits: {deposits}")
# print(f"Total points: {total_points}")

# 4. Które pakiety się spóźniły?

# Wczytaj pięć czasów odpowiedzi w milisekundach. Pakiet uznaj za spóźniony, jeśli czas odpowiedzi przekracza 100. Podczas wczytywania wypisuj numery spóźnionych pakietów, licząc od 1. Po pętli wypisz ich łączną liczbę. Dla 85, 100, 120, 99, 145 oczekujemy Late packet: 3, Late packet: 5 oraz Total late packets: 2.

# late_packet = 0
# total_late_packets = 0
# i = 1
# while i<=5:
#     liczba = int(input("Podaj pakiet: "))
#     if(liczba > 100):
#         late_packet = i
#         total_late_packets += 1
#         print(f"Late packet {late_packet}")
#     i+=1
# print(f"Total late packets: {total_late_packets}")

# 5. Pomyłka w kolejce zgłoszeń  

# Kolejka to ["printer", "monitor", "keyboard", "projector"]. Wypisz pierwsze i ostatnie zgłoszenie oraz długość kolejki. Do odczytu ostatniego zgłoszenia użyj indeksu ujemnego. Zastąp drugie zgłoszenie przez "scanner", na końcu dopisz "router" i wyświetl listę po zmianach.

# queue = ["printer", "monitor", "keyboard", "projector"]
# print(f"Pierwsze: {queue[0]}")
# print(f"Ostatnie: {queue[-1]}")
# queue[1] = "scanner"
# queue[-1] = "router"
# print(queue)

# 6. Pomiary podejrzane o błąd

# Czujnik przekazał [18, -1, 21, 99, 22, -1]. Zbuduj nową listę zawierającą tylko pomiary od 0 do 50 włącznie. Zachowaj ich kolejność. Wypisz nową listę oraz liczbę odrzuconych wpisów. Oczekiwany wynik to [18, 21, 22] i Rejected readings: 3.

# sensor = [18, -1, 21, 99, 22, -1]
# new_sensor = []
# rejected_readings = 0
# for i in range(0,len(sensor)):
#     if(sensor[i]>=0 and sensor[i]<=50):
#         new_sensor.append(sensor[i])
#     else:
#         rejected_readings += 1
# print(f"Nowa tablica: {new_sensor}")
# print(f"Rejected readings: {rejected_readings}")

# 7. Pierwsze otwarcie drzwi  

# Dziennik stanów to ["CLOSED", "CLOSED", "OPEN", "CLOSED", "OPEN"]. Użyj pętli po indeksach, żeby znaleźć indeks pierwszego otwarcia. Dla podanych danych oczekujemy 2. Jeśli otwarcia nie było, wypisz Door never opened. Sprawdź również pusty dziennik.

# states = ["CLOSED", "CLOSED", "OPEN", "CLOSED", "OPEN"]
# isopen = 0
# for i in range(0,len(states)):
#     if states[i] == "OPEN":
#         isopen+=1
#         print(f"Otwarty indeks: {i}")
# if(isopen == 0):
#     print("Door never opened")
    
    
# 8. Największy skok temperatury  

# Dla listy [18, 19, 24, 21, 25] znajdź największy wzrost między dwoma sąsiednimi pomiarami. Wypisz wartość wzrostu oraz oba pomiary. Tutaj największy wzrost to 5 stopni, z 19 do 24. Jeśli żadna para sąsiednich pomiarów nie wykazuje wzrostu albo pomiarów jest mniej niż dwa, wypisz No increase.

# lista = [18, 19, 24, 21, 25]
# max_wzrost = 0
# pomiar_l = 0
# pomiar_r = 0
# for i in range(0,len(lista)-1):
#     if(abs(lista[i+1]-lista[i])>max_wzrost):
#         max_wzrost=abs(lista[i+1]-lista[i])
#         pomiar_l = lista[i]
#         pomiar_r = lista[i+1]
# print(f"Najwiekszy wzrost: {max_wzrost}, miedzy {pomiar_l} i {pomiar_r}")

# 9. Trzy pola jednego odczytu  

# Rekord ("entrance", 12, True) zawiera nazwę czytnika, minutę odczytu i informację o powodzeniu. Odczytaj nazwę przez indeks, a następnie rozpakuj całą krotkę do trzech zmiennych i wypisz 12 entrance OK. Dla False ostatnim polem komunikatu ma być ERROR.

# odczyt = ("entrance", 12, True)

# nazwa = odczyt[0]
# print(nazwa)

# nazwa, minuta, powodzenie = odczyt

# if powodzenie:
#     print(minuta, nazwa, "OK")
# else:
#     print(minuta, nazwa, "ERROR")

# 10. Korekta rekordu  

# Rekord ("station-3", 15, "NO SIGNAL") ma błędną minutę. Poprawna wartość to 18. Rozpakuj rekord i utwórz nową krotkę z poprawioną minutą. Wypisz obie krotki i sprawdź, czy pierwotny zapis nadal zawiera 15.

# rekord = ("station-3", 15, "NO SIGNAL")

# nazwa, minuta, status = rekord

# poprawiony_rekord = (nazwa, 18, status)

# print("Pierwotny rekord:", rekord)
# print("Poprawiony rekord:", poprawiony_rekord)
# print("Czy pierwotna minuta to 15?", rekord[1] == 15)

# 11. Co jest już gotowe do odbioru?  

# Każda krotka zawiera nazwę sprzętu oraz status. W pętli rozpakuj rekordy i wypisz nazwy sprzętów ze statusem "READY", zgodnie z kolejnością na liście.

# equipment = [
#     ("laptop", "IN REPAIR"),
#     ("projector", "READY"),
#     ("router", "READY"),
#     ("printer", "RECEIVED"),
# ]

# for nazwa, status in equipment:
#     if status == "READY":
#         print(nazwa)

# 12. Czy naprawa pomogła?  

# Każdy rekord zawiera nazwę urządzenia i czas odpowiedzi przed naprawą oraz po niej. Dla danych [("A", 120, 90), ("B", 80, 85), ("C", 100, 100)] wypisz tylko urządzenia, których czas odpowiedzi się skrócił, wraz z różnicą w milisekundach. Oczekiwany wynik to A 30.

# urzadzenia = [("A", 120, 90), ("B", 80, 85), ("C", 100, 100)]

# for nazwa, przed, po in urzadzenia:
#     if po < przed:
#         roznica = przed - po
#         print(nazwa, roznica)

# 13. Czy jest jeszcze wolne miejsce?  

# Słownik {"A": 0, "B": 4, "C": 1} przechowuje liczbę wolnych miejsc w salach. Wczytaj nazwę sali i wypisz liczbę wolnych miejsc albo odpowiedni komunikat: No seats available lub Unknown room. Sprawdź dane "B", "A" oraz "D".

# rooms = {"A": 0, "B": 4, "C": 1}

# room = input("Podaj nazwe sali: ")

# if room not in rooms:
#     print("Unknown room")
# elif rooms[room] == 0:
#     print("No seats available")
# else:
#     print(rooms[room])

# 14. Stan półki po dostawie  

# Początkowy stan to {"HDMI": 3, "USB": 2}. Dostawa zawiera 2 przewody HDMI oraz 4 przewody Ethernet. Zaktualizuj słownik, używając get() z wartością domyślną 0. Na koniec wypisz wszystkie pary nazwa-liczba za pomocą items().

# stock = {"HDMI": 3, "USB": 2}

# stock["HDMI"] = stock.get("HDMI", 0) + 2
# stock["Ethernet"] = stock.get("Ethernet", 0) + 4

# for nazwa, liczba in stock.items():
#     print(nazwa, liczba)

# 15. Który przycisk wybierano najczęściej?  

# Dla listy ["help", "next", "help", "back", "next", "help"] policz w słowniku użycia każdego przycisku. Następnie wypisz nazwę przycisku z największą liczbą użyć oraz jego licznik. Dla tych danych oczekujemy help 3. Zmień dane tak, by powstał remis, i wypisz wtedy wszystkie przyciski z najwyższym wynikiem.

# buttons = ["help", "next", "help", "back", "next", "help"]
# counts = {}

# for button in buttons:
#     counts[button] = counts.get(button, 0) + 1

# najwiecej = max(counts.values())

# for button, liczba in counts.items():
#     if liczba == najwiecej:
#         print(button, liczba)

# 16. Czas pracy według projektu  

# Każdy rekord zawiera nazwę projektu i liczbę minut. Dla [("Atlas", 25), ("Bridge", 40), ("Atlas", 35), ("Bridge", 20), ("Spark", 15)] zsumuj czasy osobno dla każdego projektu. Za pomocą items() wypisz tylko projekty, które zajęły co najmniej godzinę. Oczekujemy Atlas 60 i Bridge 60.

# records = [
#     ("Atlas", 25),
#     ("Bridge", 40),
#     ("Atlas", 35),
#     ("Bridge", 20),
#     ("Spark", 15),
# ]

# projects = {}

# for nazwa, minuty in records:
#     projects[nazwa] = projects.get(nazwa, 0) + minuty

# for nazwa, minuty in projects.items():
#     if minuty >= 60:
#         print(nazwa, minuty)

# 17. Jedno ostrzeżenie na urządzenie  

# Dziennik zawiera kolejne odczyty (minute, device, temperature). Alarm występuje przy temperaturze co najmniej 70 stopni. Wypisz urządzenie i minutę jego pierwszego alarmu. Każde urządzenie ma pojawić się w raporcie tylko raz, w kolejności wystąpienia pierwszych alarmów.

# readings = [
#     (0, "A", 68),
#     (1, "B", 72),
#     (2, "A", 70),
#     (3, "B", 75),
#     (4, "A", 69),
# ]

# zgloszone = []
# for id,name,value in readings:
#     if value >= 70 and name not in zgloszone:
#         print(name, id)
#         zgloszone.append(name)
        
# 18. Wyniki turnieju  

# Każdy rekord to (player, points). Gracz może pojawić się w kilku rundach. Zsumuj punkty każdego gracza, wypisz wyniki wszystkich osób, a potem podaj wszystkich zwycięzców. Sprawdź też pustą listę, dla której program powinien wypisać No results.

# Amy i Alex mają po 9 punktów i oboje wygrywają.

# rounds = [
#     ("Amy", 5),
#     ("Alex", 8),
#     ("Amy", 4),
#     ("Sam", 3),
#     ("Alex", 1),
# ]

# wyniki = {}

# for gracz, punkty in rounds:
#     wyniki[gracz] = wyniki.get(gracz, 0) + punkty

# if len(wyniki) == 0:
#     print("No results")
# else:
#     print("Wyniki:")

#     for gracz, punkty in wyniki.items():
#         print(gracz, punkty)

#     najlepszy_wynik = max(wyniki.values())

#     print("Zwyciezcy:")

#     for gracz, punkty in wyniki.items():
#         if punkty == najlepszy_wynik:
#             print(gracz)

# 19. Bilans po wypożyczeniach  

# Początkowo w magazynie są {"laptop": 2, "projector": 1}. Każda krotka opisuje operację (item, change). Wartość ujemna oznacza wypożyczenie, dodatnia zwrot. Przetwarzaj operacje po kolei. Jeśli wypożyczenie spowodowałoby ujemny stan, wypisz Loan rejected i zachowaj dotychczasową liczbę sztuk. Po każdej operacji podaj aktualny stan danego sprzętu.

# transactions = [
#     ("laptop", -1),
#     ("projector", -1),
#     ("projector", -1),
#     ("laptop", 1),
# ]

# Trzecia operacja powinna zostać odrzucona. Stan końcowy to {"laptop": 2, "projector": 0}.

# stock = {"laptop": 2, "projector": 1}

# transactions = [
#     ("laptop", -1),
#     ("projector", -1),
#     ("projector", -1),
#     ("laptop", 1),
# ]

# for item, change in transactions:
#     nowy_stan = stock[item] + change

#     if nowy_stan < 0:
#         print("Loan rejected")
#     else:
#         stock[item] = nowy_stan

#     print(item, stock[item])

# print("Stan koncowy:", stock)

# 20. Raport z dwóch dyżurów  

# Rejestr zawiera krotki (shift, device, status). Dla każdego urządzenia policz wszystkie odczyty i osobno awarie. Następnie wypisz urządzenia, którym przydarzyła się co najmniej jedna awaria na każdym z dwóch dyżurów. Każdą nazwę wypisz tylko raz.

# event_log = [
#     ("A", "router", "FAIL"),
#     ("A", "camera", "OK"),
#     ("A", "router", "FAIL"),
#     ("B", "router", "OK"),
#     ("B", "router", "FAIL"),
#     ("B", "camera", "FAIL"),
# ]

# W pierwszej części raportu oczekujemy router: 4 readings, 3 failures i camera: 2 readings, 1 failure. W drugiej części powinien pojawić się tylko router.

event_log = [
    ("A", "router", "FAIL"),
    ("A", "camera", "OK"),
    ("A", "router", "FAIL"),
    ("B", "router", "OK"),
    ("B", "router", "FAIL"),
    ("B", "camera", "FAIL"),
]

odczyty = {}
awarie = {}
awarie_a = []
awarie_b = []

for dyzur, urzadzenie, status in event_log:
    odczyty[urzadzenie] = odczyty.get(urzadzenie, 0) + 1

    if status == "FAIL":
        awarie[urzadzenie] = awarie.get(urzadzenie, 0) + 1

        if dyzur == "A" and urzadzenie not in awarie_a:
            awarie_a.append(urzadzenie)

        if dyzur == "B" and urzadzenie not in awarie_b:
            awarie_b.append(urzadzenie)

print("Raport:")

for urzadzenie, liczba in odczyty.items():
    liczba_awarii = awarie.get(urzadzenie, 0)
    print(f"{urzadzenie}: {liczba} readings, {liczba_awarii} failures")

print("Awaria na obu dyzurach:")

for urzadzenie in awarie_a:
    if urzadzenie in awarie_b:
        print(urzadzenie)