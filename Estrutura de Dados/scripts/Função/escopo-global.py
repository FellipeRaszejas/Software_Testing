# Escopo global: a palavra-chave global permite alterar a variável de fora da função
salario = 2000


def salario_bonus(bonus):
    global salario
    salario += bonus  # soma ao valor existente
    return salario


print("Salário após bônus:", salario_bonus(500))

# Atenção: "salario =+ bonus" NÃO soma. Ele coloca o sinal + em bonus e atribui
# o resultado. Com bonus = 500, salario passaria a valer 500.
