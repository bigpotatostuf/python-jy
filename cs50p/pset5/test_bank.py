from bank import value

def test_value_edge():
    assert value("") == 100
    assert value("10,..@") == 100
    assert value(" ") == 100
    
def test_value_case():
    assert value("HEllO") == 0  
    assert value("hello,") == 0
    
def test_value_normal():    
    assert value("Voila!!") == 100
    assert value("hell o") == 20
    assert value("Good mg") == 100