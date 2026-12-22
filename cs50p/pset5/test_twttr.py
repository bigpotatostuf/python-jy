from twttr import shorten

def test_shorten_default():
    assert shorten("") == ""
    assert shorten(" ") == " "
    assert shorten(".,:@#$") == ".,:@#$"
    
def test_shorten_edge():
    assert shorten("A,E,I,O,U") == ",,,,"
    assert shorten("AEIOU") == ""
    assert shorten("aeiou") == ""

def test_shorten_numbers():
    assert shorten("123") == "123"
    assert shorten("top10") == "tp10"
    
def test_shorten_case_preserved():
    assert shorten("Mount") == "Mnt"
    assert shorten("Hey, There") == "Hy, Thr"
    