# Napisz kod do symulacji bootloadera z obsługą aktualizacji.

import os
import time

FIRMWARE_FILE = "firmware.py"
UPDATE_FILE = "update.py"


def check_for_update():
    """Sprawdza, czy dostępny jest plik z aktualizacją."""
    return os.path.exists(UPDATE_FILE)


def install_update():
    """Zastępuje stary program nowym."""
    print("🔄 Instaluję aktualizację oprogramowania...")
    os.replace(UPDATE_FILE, FIRMWARE_FILE)
    print("✅ Aktualizacja zakończona!")


def run_firmware():
    """Uruchamia główny program użytkownika."""
    print("🚀 Uruchamiam program użytkownika...")
    time.sleep(1)
    os.system(f"python {FIRMWARE_FILE}")


def main():
    print("🧠 Bootloader startuje...")
    time.sleep(1)

    if check_for_update():
        print("📦 Wykryto nową wersję oprogramowania!")
        install_update()
    else:
        print("✅ Brak aktualizacji, uruchamiam istniejący program.")

    run_firmware()


if __name__ == "__main__":
    main()

#------------------------------------------------------------------------------------
# Generators

def squares (list_of_numbers):
    squares = []
    for number in list_of_numbers:
        squares.append(number ** 2)
    return squares

lista = squares([1,2,3,4,5,6,7])
print (lista)

def gen_squares (list_of_numbers):
    for numnber in list_of_numbers:
        yield numnber ** 2

numbers = gen_squares([1,2,3,4,5,6,7])

first = next(numbers)
print (first)

second = next(numbers)
print (second)

third = next(numbers)
print (third)

for n in numbers:
    print (n)

def gen_seats(amount):
    n = 0
    yield 'a'
    n += 1
    yield 'b'
    yield 'c'
    yield 'd'

    yield 'a'
    yield 'b'
    yield 'c'
    yield 'd'

a = gen_seats(1)
print (next(a))
print (next(a))
print (next(a))
print (next(a))
print (next(a))
print (next(a))
print (next(a))
print (next(a))

def gen_seats_2(amount):
    i = int (amount /4)
    for val in range(i):
        yield 'a'
        yield 'b'
        yield 'c'
        yield 'd'

xx = gen_seats_2(10)
print()


for L in xx:
    print (L)

def gen_seats_3(amount):

    SEATS_IN_ROW = ['A', 'B', 'C', 'D']

    for seat in range(amount):
        yield SEATS_IN_ROW[seat % 4]

xx = gen_seats_3(10)
print()

for L in xx:
    print(L)

#------------------------------------------------------------------------------------
# Sprawdź czy podane dane znajdują się we wskazanych lokalizacjach i plikach.

import os

def incremetal (a):
    b = a + 2
    print (b)

incremetal(5)
incremetal(8)
incremetal(10)

def jabko ():
    print ("gruszka")

jabko ()

print ("gruszka")

def find (destination, extention):
    for name in os.listdir(destination):
        extentionLenght = len (extention)
        if name[-extentionLenght:] == extention:
        #print (name[-extentionLenght:])
            print (name)
    print (os.listdir(destination))
find ("c:\\Users\\engin", "ini")
find ("c:\\Windows", "exe")
find ("C:\\Python_Projects\\Python_Poradnik",".py")

def find (destination, extention):
    for name in os.listdir(destination):
        extentionLenght = len (extention)
        if name[-extentionLenght:] == extention:
        #print (name[-extentionLenght:])
            print (name)
    print (os.listdir(destination))
find ("c:\\Windows", "dat")

#------------------------------------------------------------------------------------
