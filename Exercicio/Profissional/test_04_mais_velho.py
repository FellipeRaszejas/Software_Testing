def mais_velho(idades):
    return max(idades, key=idades.get)

def test_mais_velho():
    assert mais_velho({"Ana": 20, "Bia": 35, "Caio": 28}) == "Bia"