# Pierwsza i druga Linia
# Łączenie słów
# wybór liter z wyrazów
# funkcja liczenia znaków

s = "Pierwsza Linia.\nDruga Linia"
print (s)

print (r"C:\ jakas\nazwa")

print ("""
    -h Wyświetl tą wiadomość użycia
    -H  Nazwa hosta do podłączenia""")

x = 3 * ("un" + "ium")
print (x)

print (3 * "un" + "ium")

print ("Py" "thon")

prefix = "Py"
print (prefix + "thon")

word = "python"
print (word [0])
print (word [5])

print (word [-1])
print (word [-4])

print (word [0:3])
print (word [:3])

print (word [4:42])
print (word [4:])

s =("hfdshgkjfhdgkjldfshgkjdhg")
print (len (s))

name = input("Jak masz na imię? ")
print(f"Cześć {name}!")

fruits = ["jablko", "banan"]
list ("banan")

(squares) = [1, 2, 3, 4, 5]
print (squares)

#-----------------------------------------------------------------------
# Połącz tekst

str_1 = 'test'
str_2 = 'piatek'
str_result = str_1 + str_2

str_result2 = ''
str_result2 += str_1
str_result2 += str_2

print (str_result)
print (str_result2)

#-----------------------------------------------------------------------

# Tekst (string)
print ("proszę podać wartość: ")

imie = input ()
nazwisko = "Wiśniewski"
imie_nazwisko = imie+ " " + nazwisko
print(imie_nazwisko)

# Liczby całkowite (int)
print ("proszę podać wartość: ")
x = int(input())
print ("proszę podać wartość dwa: ")
y = int(input())
suma = x + y
print("suma: " +str(suma))

wiek = 25
print(wiek)

# Liczby zmiennoprzecinkowe (float)
temp = 36.6
print(temp)

# Wartości logiczne (bool)
czy_programuje = True
print(czy_programuje)

#---------------------------------------------------------------

imie = 'Karol'
wiek = 20

print ('Cześć mam na imię ',imie, 'i mam', wiek, 'lat')

kot = 'Mruczek'
print (f'Mam kota o imieniu', kot,)

kot = 'Mruczek'
print (f'Mam kota o imieniu {kot}')

#„Mam kota o imieniu Mruczek, który ma 3 lata”

cat = 'Mruczek'
age = 3
print (f'Mam kota o imieniu {cat},który ma {age} lata')

name = input ('Podaj imie?')
age = int (input ('podaj wiek?'))
print (f'Mam na imie {name} i mam {age + 5} lat')

#--------------------------------------------------------------------------------
#Napisz program, który zamieni minuty na godziny i minuty.

def czas():
    godzina = (220//60)
    minuty = (220%60)
    print (str(godzina)+'h', str(minuty)+'min')

czas()
#lub
print(str(220//60)+'h',str(220%60)+'min')

#--------------------------------------------------------------------------------
#Napisz program, który po wczytaniu cyfry, wypisze jej nazwę słownie.

def losuj():
    cyfra = int(input('podaj cyfrę  '))
    cyfra_tekst = {0:'zero', 1:'jeden', 2: 'dwa', 3: 'trzy', 4: 'cztery', 5: 'pięć', 6: 'sześć', 7: 'siedem', 8: 'osiem', 9: 'dziewięć'}
    print (cyfra_tekst.get (cyfra))

losuj()

#--------------------------------------------------------------------------------
# Podaj stan konta po dodaniu dowolnej kwoty

stan_konta = int (input("podaj stan konta "))
stan_konta = ((stan_konta) + 500)
print (stan_konta)

#--------------------------------------------------------------------------------
# Dopasuj imie do wieku.

person = {"name": "Kate", "age": 19}
print (person)

#--------------------------------------------------------------------------------
#wypisz cyfry od 1 do 5 z użyciem pętli while i for.
from colorama import Fore, Back, Style

for x in range (1,6):
    print (x, '\n')

y = 0
while y < 5:
    y = y + 1
    print (y,'\n')

#--------------------------------------------------------------------------------
#wypisz liczby parzyste i nieparzyste

for b in range (1,10):
    if b % 2 == 0:
        print (Fore.LIGHTYELLOW_EX + 'liczby sa parzyste' + str (b), '\n')
    else:
        print (Fore.LIGHTRED_EX + 'liczby sa nieparzyste' + str (b), '\n')


def Halo(name):
    print ("Karol")

def Uczelnia(name):
    print ("Polytechnic")

#--------------------------------------------------------------------------------
#Obliczamy resztę z dzielenia:
a = 6
b = 3
print (a % b) #0

c = 5
d = 2
print (c % d) #1

#--------------------------------------------------------------------------------
#Wskazujemy na typy liczb int (4) czy float (4.0).

print (type (a + b))
print (type (a - b))
print (type (a * b))
print (type (a / b))

#--------------------------------------------------------------------------------
# Wypisz liczby w zakrsie, dlugosc i 3 razy sklej string.

oceny = [11, 10, 9, 7, 8, 2, 3, 4, 5, 6]
for x in range (len(oceny)):
    print (oceny[x])

length = len(oceny)
print (length)

x = 3 * ("Kar" + "vip ")
print (x)

#---------------------------------------------------------------------------

# Wypisz ilość liter występujących w stringu.

def count_chars(text):
    counter = {}
    for char in text:
        counter[char] = counter.get(char, 0) + 1
    return counter
print(count_chars("tttttest"))

#---------------------------------------------------------------------------

oceny = [4, 5, 3, 2, 1, 6, 5, 4]
oceny_marka = [3, 2, 3, 2, 1, 2, 1, 3]
oceny_kozaka = [4, 5, 6, 5, 5, 6, 5, 3]

marek_set = set(oceny_marka)
kozak_set = set(oceny_kozaka)
print(kozak_set.difference(marek_set))

oceny = list(set(oceny))
print(oceny)

oceny_all = ([4, 5, 3, 2, 5], [4, 3, 2, 5], [5, 4, 3])

oceny_slownik = {}
oceny_slownik["marek"] = [4, 5, 3, 2, 5]
oceny_slownik["kozak"] = [4, 3, 2, 5]
print (oceny_slownik["marek"])

for k,v in oceny_slownik.items():
   print(k,v)

#---------------------------------------------------------------------------------------
#Wypisz: litery 'imienia', imię dużymi i małymi literami, długość, podmień część liter.

name = "Wojtek"
for letter in name:
   print (letter)

name = "Wojtek"

name = name.upper()
print(name)

name = name.lower()
print(name)

print (len(name))

name = name.replace("tek", "dzislaw")
name = name.replace("tek", "  7734")
print(name)

#---------------------------------------------------------------------------------
# Rozbij zdanie na pojedyncze wyrazy.

test_string = "ala ma kota i szczura"
test_string = test_string.replace(" ","*")
test_string = test_string.split("*")
print(test_string)

#---------------------------------------------------------------------------------

# Wypisz tylko liczby większe niż 10 z listy.

lista = [11, 6, 13, 17, 2, 14, 19]

def wieksze_niż_10 (lista):
    wynik = []
    for x in lista:
        if x > 10:
            wynik.append(x)
    return wynik
wynik = wieksze_niż_10 (lista)
print (wynik)