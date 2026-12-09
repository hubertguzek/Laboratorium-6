# Zadanie 1
print("Zadanie 1")
import pandas as pd
df = pd.read_csv('demografia.csv', decimal=',', na_values=['NA', 'n/a', 'NaN'])
print(df)
print()

# Zadanie 2
print("Zadanie 2")
import pandas as pd
df = pd.read_csv('demografia.csv', decimal=',', na_values=['NA', 'n/a', 'NaN'])
indeks = df['2022'].idxmax()
print("Kraj z największym przyrostem ludności w 2022 roku:")
print(df.loc[indeks, 'KRAJE'])
print("Przyrost ludności:", df.loc[indeks, '2022'])
print()

# Zadanie 3
print("Zadanie 3")
import pandas as pd
df = pd.read_csv('demografia.csv', decimal=',', na_values=['NA', 'n/a', 'NaN'])
dane = df.drop(columns=['KRAJE'])
maksymalne_wartosci = dane.max()
rok = maksymalne_wartosci.idxmax()
najwiekszy_przyrost = dane.max().max()
indeks = dane[rok].idxmax()
print("Rok największego przyrostu:", rok)
print("Największy przyrost ludności:", najwiekszy_przyrost)
print("Kraj:", df.loc[indeks, 'KRAJE'])
print()

# Zadanie 4
print("Zadanie 4")
import pandas as pd
data = {
    'ID': [1, 2, 3, 4, 5],
    'Imię': ['Anna', 'Jan', 'Katarzyna', 'Tomasz', 'Michał'],
    'Nazwisko': ['Kowalska', 'Nowak', 'Wiśniewska', 'Kaczmarek', 'Zieliński'],
    'Stanowisko': ['Manager', 'Programista', 'Konsultant', 'Programista', 'Manager'],
    'Wiek': [35, 28, 40, 30, 45],
    'Pensja': [8000, 4500, 6000, 5500, 7000]
}
df = pd.DataFrame(data)
print("Dane wszystkich pracowników:")
print(df)
print()

# Zadanie 4 a)
print("a)")
print("Pracownicy z pensją większą niż 5000 PLN:")
df_wysoka_pensja = df[df['Pensja'] > 5000]
print(df_wysoka_pensja)
print()


# Zadanie 4 b)
print("b)")
print("Pracownicy posortowani według wieku:")
df_sort = df.sort_values(by='Wiek')
print(df_sort)
print()

# Zadanie 4 c)
print("c)")
print("Średnia pensja na poszczególnych stanowiskach:")
srednia_pensja = df.groupby('Stanowisko')['Pensja'].mean()
print(srednia_pensja)
print()

# Zadanie 4 d)
print("d)")
zmiany = {
    'ID': [1, 2],
    'Nowe_stanowisko': ['Dyrektor', 'Starszy programista']
}
df_zmiany = pd.DataFrame(zmiany)
df_polaczony = pd.merge(df, df_zmiany, on='ID', how='left')
print("Pracownicy po zmianie stanowiska:")
print(df_polaczony)
print()

# Zadanie 4 e)
print("e)")
df_polaczony.to_csv('pracownicy.csv', index=False, sep=';')
print("Dane zapisano do pliku pracownicy.csv")
print()

# Zadanie 4 f)
print("f)")
df_wczytany = pd.read_csv('pracownicy.csv', sep=';')
print("Dane wczytane z pliku CSV:")
print(df_wczytany)
print()

# Zadanie 5
print("Zadanie 5")
import pandas as pd
data = {
    'Nr_albumu': [1, 2, 3, 4, 5],
    'Imię': ['Anna', 'Jan', 'Katarzyna', 'Tomasz', 'Michał'],
    'Nazwisko': ['Kowalska', 'Nowak', 'Wiśniewska', 'Kaczmarek', 'Zieliński'],
    'Ocena': [4.5, 3.0, 5.0, 4.0, 2.5],
    'WiekS': [22, 21, 24, 23, 25]
}
df = pd.DataFrame(data)
print("Dane wszystkich studentów:")
print(df)
print()

# Zadanie 5 a)
print("a)")
print("Studenci z oceną większą niż 4:")
df_dobre_oceny = df[df['Ocena'] > 4]
print(df_dobre_oceny)
print()

# Zadanie 5 b)
print("b)")
print("Studenci posortowani według wieku:")
df_sort = df.sort_values(by='WiekS')
print(df_sort)
print()

# Zadanie 5 c)
print("c)")
print("Średni wiek studentów dla poszczególnych ocen:")
sredni_wiek = df.groupby('Ocena')['WiekS'].mean()
print(sredni_wiek)
print()

# Zadanie 5 d)
print("d)")
poprawa = {
    'Nr_albumu': [2, 5],
    'Ocena_poprawa': [4.0, 3.5]
}
df_poprawa = pd.DataFrame(poprawa)
df_polaczony = pd.merge(df, df_poprawa, on='Nr_albumu', how='left')
print("Dane studentów po połączeniu z protokołem popraw:")
print(df_polaczony)
print()

# Zadanie 5 e)
print("e)")
df_polaczony.to_csv('studenci.csv', index=False, sep=';')
print("Dane zapisano do pliku studenci.csv")
print()

# Zadanie 5 f)
print("f)")
df_wczytany = pd.read_csv('studenci.csv', sep=';')
print("Dane wczytane z pliku CSV:")
print(df_wczytany)
print()

# Zadanie 5 g)
print("g)")
nowy_student = {
    'Nr_albumu': [6],
    'Imię': ['Piotr'],
    'Nazwisko': ['Wiśniewski'],
    'Ocena': [4.5],
    'WiekS': [22],
    'Ocena_poprawa': [None]
}
df_nowy = pd.DataFrame(nowy_student)
df_wczytany = pd.concat([df_wczytany, df_nowy], ignore_index=True)
print("DataFrame po dodaniu nowego studenta:")
print(df_wczytany)
print()

# Zadanie 5 h)
print("h)")
print("Unikalne oceny studentów:")
print(df_wczytany['Ocena'].unique())
print()

# Zadanie 5 i)
print("i)")
liczba_studentow = (df_wczytany['Ocena'] == 5).sum()
print("Liczba studentów z oceną równą 5:")
print(liczba_studentow)