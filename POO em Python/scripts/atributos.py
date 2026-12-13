# Verificações com assert: onde cada atributo mora e o que acontece ao alterá-lo.
# Rode: python estudante-atributos-testavel.py


class Estudante:
    escola = "Senai"

    def __init__(self, nome, matricula):
        self.nome = nome
        self.matricula = matricula

    def __str__(self):
        # Correção: sem o espaço inicial do original (" {self.nome}...")
        return f"{self.nome} - {self.matricula} - {self.escola}"


aluno_01 = Estudante("Guilherme", 1)
aluno_02 = Estudante("Casio", 2)

# 1. O objeto guarda SÓ os atributos de instância (__dict__ = dicionário do objeto)
assert vars(aluno_01) == {"nome": "Guilherme", "matricula": 1}
assert "escola" not in vars(aluno_01)  # escola NÃO foi copiada para o objeto
assert Estudante.__dict__["escola"] == "Senai"  # escola mora na classe

# 2. Alterar atributo de instância afeta só aquele objeto
aluno_01.matricula = 3
assert (aluno_01.matricula, aluno_02.matricula) == (3, 2)
assert str(aluno_01) == "Guilherme - 3 - Senai"

# 3. Alterar o atributo pela CLASSE afeta todos os objetos (compartilhado)
Estudante.escola = "Senai SP"
assert aluno_01.escola == aluno_02.escola == "Senai SP"

# 4. Atribuir pelo OBJETO não altera a classe: cria um atributo de instância
#    com o mesmo nome, que "esconde" (shadowing) o da classe só nesse objeto
aluno_01.escola = "DIO"
assert vars(aluno_01)["escola"] == "DIO"
assert aluno_02.escola == "Senai SP"
assert Estudante.escola == "Senai SP"

# 5. Apagar o atributo de instância faz a busca voltar para a classe
del aluno_01.escola
assert aluno_01.escola == "Senai SP"

# 6. Objetos da mesma classe podem ter quantidades diferentes de atributos
aluno_02.idade = 17
assert len(vars(aluno_02)) == 3 and len(vars(aluno_01)) == 2

print(aluno_01)
print(aluno_02)
print("Todos os asserts passaram.")