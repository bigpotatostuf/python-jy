from plates import is_valid

def test_isvalid_len_check():
    assert is_valid("CS0") == False
    assert is_valid("CSdsfsdf50") == False
    
def test_isvalid_edge():
    assert is_valid("@#!$%") == False
    assert is_valid("        ") == False
    
def test_isvalid_numbers():
    assert is_valid("Hle049") == False
    assert is_valid("He490") == True
    assert is_valid("He934") == True
    assert is_valid("23445") == False
    assert is_valid("He93s") == False
    
def test_isvalid_letter():
    assert is_valid("hel12") == True
    assert is_valid("1SA56") == False
    assert is_valid("s1230") == False
    assert is_valid("Csder") == True
    
    
    