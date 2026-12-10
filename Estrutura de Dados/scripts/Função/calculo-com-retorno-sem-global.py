# Boa prática em testes: receber os valores por parâmetro e devolver o resultado
# Não depende de estado externo, então o mesmo resultado sai sempre
def calcular_salario_com_bonus(salario, bonus):
    return salario + bonus


print("Salário com bônus:", calcular_salario_com_bonus(2000, 500))
print("Repetindo a chamada:", calcular_salario_com_bonus(2000, 500))
