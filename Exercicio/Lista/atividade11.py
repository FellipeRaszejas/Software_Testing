carrinho = ["Leite", "Biscoito", "Leite", "Azeite", "Pão", "Biscoito", "Pão"]
itens_unicos = []
for item in carrinho:
    presente = itens_unicos.count(item)
    if(presente == 0 ):
        itens_unicos.append(item)
        
print(itens_unicos)