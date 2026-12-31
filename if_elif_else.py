#--------------------------------------------------------------------------------
# Napisz program, który po wczytaniu liczby naturalnej określającej wiek pewnej osoby sprawdzi, czy jest ona pełnoletnia.

def klient():
    wiek = int(input('Ile masz lat?  '))

    if 18 <= wiek <= 100:
        print ('Pełnoletni')
    elif 1 <= wiek < 18:
        print ('Niepełnoletni')

klient()

#--------------------------------------------------------------------------------
#Napisz program, który po wczytaniu liczby całkowitej określającej temperaturę powietrza, określi czy jest ciepło, zimno czy gorąco.
#Zimno jest wtedy, gdy temperatura spadnie poniżej 17 stopni, ciepło jest w przedziale od 17 do 26 stopni, a gorąco jest powyżej 26 stopni.

def temp():
    t = float (input('Podaj temperaturę?  '))
    if 0 <= t < 17:
        print ('zimno')
    elif 17 < t < 26:
        print ('ciepło')
    else:
        print ('gorąco')

temp()

#--------------------------------------------------------------------------------
#Pętla for z dwoma warunkami

oceny = [1, 2, 3, 4, 5, 6, 7]
for y in oceny:
    if y <= 5:
        print('Kliczko')
    else:
        print ('Lord of the Ring')

print(f"The next number is {y + 1}")

#------------------------------------------------------------

#Get Numbers of pins

def get_number_of_pin (connector_name):
    if connector_name == "Phoenix":
        return 12
    elif connector_name == "d_sub":
        return 9
    else:
        return 0

age = int (input ('podaj wiek?'))
if age >= 18:
    print ('Pełnoletnia Osoba')
else:
    print ('Niepełnoletnia osoba')


print ("Ile  masz lat?")
wiek = int(input())
if wiek < 18:
    print("Nie można sprzedać alkoholu")
elif wiek == 18:
    print("Można sprzedać alkohol")
else:
    print("Zapytać o legitymację")

x = 3
y = 3
iloczyn = x*y
print("iloczyn: " +str(iloczyn))
if y == 0:
    print("Nie można dzielić przez zero")
else:
    iloraz = x/y
    print("iloraz: " +str(iloraz))
    modulo = x%y
    print("modulo: " +str(modulo))

x = ["apple", "banana"]
if "gruszka" not in x:
    print ("Nie ma gruszki")

print ("apple" in x)

#------------------------------------------------------------

#sprawdź czy podane liczby są parzyste czy nieparzyste?

a = 5
b = 8
c = 13
d = 14

x = "Liczba Nieparzysta"
y = "Liczba Parzysta"

if a % 2 == 0:
    print(y)
else:
    print(x)

if b % 2 == 0:
    print(y)
else:
    print(x)

if c % 2 == 0:
    print(y)
else:
    print(x)

if d % 2 == 0:
    print(y)
else:
    print(x)

numbers = [1, 3, 6, 10]
for x in numbers:
    if x % 2 == 0:
        print (f"{x} - parzysta")
    else:
        print (f"{x} - nieparzysta")
