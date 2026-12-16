venda = float(input("Valor da Venda: "))
todo = 0
quantidade = 0
meta = 5000
while(todo < meta):
    todo = todo + venda
    quantidade +=1
    print(f"Valor da meta arrecadado: {todo}")
    venda = float(input("Valor da Venda: "))

print(f"Meta do dia atingida! Quantidade vendida: R$ {quantidade}")