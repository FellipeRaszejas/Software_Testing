saldo = 500
saque = 100

status = "Sucesso" if (saldo >= saque and saque > 0) else "Falha"

print(f"Status da operação: {status}")