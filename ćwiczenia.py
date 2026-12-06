# Zadanie 3
print("Zadanie 3")
import f_mat
print("--- Sposób A (cały moduł) ---")
print("Kwadrat 10:", f_mat.kwadrat(10))
print("Sześcian 3:", f_mat.szescian(3))
print("Suma 10 i 5:", f_mat.dodaj(10, 5))

from f_mat import kwadrat, szescian, dodaj
print("\n--- Sposób B (wybrane funkcje) ---")
print("Kwadrat 10:", kwadrat(10))
print("Sześcian 3:", szescian(3))
print("Suma 10 i 5:", dodaj(10, 5))
print()