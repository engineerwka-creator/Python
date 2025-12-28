import pytest
import isogram_code

def test_isIsogram():
    isogram = isogram_code.isIsogram ( "kolesław" )
    assert isogram == True


def test_Not_isIsogram():
    isogram = isogram_code.isIsogram ( "kolory" )
    assert isogram == False

def test_Isoggram_special_ch():
    isogram = isogram_code.isIsogram("six-year-old")
    assert isogram == True