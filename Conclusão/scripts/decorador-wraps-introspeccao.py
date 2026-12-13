# Introspecção e functools.wraps: o decorador não pode apagar a identidade da função.
# Marcadores de tema nos comentários:
#   [1] introspecção: consultar dados da função em tempo de execução
#   [2] problema: sem wraps, a função decorada "vira" envelope
#   [3] solução: @functools.wraps copia nome, docstring e outros dados
# Rode: python decorador-wraps-introspeccao.py
import functools
import inspect


# [2] Decorador SEM wraps
def decorador_sem_wraps(funcao):
    def envelope(*args, **kwargs):
        return funcao(*args, **kwargs)

    return envelope


# [3] Decorador COM wraps: a forma recomendada
def decorador_com_wraps(funcao):
    @functools.wraps(funcao)  # [3] copia os metadados de funcao para envelope
    def envelope(*args, **kwargs):
        return funcao(*args, **kwargs)

    return envelope


@decorador_sem_wraps
def calcular_desconto(preco, percentual):
    """Retorna o preço com desconto aplicado."""
    return preco * (1 - percentual / 100)


@decorador_com_wraps
def calcular_frete(peso_kg, distancia_km):
    """Retorna o valor do frete."""
    return 5 + peso_kg * 0.5 + distancia_km * 0.1


# ---------------------------- Uso ----------------------------

# [1] Introspecção: perguntar à função quem ela é
print("Sem wraps:", calcular_desconto.__name__, "|", calcular_desconto.__doc__)
print("Com wraps:", calcular_frete.__name__, "|", calcular_frete.__doc__)
print("Assinatura:", inspect.signature(calcular_frete))

# --------------------------- Testes --------------------------

# O comportamento é o mesmo nos dois casos
assert calcular_desconto(100, 10) == 90
assert calcular_frete(2, 10) == 7

# [2] Sem wraps: nome, docstring e assinatura viram os do envelope
assert calcular_desconto.__name__ == "envelope"
assert calcular_desconto.__doc__ is None
assert str(inspect.signature(calcular_desconto)) == "(*args, **kwargs)"

# [3] Com wraps: a identidade original é preservada
assert calcular_frete.__name__ == "calcular_frete"
assert calcular_frete.__doc__ == "Retorna o valor do frete."
assert str(inspect.signature(calcular_frete)) == "(peso_kg, distancia_km)"

# [3] wraps também guarda a função original em __wrapped__ (útil em testes)
original = calcular_frete.__wrapped__
assert original.__name__ == "calcular_frete" and original is not calcular_frete

# [1] Outros exemplos de introspecção
assert type(calcular_frete).__name__ == "function"
assert callable(calcular_frete)
assert hasattr(calcular_frete, "__doc__")

print("Todos os asserts passaram.")
