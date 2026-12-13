# Método de instância, método de classe (@classmethod) e método estático (@staticmethod).
# Marcadores de tema nos comentários:
#   [1] construtor e atributos de instância (self)
#   [2] método de classe: recebe cls, usado como método de fábrica (factory method)
#   [3] método estático: não recebe self nem cls, função utilitária
# Rode: python pessoa-metodos.py
from datetime import date


class Pessoa:
    # [2] Atributo de classe: contador compartilhado, alterado pelo método de classe
    total_criadas = 0

    # [1] Método construtor: inicializa o objeto recém-criado
    def __init__(self, nome, idade):
        # [1] Atributos de instância: o valor vem dos parâmetros
        self.nome = nome
        self.idade = idade
        # [2] Toda criação de objeto atualiza o contador da classe
        Pessoa.registrar_criacao()

    # [2] Método de classe que acessa e MODIFICA o estado da classe
    @classmethod
    def registrar_criacao(cls):
        cls.total_criadas += 1

    # [2] Método de fábrica: cria uma Pessoa a partir da data de nascimento.
    #     hoje é opcional: em produção usa a data atual; nos testes, uma data fixa.
    @classmethod
    def criar_a_partir_data_nascimento(cls, ano, mes, dia, nome, hoje=None):
        # [3] Reaproveita o método estático para calcular a idade
        idade = cls.calcular_idade(date(ano, mes, dia), hoje)
        # [2] cls(...) em vez de Pessoa(...): uma subclasse recebe objeto do próprio tipo
        return cls(nome, idade)

    # [3] Método estático: só usa os parâmetros que recebe
    @staticmethod
    def calcular_idade(nascimento, hoje=None):
        hoje = hoje or date.today()
        # Compara tuplas (mês, dia): True se o aniversário deste ano ainda não chegou.
        # Na subtração, True vale 1 e False vale 0.
        ainda_nao_fez = (hoje.month, hoje.day) < (nascimento.month, nascimento.day)
        return hoje.year - nascimento.year - ainda_nao_fez

    # [3] Método estático: regra de negócio que não depende de objeto nem de classe
    @staticmethod
    def e_maior_idade(idade):
        return idade >= 18

    # [1] Texto exibido por print(objeto)
    def __str__(self):
        return f"{self.nome}, {self.idade} anos"


class Aluno(Pessoa):  # [2] subclasse, usada para provar a vantagem de cls
    pass


# ---------------------------- Uso ----------------------------

HOJE = date(2026, 12, 13)  # data fixa: resultados iguais em qualquer dia de execução

# [1] Criando pessoa: FORA da classe, sem indentação
p = Pessoa("Raszejas", 21)
print(p.nome, p.idade)

# [2] Criando pessoa pelo método de fábrica (chamado pela classe, sem objeto)
ana = Pessoa.criar_a_partir_data_nascimento(2005, 3, 10, "Ana", HOJE)
print(ana)

# [3] Método estático chamado pela classe
print(Pessoa.e_maior_idade(p.idade))

# --------------------------- Testes --------------------------

# [1] Atributos de instância guardados no objeto
assert vars(p) == {"nome": "Raszejas", "idade": 21}
assert str(ana) == "Ana, 21 anos"

# [3] Valores-limite da idade: véspera, dia e dia seguinte do aniversário
assert Pessoa.calcular_idade(date(2005, 12, 14), HOJE) == 20  # aniversário amanhã
assert Pessoa.calcular_idade(date(2005, 12, 13), HOJE) == 21  # aniversário hoje
assert Pessoa.calcular_idade(date(2005, 12, 12), HOJE) == 21  # aniversário ontem

# [3] Valores-limite da maioridade
assert Pessoa.e_maior_idade(17) is False
assert Pessoa.e_maior_idade(18) is True
assert Pessoa.e_maior_idade(19) is True

# [3] Também pode ser chamado pelo objeto, mas não recebe o objeto
assert p.e_maior_idade(p.idade) is True

# [2] Fábrica chamada pela subclasse: cls é Aluno -> cria um Aluno
bia = Aluno.criar_a_partir_data_nascimento(2010, 1, 1, "Bia", HOJE)
assert type(bia) is Aluno
assert isinstance(bia, Pessoa)
assert bia.idade == 16

# [2] O método de classe modificou o atributo de classe a cada criação
assert Pessoa.total_criadas == 3  # p, ana, bia

print("Todos os asserts passaram.")