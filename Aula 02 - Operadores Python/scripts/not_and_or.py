

#AND: tudo devem ser true
#OR: apenas uma deve ser true
#NOT: O contrário/negação da afirmação é true
print(True and True)
print(True and False)
print(True or True)
print(True or False)
print('--------------------------------------------------------------')
saldo = 1000

saque = 250
limite = 200
conta_especial = True


saldo >= saque and saque <= limite or conta_especial and saldo >= saque


(saldo >= saque and saque <= limite) or (conta_especial and saldo >= saque)