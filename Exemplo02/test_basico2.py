def eh_positivo(numero):
    return numero > 0

def test_he_positivo():
    assert eh_positivo(5) == True
    assert eh_positivo(-5) == False