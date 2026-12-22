from hello import hello
import sys

print(sys.path)

def test_default():
    assert hello("rose") == "hello, rose"
    
def test_argument():
    assert hello() == "hello, world"