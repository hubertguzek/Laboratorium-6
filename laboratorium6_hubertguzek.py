# Zadanie 4
print("Zadanie 4")
import random
szczesliwa_liczba = random.randint(1, 100)
print("Twoja szczęśliwa liczba: {}".format(szczesliwa_liczba))

roczniki = [2003, 2004, 2005, 2004, 2006, 2005]
szczesliwy_rocznik = random.choice(roczniki)
print("Wylosowany szczęśliwy rocznik w grupie: {}".format(szczesliwy_rocznik))
print()

# Zadanie 5
print("Zadanie 5")
import random
kule = list(range(1, 50))
wylosowane = random.sample(kule, 6)
wylosowane.sort()

print("Wylosowane liczby w Dużym Lotku: {}".format(wylosowane))
print()

# Zadanie 6
print("Zadanie 6")
import time
sekundy = int(input("Podaj liczbę sekund do odliczenia: "))

while sekundy > 0:
    print("Pozostało sekund: {}".format(sekundy))
    time.sleep(1)
    sekundy -= 1

print("Koniec czasu!")
print()

# Zadanie 7
print("Zadanie 7")
from datetime import datetime
data_lab = datetime(2024, 12, 10)
data_kolokwium = datetime(2024, 12, 17)
dzisiaj = datetime.now()

dni_od_lab = (dzisiaj - data_lab).days
dni_do_kolokwium = (data_kolokwium - dzisiaj).days

print("Data kolokwium: {}".format(data_kolokwium.strftime('%d %B %Y')))
print("Liczba dni od laboratoriów: {}".format(dni_od_lab))
print("Liczba dni pozostałych do kolokwium: {}".format(dni_do_kolokwium))
print()

# Zadanie 8
print("Zadanie 8")
slowa = ["for", "print", "break", "done", "bad"]

import keyword
for slowo in slowa:
    czy_kluczowe = keyword.iskeyword(slowo)
    print("Czy słowo '{}' jest słowem kluczowym? {}".format(slowo, czy_kluczowe))
print()

# Zadanie 9
print("Zadanie 9")
import math
import keyword

print("--- Funkcje i atrybuty modułu MATH ---")
print(dir(math))

print("\n--- Metody typu TUPLE ---")
print(dir(tuple))

print("\n--- Funkcje i atrybuty modułu KEYWORD ---")
print(dir(keyword))
print()

# Zadanie 10
print("Zadanie 10")
import random

min_val = int(input("Podaj początek przedziału: "))
max_val = int(input("Podaj koniec przedziału: "))

krotka = tuple(random.randint(min_val, max_val) for _ in range(10))
print("Wylosowana krotka: {}".format(krotka))

iloczyn = 1
for x in krotka:
    iloczyn *= x

n = len(krotka)
srednia_geometryczna = iloczyn ** (1 / n)

print("Średnia geometryczna krotki wynosi: {}".format(srednia_geometryczna))