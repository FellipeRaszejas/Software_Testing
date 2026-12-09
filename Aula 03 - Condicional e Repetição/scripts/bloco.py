def sacar(valor:float):
    saldo = 500.0
    if saldo >= valor:
        print("Valor sacado")
        print("Retire o seu cartão, e não esqueça o dinheiro :)")
    print("Esse texto funciona fora do if, ou seja, ele não depende da condição do if para ser executado, logo se o valor for maior que o saldo, ele será executado mesmo assim, e não é isso que queremos, então vamos colocar um else para tratar esse caso")
sacar(10000.0)