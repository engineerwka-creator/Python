# Napisz 3 próby logowania z dostepem, brakiem dostepu, zablokowaniem.

Login = "admin"
Password = "lol"

proby = 3
while proby > 0:

    user_login = input("podaj login: ")
    user_password = input("podaj password: ")
    if Login == user_login and Password == user_password:
        print ("dostep przyznany")
        break
    else:
        print ("dostep nieprzyznany")
    proby = proby -1

if proby == 0:
    print ("dostep zablokowany")

#--------------------------------------------------------------------------------
# Napisz skrypt, który po podaniu roku stwierdzi czy mamy rok przestepczy, czy nie przestepczy :)

rok = int(input ("podaj rok "))

if (rok%4 == 0 and rok%100!=0) or (rok%400==0):
    print("rok_przestępny")
else:
    print("rok_nieprzestępny")


    user_login = input("podaj login: ")
    user_password = input("podaj password: ")
    if Login == user_login and Password == user_password:
         print ("dostep przyznany")

#--------------------------------------------------------------------------------------------------
#Przypisz oceny i przedmioty do uczniów a nastepnie zapisz to w pliku csv.
import means
import csv

if __name__ == "__main__":
    print ("Karol i Marcin")

    sum4 = means.mean_arthmetic2([1, 2, 3, ])
    sum5 = means.mean_arthmetic2([4, 5, 6, ])
    sum6 = means.mean_arthmetic2([9, 10, 11, ])
    print("sum4, sum5, sum6 ", sum4, sum5, sum6)

with open('C:\\Users\\engin\\Downloads\\oceny_uczniow.csv', newline='', encoding='utf-8') as csvfile:
    reader = csv.reader(csvfile)
    for row in reader:
        print(row)  # każda linia jako lista



dane = [
    ['Imię', 'Nazwisko', 'Wiek'],
    ['Anna', 'Kowalska', 30],
    ['Jan', 'Nowak', 25]
]

with open('C:\\Users\\engin\\Downloads\\nowy_plik.csv', 'w', newline='', encoding='utf-8') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerows(dane)

s_means_min = 7
s_means_max = 0
s_surname = ""
sx_surname = ""

with open('C:\\Users\\engin\\Downloads\\oceny_uczniow.csv', newline='', encoding='utf-8') as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        print(row['Nazwisko'], row['Matematyka'])  # dostęp przez nazwę kolumny
        print (row)

        s_means = means.mean_arthmetic2([int (row ['Matematyka']), int (row ['Polski']), int (row ['Biologia'])])
        if s_means_max < s_means:
            s_means_max = s_means
            s_surname = row ['Nazwisko']
        if s_means_min > s_means:
            s_means_min = s_means
            sx_surname = row['Nazwisko']
    print ("s_means_max", s_means_max, s_surname)
    print("s_means_min", s_means_min, sx_surname)

#------------------------------------------------------------------------------------
# Napisz skrypt, który w zależności od temperatury mówi nam czy mamy wyjść na zewnątrz.

stan_konta = input("Podaj stan konta ")  # funkcja 'input' oczekuję wprowadzenia danych
stan_konta = int (stan_konta)
stan_konta = stan_konta + 500*2
print (stan_konta)

FN = "Karol "
LN = "Wisniewski"
print (FN + LN)

s = "lghlkgkfdgjlsdkjhfgsjafgk"
print (len (s))

squares = [1, 4, 9, 16, 25]
print (squares)
print (squares[0])
print (squares[3])
print (squares[-1])
print (squares[-3:])

x = 9
y = x/2
y = x//2
y = x**2
print (y)

temperatura = 15
czy_szczesliwy = False
if not temperatura > 10 or czy_szczesliwy:
   print ("wychodzimy")
elif temperatura > -10 and czy_szczesliwy:
   print ("ubierz się ceiepło")
else:
   print ("nie wychodzimy")

for i in range (10):
   print (i)

for i in range (10):
   print ("i")

for i in range (1,10):
   print (i)

for i in range (1,10, 2):
   print (i)

x = "cieplo"
temp = 15
while temp > 10:
   print ("temperatura jest ok", temp, x)
   temp = temp -1

#------------------------------------------------------------------------------------
# Napisz skrypt, który eksportuje oceny uczniów do pliku csv.

x = len("12345abcdef")
print (x)

imiona = ('Jan','Anna', 'Marek' )

# funkcja 'input' oczekuję wprowadzenia danych

przedmiot1 = input(f'Ocena Metematyka - Podaj imię z listy {imiona}  ')

ocena1 = 5
print (ocena1)

przedmiot2 = input(f'Ocena Historia - Podaj imię z listy {imiona}  ')
ocena = ocena1 - 2
print (ocena)

import csv

# Dane do wyeksportowania
dane = [
    {'imie': 'Jan Kowalski', 'matematyka': 4, 'historia': 5},
    {'imie': 'Anna Nowak', 'matematyka': 5, 'historia': 4.5},
    {'imie': 'Piotr Wiśniewski', 'matematyka': 3, 'historia': 3}
]

# Nagłówki kolumn
naglowki = ['imie', 'matematyka', 'historia']

# Nazwa pliku do zapisu
nazwa_pliku = 'oceny.csv'

# Zapisywanie danych do pliku CSV
try:
    with open(nazwa_pliku, 'w', newline='', encoding='utf-8') as plik:
        writer = csv.DictWriter(plik, fieldnames=naglowki, delimiter=';')

        # Zapisanie nagłówka
        writer.writeheader()

        # Zapisanie danych
        writer.writerows(dane)

    print(f"Dane zostały pomyślnie zapisane do pliku '{nazwa_pliku}'.")

except IOError as e:
    print(f"Wystąpił błąd podczas zapisu do pliku: {e}")
open('oceny.csv', 'w', newline='', encoding='utf-8')

#----------------------------------------------------------------------------------------
# Napisz skrypt, eksportuje uczniów oraz ich oceny do csv.

import csv

imiona = ('Jan', 'Anna', 'Marek')

imie = input(f'Ocena Matematyka - Podaj imię z listy {imiona}: ')
if imie not in imiona:
    print("Imię spoza listy")
    exit()

matematyka = int(input("Podaj ocenę z matematyki: "))
historia = float(input("Podaj ocenę z historii: "))

dane = [
    {
        'imie': imie,
        'matematyka': matematyka,
        'historia': historia
    }
]

naglowki = ['imie', 'matematyka', 'historia']
nazwa_pliku = 'oceny.csv'

try:
    with open(nazwa_pliku, 'w', newline='', encoding='utf-8') as plik:
        writer = csv.DictWriter(plik, fieldnames=naglowki, delimiter=';')
        writer.writeheader()
        writer.writerows(dane)

    print(f"Dane zapisane do pliku '{nazwa_pliku}'")

except IOError as e:
    print(f"Błąd zapisu: {e}")
