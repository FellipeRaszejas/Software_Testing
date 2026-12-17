#tente fazer isso, se não der certo vá ao expect
try:
    nota = float(input("Digite a nota do aluno: "))
    print(f"Nota registrada: {nota}")

#Caso não tenha passado no teste, returne isso
#Se a conversão falha (digitou dez):
#"dez" → ② float("dez") lança ValueError
#  → o Python ABANDONA o try na hora (nunca mais roda) → procura um except de cima para baixo
except ValueError:
    print("Entrada inválida! Digite a nota usando números e pontos.")

#Retorne qualquer outro erro com:
except Exception as erro:
    print(f"ERRO INTERNO INESPERADO: {erro}")
