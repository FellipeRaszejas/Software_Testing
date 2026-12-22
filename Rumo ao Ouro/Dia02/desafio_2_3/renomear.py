ILEGAIS = ["/", "*", "\\", ":", "?", "\"", "<", ">", "|", "@"]

def renomear_arquivo(novo_nome, existentes):
    """Devolve o nome final do arquivo dentro de uma pasta.
    existentes: lista com os nomes que já estão na pasta."""
    if not novo_nome or novo_nome.strip() == "":
        raise ValueError("File name cannot be empty")

    if any(c in novo_nome for c in ILEGAIS):
        raise ValueError("File name contains illegal characters")

    if novo_nome in existentes:
        partes = novo_nome.rsplit(".", 1)
        if len(partes) == 2:
            return f"{partes[0]} (1).{partes[1]}"
        return f"{novo_nome} (1)"

    return novo_nome
