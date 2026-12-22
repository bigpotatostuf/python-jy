from twttr import shorten

def test_shorten_default():
    assert shorten("") == ""
    assert shorten(" ") == " "
    assert shorten(".,:") == ".,:"
    
def test_shorten_edge():
    assert shorten("A,E,I,O,U") == ",,,,"
    assert shorten("AEIOU") == ""
    assert shorten("aeiou") == ""
    
    