ILEGAIS = ["/", "*", "\\", ":", "?", "\"", "<", ">", "|"]

def validar_nome_pasta(nome):
    if nome.strip() == "":
        raise ValueError("Folder name cannot be empty")

    if len(nome) >= 255:
        raise ValueError("Folder name too long")

    if any(caracter in nome for caracter in ILEGAIS):
        raise ValueError("Folder name contains illegal characters")

    return nome