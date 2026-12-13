# Decorador: função que recebe uma função e devolve outra que a "envolve".
# Marcadores de tema nos comentários:
#   [1] definição do decorador (recebe funcao, devolve envelope)
#   [2] *args e **kwargs: repassam qualquer argumento para a função original
#   [3] o @ é só um atalho para: funcao = decorador(funcao)
# Rode: python decorador-basico.py
import io
from contextlib import redirect_stdout


# [1] O decorador precisa existir ANTES de ser usado com @
def meu_decorador(funcao):
    # [1] envelope substitui a função original; funcao fica guardada (closure)
    def envelope(*args, **kwargs):  # [2] aceita qualquer argumento
        print("Faz algo antes de executar a função.")
        resultado = funcao(*args, **kwargs)  # [2] repassa tudo, sem alterar
        print("Faz algo depois de executar a função.")
        return resultado  # sem este return, quem chama recebe None

    return envelope  # [1] devolve a função, sem chamar


# [3] Com o atalho @
@meu_decorador
def ola_mundo():
    print("Olá mundo!")
    return "OK"


# [2] Função com argumentos posicionais e nomeados
@meu_decorador
def somar(a, b, *, arredondar=False):
    total = a + b
    return round(total) if arredondar else total


# [3] Sem o atalho: exatamente o que o @ faz por baixo
def ola_mundo_manual():
    print("Olá mundo!")
    return "OK"


ola_mundo_manual = meu_decorador(ola_mundo_manual)


# ---------------------------- Uso ----------------------------

retorno = ola_mundo()

# --------------------------- Testes --------------------------

assert retorno == "OK"

# [1] A ordem: antes -> função original -> depois
saida = io.StringIO()
with redirect_stdout(saida):
    ola_mundo()
assert saida.getvalue().splitlines() == [
    "Faz algo antes de executar a função.",
    "Olá mundo!",
    "Faz algo depois de executar a função.",
]

# [3] Com @ ou na mão, o resultado é o mesmo
saida_manual = io.StringIO()
with redirect_stdout(saida_manual):
    assert ola_mundo_manual() == "OK"
assert saida_manual.getvalue() == saida.getvalue()

# [2] Argumentos posicionais (args) e nomeados (kwargs) chegam intactos
with redirect_stdout(io.StringIO()):
    assert somar(2, 3) == 5
    assert somar(2.4, 0.4, arredondar=True) == 3


# [2] args é uma TUPLA e kwargs é um DICIONÁRIO
def espiar(*args, **kwargs):
    return args, kwargs


assert espiar(1, 2, cor="azul") == ((1, 2), {"cor": "azul"})

# [3] Depois de decorada, o nome ola_mundo aponta para o envelope
assert ola_mundo.__name__ == "envelope"  # problema resolvido em decorador-wraps-introspeccao.py

print("Todos os asserts passaram.")
