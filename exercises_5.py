# Napisz skrypt w którym wybór str - koloru, będzie odpowiadał wyborowi cyfry.

def get_color_value_dict(color):
    colors_dict = {
  "black": 0,
  "brow"
  "n": 1,
  "red": 2,
  "orange": 3,
    "yellow" : 4,
    "green" : 5,
    "blue" : 6,
    "violet" : 7,
    "grey" : 8,
    "white" : 9
    }

    return colors_dict.get(color, -1)

def get_color_value(color):
    if color == "black":
        return 0
    if color == "brown":
        return 1
    if color == "red":
        return 2
    if color == "orange":
        return 3
    if color == "yellow":
        return 4
    if color == "green":
        return 5
    if color == "blue":
        return 6
    if color == "violet":
        return 7
    if color == "grey":
        return 8
    if color == "white":
        return 9

color_value = get_color_value("grey")
print (color_value)

color_value = get_color_value_dict("grey")
print (color_value)

#---------------------------------------------------------------------------------------------
# Napisz kalkulator rezystancji (Rezystorów).

def KonwertujKolor(kolor):
    if 'czarny' == kolor:
        return 0
    if 'brazowy' == kolor:
        return 1
    if 'czerwony' == kolor:
        return 2
    if 'pomaranczowy' == kolor:
        return 3
    if 'zolty' == kolor:
        return 4
    if 'zielony' == kolor:
        return 5
    if 'niebieski' == kolor:
        return 6
    if 'fioletowy' == kolor:
        return 7
    if 'szary' == kolor:
        return 8
    if 'bialy' == kolor:
        return 9
    return -1
def kalkulatorRezystorow(kolor1, kolor2, mnoznik):
    wartosc1 = KonwertujKolor(kolor1.lower())
    wartosc2 = KonwertujKolor(kolor2.lower())
    wartosc = wartosc1 * 10 + wartosc2
    wartosc_mnoznika = pow (10, KonwertujKolor (mnoznik.lower()))
    return wartosc * wartosc_mnoznika

rezystancja = kalkulatorRezystorow('szary', 'zielony','czerwony')
print (rezystancja)

#---------------------------------------------------------------------------------------------
# Logika dekompresji znaków.

def decompress_string(compressed_string):
    decompressed_result = ""
    count_str = ""
    current_char = ""

    for char in compressed_string:

        if char.isdigit():
            count_str += char

        else:
            if count_str:
                count = int(count_str)
                decompressed_result += current_char * count

            current_char = char
            count_str = ""

    if count_str:
        count = int(count_str)
        decompressed_result += current_char * count

    return decompressed_result

# Wypisz wskzaną ilość literek w stringu tekst.

import re
tekst = 'a4b3r6'

def dekompresja():

    matches = re.findall(r'([a-zA-Z])(\d+)', tekst)

    wynik = "".join(char * int(count) for char, count in matches)

    return wynik

zdekompresowany_tekst = dekompresja()
print(zdekompresowany_tekst)
from test_triangle_code import test_isosceles

tekst = 'a4b3r6'
wynik = ''
poprzedni_znak = ''


for znak in tekst:
    if 'a' <= znak <= 'z':
        poprzedni_znak = znak
    else:
        wynik = wynik + poprzedni_znak * int(znak)
print (wynik)

#----------------------------------------------------------------------------------------
# Napisz kod który informuje Cię czy brama otwiera się, zamyka, czy się zacieła.

#Ustawienia poczatkowe

przycisk_on = True       #silnik otwiera
przycisk_off = True     #silnik zamyka
czujnik_gora = True     #brama otwiera się
czujnik_dol = True     #brama zamyka się

#Funkcje i zachowanie silnika

def silnik_otworz():
    print ('Brama otwiera się')

def silnik_zamknij():
    print ('Brama zamyka się')

def silnik_stop():
    print ('Blad Spr. Brame i ponownie naciśnij Otwórz lub Zamknij')

przycisk_on = input('brama otwiera się? tak/nie   ').lower () == 'tak'
przycisk_off = input('brama zamyka się? tak/nie  ').lower () == 'tak'

#Warunki otwierania i zamykania bramy

if przycisk_on and czujnik_gora:
    silnik_otworz()

elif przycisk_off and czujnik_dol:
    silnik_zamknij()

else:
    silnik_stop()

#--------------------------------------------------------------------------------------------

#Napisz kod do generowania listy uczniów, przedmiotów i ocen.

import random

# Lista przykładowych imion i nazwisk
imiona = ["Jan", "Anna", "Piotr", "Maria", "Krzysztof", "Julia", "Tomasz", "Alicja"]
nazwiska = ["Kowalski", "Nowak", "Wiśniewski", "Dąbrowski", "Lewandowski", "Wójcik", "Kamiński", "Zieliński"]

# Lista przedmiotów szkolnych
przedmioty = ["Matematyka", "Język polski", "Historia", "Biologia", "Fizyka", "Chemia", "Geografia", "Informatyka"]

# Funkcja generująca oceny dla ucznia
def generuj_oceny():
    return {przedmiot: random.randint(2, 6) for przedmiot in przedmioty}

# Funkcja generująca uczniów i ich oceny
def generuj_uczniow(liczba_uczniow):
    uczniowie = []
    for _ in range(liczba_uczniow):
        imie = random.choice(imiona)
        nazwisko = random.choice(nazwiska)
        oceny = generuj_oceny()
        uczniowie.append({"Imię": imie, "Nazwisko": nazwisko, "Oceny": oceny})
    return uczniowie

# Generowanie i wyświetlanie informacji o uczniach
liczba_uczniow = 5  # Można zmienić na dowolną wartość
uczniowie = generuj_uczniow(liczba_uczniow)

for uczen in uczniowie:
    print(f"{uczen['Imię']} {uczen['Nazwisko']}")
    for przedmiot, ocena in uczen["Oceny"].items():
        print(f"  {przedmiot}: {ocena}")
    print()

#------------------------------------------------------------------------------------------