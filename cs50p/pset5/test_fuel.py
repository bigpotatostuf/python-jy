from fuel import convert, gauge
import pytest


def test_convert_edge():
    with pytest.raises(ValueError):
        convert("cat/10")
        convert("11/10")
        convert("-1/4")
        convert("1/-7")
    with pytest.raises(ZeroDivisionError):
        convert("1/0")
    

def test_convert_normal():
    assert convert("1/4") == 25
    assert convert("2/3") == 67

        
def test_gauge():
    assert gauge(1) == 'E'
    assert gauge(99) == 'F'
    assert gauge(70) == "70%"