# Bug: arquivo do tamanho exato do espaço livre é recusado

**Função:** `cabe_na_cota` (`cota.py`)

**Regra da docstring:** o arquivo cabe se for **menor ou igual** ao espaço livre (`total - usado`).

## O que eu esperava

Com `usado_mb=260` e `total_mb=300`, o espaço livre é `40`. Um arquivo de `40` MB tem exatamente o tamanho do espaço livre, então **deveria caber**:

```python
cabe_na_cota(260, 300, 40)  # esperado: True
```

## O que aconteceu

A função devolveu `False`. Saída do pytest:

```text
test_cota.py::test_arquivo_do_tamanho_exato_do_livre_cabe FAILED
E       assert False is True
E        +  where False = cabe_na_cota(260, 300, 40)
```

O mesmo acontece com a cota cheia e um arquivo vazio, em que livre e arquivo são `0`:

```text
test_cota.py::test_arquivo_vazio_cabe_mesmo_com_a_cota_cheia FAILED
E       assert False is True
E        +  where False = cabe_na_cota(300, 300, 0)
```

Os casos longe do limite passam: 10 MB cabe, 41 MB não cabe.

## Linha suspeita

```python
return arquivo_mb < livre    # linha 4 do cota.py
```

O código usa `<` (menor), mas a regra pede `<=` (menor ou igual). Com `<`, quando o arquivo tem o tamanho exato do espaço livre, a comparação dá `False`. As duas falhas são exatamente os casos em que `arquivo_mb == livre`.

## Como reproduzir

```bash
python -m pytest -v test_cota.py
```

Resultado: `2 failed, 3 passed`.

O código **não** foi corrigido, como pede o desafio.
