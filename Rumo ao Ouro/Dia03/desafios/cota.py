def cabe_na_cota(usado_mb, total_mb, arquivo_mb):
    """Regra: o arquivo cabe se for MENOR OU IGUAL ao espaço livre (total - usado)."""
    livre = total_mb - usado_mb
    return arquivo_mb < livre
