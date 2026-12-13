# =====================================================================
# HERANÇA MÚLTIPLA
# Uma classe filha herda de DUAS ou mais classes ao mesmo tempo.
# Sintaxe: class C(A, B):
# A ordem na declaração importa: ela define a prioridade dos métodos.
# =====================================================================


# ---------------------------------------------------------------------
# Classe base comum a todos os usuários
# ---------------------------------------------------------------------
class Usuario:
    def __init__(self, email: str, senha: str):
        self.email = email
        self.senha = senha

    def autenticar(self, senha_digitada: str) -> bool:
        return self.senha == senha_digitada


# ---------------------------------------------------------------------
# MIXINS: classes pequenas que oferecem UM comportamento extra.
# Não são feitas para existir sozinhas; servem para ser combinadas.
# ---------------------------------------------------------------------
class MixinLogAuditoria:
    def registrar_acao(self, acao: str) -> str:
        # Usa self.email, que vem da classe Usuario.
        # Por isso o mixin só funciona combinado com Usuario.
        return f"[AUDIT {self.email}] {acao}"


class MixinExportacao:
    def exportar_formato(self) -> str:
        return "CSV"


# ---------------------------------------------------------------------
# Classe que herda de TRÊS classes ao mesmo tempo:
# - Usuario: autenticação, email e senha
# - MixinLogAuditoria: registro de ações
# - MixinExportacao: exportação de relatórios
# ---------------------------------------------------------------------
class CoordenadorRelator(Usuario, MixinLogAuditoria, MixinExportacao):
    pass  # não precisa de código próprio: tudo vem das classes pai


coord = CoordenadorRelator("coord@escola.com", "coord999")

# Métodos vindos de Usuario
assert coord.autenticar("coord999") is True

# Métodos vindos dos mixins
assert coord.registrar_acao("Gerou relatório") == "[AUDIT coord@escola.com] Gerou relatório"
assert coord.exportar_formato() == "CSV"


# ---------------------------------------------------------------------
# MRO (Method Resolution Order): a ordem em que o Python procura métodos
# ---------------------------------------------------------------------
print("MRO de CoordenadorRelator:", [c.__name__ for c in CoordenadorRelator.__mro__])


# ---------------------------------------------------------------------
# CONFLITO DE NOMES: duas classes pai com o mesmo método "quem"
# A ordem em "class C(A, B)" decide qual método é usado.
# ---------------------------------------------------------------------
class A:
    def quem(self):
        return "A"


class B:
    def quem(self):
        return "B"


class C(A, B):   # A vem primeiro: quem() de A ganha
    pass


class D(B, A):   # B vem primeiro: quem() de B ganha
    pass


assert C().quem() == "A"
assert D().quem() == "B"
print("C().quem():", C().quem(), "| D().quem():", D().quem())
print("MRO de C:", [k.__name__ for k in C.__mro__])

print("Herança múltipla: todos os testes passaram!")
