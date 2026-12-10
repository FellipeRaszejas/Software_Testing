import textwrap

nome = "fellipe"

# =====================================================================
# 1. ASPAS TRIPLAS: quebras de linha ficam guardadas como \n
# =====================================================================
texto = """Primeira linha
Segunda linha"""
print("1a)", repr(texto))

# Texto em uma única linha física continua sendo uma única linha
mensagem = f"""Olá meu nome é {nome}, estou aprendendo Python"""
print("1b)", repr(mensagem))
print(mensagem)
print()


# =====================================================================
# 2. F-STRING COM MÚLTIPLAS LINHAS: MENU
# =====================================================================
print(f"""
============================MENU=======================

Olá, {nome}! Escolha uma opção:

1 - Depositar
2 - Sacar
0 - Sair

========================================================
""")


# =====================================================================
# 3. INDENTAÇÃO DENTRO DE FUNÇÕES: com e sem textwrap.dedent()
# =====================================================================
def mostrar_menu_sem_dedent():
    texto_menu = f"""
    Olá, {nome}!
    1 - Depositar
    """
    return texto_menu


def mostrar_menu_com_dedent():
    texto_menu = f"""
    Olá, {nome}!
    1 - Depositar
    """
    return textwrap.dedent(texto_menu)


print("3a) sem dedent:", repr(mostrar_menu_sem_dedent()))
print("3b) com dedent:", repr(mostrar_menu_com_dedent()))
print()


# =====================================================================
# 4. CHAVES LITERAIS: {{ e }} imprimem { e }
# =====================================================================
print(f"""4) Campo: {{nome}} | valor: {nome}""")
print()


# =====================================================================
# 5. COMPARAÇÃO EXATA EM TESTE: um espaço a mais faz a falha
# =====================================================================
esperado = f"""Olá, {nome}!
1 - Depositar
"""
obtido = f"Olá, {nome}!\n1 - Depositar \n"  # espaço extra após 'Depositar'

print("5) esperado:", repr(esperado))
print("5) obtido:  ", repr(obtido))
print("5) iguais?", esperado == obtido)