# =====================================================================
# HERANÇA SIMPLES
# Uma classe filha herda de UMA única classe pai.
# Sintaxe: class Filha(Pai):   <- não esqueça os dois-pontos ":"
# =====================================================================


# ---------------------------------------------------------------------
# Classe PAI (superclasse): guarda o que é comum a todos os usuários
# ---------------------------------------------------------------------
class Usuario:
    def __init__(self, email: str, senha: str):
        # Estes atributos serão herdados pelas classes filhas
        self.email = email
        self.senha = senha

    def autenticar(self, senha_digitada: str) -> bool:
        # Método herdado: todas as filhas podem usá-lo
        return self.senha == senha_digitada


# ---------------------------------------------------------------------
# Classe FILHA (subclasse): herda de Usuario e acrescenta "nota"
# ---------------------------------------------------------------------
class Aluno(Usuario):
    def __init__(self, email: str, senha: str, nota: float = 0.0):
        # super().__init__ chama o construtor de Usuario primeiro.
        # Assim, email e senha são criados no objeto Aluno.
        super().__init__(email, senha)

        # Atributo próprio de Aluno (Usuario não tem nota)
        self.nota = nota

    def aprovado(self) -> bool:
        # Regra específica de Aluno
        return self.nota >= 6.0


# ---------------------------------------------------------------------
# Outra classe FILHA: herda de Usuario e acrescenta "nivel_acesso"
# ---------------------------------------------------------------------
class Adm(Usuario):
    def __init__(self, email: str, senha: str, nivel_acesso: str = "TOTAL"):
        super().__init__(email, senha)  # reaproveita email e senha
        self.nivel_acesso = nivel_acesso  # atributo próprio de Adm


# ---------------------------------------------------------------------
# Testes: criamos objetos das classes filhas e verificamos o comportamento
# ---------------------------------------------------------------------
aluno = Aluno("aluno@escola.com", "1234", nota=8.5)
adm = Adm("admin@escola.com", "admin123")

# Método herdado de Usuario, usado por Aluno
assert aluno.autenticar("1234") is True
assert aluno.autenticar("errada") is False

# Método próprio de Aluno
assert aluno.aprovado() is True

# Adm não tem "nota", porque só Aluno define esse atributo
assert not hasattr(adm, "nota")

# Ambos herdam email e senha de Usuario
assert adm.email == "admin@escola.com"

# Nota abaixo da média: aprovado() retorna False
aluno_reprovado = Aluno("x@escola.com", "1", nota=5.0)
assert aluno_reprovado.aprovado() is False

print("Herança simples: todos os testes passaram!")
print("Aluno aprovado:", aluno.aprovado())
print("Nível de acesso do Adm:", adm.nivel_acesso)
