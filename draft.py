import pytest

# 3. Moduły i Import: import serial, os, sys.

# 4. Parsowanie Arggumentów, argparse
# python com.py --type com1 --bitrate 9600
# parsowanie (przetwarza dane wejściowe i zamienia je w strukturę, którą program może łatwo używać):
# type = com1; bitarate = 9600

# 5. Klasy dziedziczenia, Metody, obiekty, atrybuty

# 6. klasy abstrakcyjne,

#---------------------------------------------------------------------------------
# Otworzenie pliku który nie istnieje.

# try i except ??????????????????

@pytest.fixture
def user():
    return {"name": "Admin", "role": "root"}

def test_role(user):
    assert user["role"] == "root"
