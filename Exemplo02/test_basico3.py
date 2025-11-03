def somar(a,b):
    return a + b

def comprimento(lista):
    return len(lista)

def test_comprimento():
    assert comprimento([2,3,4,5,6,7]) == 6

def test_somar():
    assert somar(5,3) == 8