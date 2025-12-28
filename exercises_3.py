#--------------------------------------------------
from isogram_code import result

imie = 'Karol'  #zmienna imie
wiek = 35       #zmienna wiek

print (imie, 'ma', wiek, 'lat')

wiek_za_15_lat = wiek + 15
print (imie, 'ma', wiek_za_15_lat, 'lat')
#-------------------------------------------------
cena_netto = 49.99
stawka_vat = 0.23

#Cena_Brutto = cena_netto * (1+stawka_vat)

print (int (cena_netto * (1+stawka_vat)))
cena_brutto = (cena_netto * (1+stawka_vat))

print (cena_brutto)

if cena_brutto > 100:
    print ('Drogi Produkt')
elif cena_brutto < 100:
    print('Tani Produkt')
else:
    print ('Produkt do Wyceny')

#print digits 1 to 5
for x in range (1,6):
    print (x)

for char in imie:
    print (char)
#-------------------------------------------

STAWKA_PROWIZJI = 0.05
cena_startowa = 100
numer_produktu = 1


for numer_produktu in range(3):
    cena_produktu = cena_startowa + (numer_produktu * 10)
    prowizja = (cena_produktu * STAWKA_PROWIZJI)

    print(f"Produkt numer {numer_produktu + 1}: Prowizja wynosi {prowizja} zł.")

STAWKA_PROWIZJI = 0.05
cena = 200

STAWKA_PROWIZJI = 0.05
cena = 200

def oblicz_prowizje(cena):
    wynik = cena * STAWKA_PROWIZJI
    print(wynik)

oblicz_prowizje(cena)

def przywitaj():
    print("Cześć!")
przywitaj()
#---------------------------------------
cena = 100
# print(cena * 0.05)

cena = 200
# print(cena * 0.05)

cena = 300
# print(cena * 0.05)

def oblicz_prowizje(cena):
    print(cena * 0.05)

oblicz_prowizje(100)
oblicz_prowizje(200)
oblicz_prowizje(300)
#--------------------------------------------

def przywitaj(imie):
    print (f'Cześć, {imie}!')

przywitaj('Karol')
przywitaj('Ala')

#---------------------------------------------

def reverse (text):
    result = ""
    for c in reversed(text):
        result += c
    return (result)
print (reverse("Karol")  )

def reverse2(text):
    return text[::-1]
print (reverse2("Karol"))

#------------------------------------------------

#odwrócenie tekstu
def odwroc_tekst(tekst):
    return tekst[::-1]

Tekst = "Karol"

print (Tekst[::-1])
print (Tekst[::-2])
print (Tekst[::-3])


print (Tekst[0])
print (Tekst[4])
print (Tekst[-1])
print (Tekst[:3])
print (Tekst[2:4])
print (Tekst[::2])

#------------------------------------------------

# #Zliczanie wystąpień liter

def count_chars(text):
    counter = {}
    for char in text:
        counter[char] = counter.get(char, 0) + 1
    return counter

print(count_chars("test"))

def policz_litery(tekst):
    counter = {}
    for litera in tekst:
        counter [litera] = counter.get(litera, 0) +1
    return counter
print(policz_litery("zmartwychwstanie"))

def policz_litery(tekst):
    liczniki = {}
    for litera in tekst:
        liczniki [litera] = liczniki.get(litera, 0) +1
    return liczniki
print(policz_litery("tekst"))

from collections import Counter
print(Counter("hello world"))

#------------------------------------------------

#Zamiana listy liczb na listę tylko liczb większych niż 10

liczby = [5, 12, 11, 3, 16, 20, 6, 9, 12]
liczby.append (120)
liczby.remove(20)
liczby.sort()
print (liczby.count(12))


print ("Lista liczb większych niż 10:")
for x in liczby:
    if x > 10:
        print (x)

def NowaLista(liczby):
    wynik = []
    for x in liczby:
        if x > 10:
            wynik.append(x)
    return wynik

l = NowaLista(liczby)
print (l)

#---------------------------------------------------------------------------------
# Pokaż działanie słownika.

student = {
    "imie": "Anna",
    "wiek": 22,
    "kierunek": "Informatyka"
}
print(student["imie"])  # Anna
print(student.get("wiek"))  # 22

student ["imie"] = "Karol"
print(student["imie"])

student["Location"] = "Wrocław"
print (student["Location"])

print (student)
del student["wiek"]

for klucz, wartosc in student.items():
    print(f"{klucz} → {wartosc}")

liczby = {1, 2, 3, 3, 4}
print(liczby)  # {1, 2, 3, 4}

liczby.add(5)
liczby.remove(2)

for x in liczby:
    print(x)

a = {1, 2, 3}
b = {3, 4, 5}

print(a | b)  # suma: {1, 2, 3, 4, 5}
print(a & b)  # przecięcie: {3}
print(a - b)  # różnica: {1, 2}

owoce = {"jabłko", "banan", "gruszka"}

if "banan" in owoce:
    print("Banan jest w zbiorze.")


else:
    print("Banana nie ma w zbiorze.")

if True:
   print(f"{bool} Yes")

else:
   print(f"{bool} No")

#----------------------------------------------------------------------------
# Napisz skrypt, który waliduje numer ISBN jeśli jest poprawny.

def validate_ISBN (ISBN):
    total = 0
    index = 10
    for znak in ISBN:
        if znak.isdigit():
            total = total + int(znak) * index
            index -= 1
        if znak == 'X':
            total = total + 10 * index
            index -= 1
    return total % 11 == 0
wynik = validate_ISBN ("3-598-21507-X")
print (wynik)

moja_lista = ['jabłko', 'banan', 'gruszka']
for owoc in moja_lista:
    print(owoc)

#----------------------------------------------------------------------------