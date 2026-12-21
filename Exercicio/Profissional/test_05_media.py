import pytest
def media(notas):
    return sum(notas) /len(notas)

def test_media_exata():
    assert media([6,8]) == 7
    
def test_media_quebrada():
    assert media(7,7,6) == pytest.approx(6.67, abs = 0.01)