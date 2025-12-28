#pętle - loops

for x in range (0, 10):
    x = x +1
    print (x)

for k in range (0, 10):
    k = 2*k
    print (k)

for k in range (0, 10):
    k = 1 * k
    print (k)

i = 0
while i in range (0, 10):
    i = i + 1
    print (i)

z = 2
while z in range (0, 20):
    print (z)
    break

list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
for x in list:
    if x % 2 == 0:
        print (x)

list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
for x in list:
    if x % 2 == 0:
        print (x)

for x in range(5):
    print (x)

#wypisz cyfry od 1 do 5.

def wypisz_liczby ():

    x = 5
    for x in range (1, 6):
        if x == 3:
            continue
        print (x)
wypisz_liczby ()

def wypisz_liczby2 ():
    x = 0
    while x < 5:
        x = x+1
        print(x)
wypisz_liczby2()

#wypisz cyfry od 1 do 7 po kolei

oceny = [1, 2, 3, 4, 5, 6, 7]
for i in range (len (oceny)):
    print (oceny[i])

# Wypisz imiona zaczynające się na literę 'r' z uwzględnieniem małych i dużych liter.

lista = ["Karol", "Marek", "Rita", "Jan", "Kate"]
for name in lista:
    if "r" in name.lower():  # użycie lower() pozwala wykryć także wielkie "R"
        print(name)

#wypisz cyfry od 1 do 5 z użyciem pętli while.

def wypisz_liczby2 ():
    x = 0
    while x < 5:
        x = x+1
        print(x)
wypisz_liczby2()

def wypisz_liczby2():
    for x in range(1, 6):
        print(x)

y = 0
while y < 7:
    print(y)
    y += 1

for a in range(5, 10):
    if a % 2 == 0:
        print ("Liczba jest parzysta: "+str (a))
    else:
    #a % 2 == 1:
        print("Liczba jest nie parzysta: "+str (a))
b = 30
x = 2
while x < 100:
    print("Liczba: x=", x, x, x, b, x*b, sep = "     ", end = "  Koniec LINI\n")
    x = x * x


counter = 0
for a in range(10, 100):
    if a % 10 == 0:
        counter += 1
print("counter =", counter)


for a in range(0, 10):
    if a % 2 == 0:
        print(f"The number {a} is even: True")
    else:
        print(f"The number {a} is even: False")

#wypisz cyfry od 1 do 5 z użyciem pętli for.

for i in range(1, 6):
    print(i)

#wypisz cyfry od 1 do 5 z użyciem pętli while.

i = 1
while i < 6:
    print(i)
    i = i + 1

#przefiltruj liczby większe niż 10 z listy

lista = [11, 6, 13, 17, 2, 14, 19]

def wieksze_niż_10 (lista):
    wynik = []
    for x in lista:
        if x > 10:
            wynik.append(x)
    return wynik
wynik = wieksze_niż_10 (lista)
print (wynik)

#sprawdź czy podane liczby są parzyste czy nieparzyste?
numbers = [1, 3, 6, 10]
for x in numbers:
    if x % 2 == 0:
        print (f"{x} - parzysta")
    else:
        print(f"{x} - nieparzysta")

#Python: What kind of loop we have? Write the code how to use it them? (for, while)

for x in range (1, 6):
    print (x)

x = 1
while x < 6:
    print (x)
    x = x + 1

#Pętla for - liczby parzyste od 2 do 10.

print("Pętla for – liczby parzyste od 2 do 10:")
for i in range (2, 11, 2):
    print (i)

#Pętla for - liczby nieparzyste od 1 do 10.

print("Pętla for – liczby nieparzyste od 2 do 10:")
for i in range (1, 11, 2):
    print (i)


#przefiltruj liczby większe niż 10.

lista = [5, 16, 7, 12, 3, 19, 20, 43]

print ("Liczby większe niż 10:")
for i in lista:
    if i > 10:
        print (i)

wynik = [x for x in lista if x > 10]
print ("Liczby większe niż 10:", wynik)

#Regarding the “List”, write a code to show the list with 1, 3, 5?

list = [1, 3, 5]

print ("Oto nasza lista:")
print (list)

#wypisz wszystkie imiona w których występuje litera i

imiona = ["Adam", "Marek", "Irek", "Kasia", "Lilu", "Miki"]

print ("W tym imieniu występuje litera i:")
for y in imiona:
    if "i" in y.lower():
        print (y)

w = 2

while w in range (1,11):
    print (w)
    w = w + 2

#zadanie ze słownikiem

oceny = {
    "Ania": 5,
    "Marek": 3,
    "Iza": 2,
    "Kamil": 4,
    "Monika": 6
}

print ("Uczniowie z oceną 4 i wyższą:")
for uczen, ocena in oceny.items():
    if ocena >= 4:
        print (f"{uczen}: {ocena}")

auto = {
    "Ford": 1985,
    "Opel": 2023,
    "Fiat": 1982,
    "Toyota": 2004,
    "MAN": 1966
}

print ("Auta starsze niż 2004 rok:")
for old_cars, rocznik in auto.items():
    if rocznik < 2004:
        print (old_cars)


#przypisz stolicę do państwa
kraje = {
    "Polska": "Warszawa",
    "Francja": "Paryż",
    "Niemcy": "Berlin",
    "Włochy": "Rzym",
    "Hiszpania": "Madryt"
}


print ("Lista krajów i ich stolic:")
for kraj, stolica in kraje.items():
    print (f"{kraj} - {stolica}")

#Eliminacje do Mistrzostw świata

kraje = {
    "Polska": 2, "Finlandia": 1,
    "Francja": 4, "Belgia": 3,
    "Niemcy": 5, "Ukraina": 1,
    "Włochy": 3, "Holandia": 3,
    "Hiszpania": 5, "Portugalia": 4
}

print ("Wyniki wszystkich krajów w rozegranych meczach:")
isnewline = False
for kraj, wynik in kraje.items():
    endline = " "
    if isnewline == True:
        endline = "\n"
    print (f" {kraj} - {wynik}", end = endline)
    isnewline = not isnewline
