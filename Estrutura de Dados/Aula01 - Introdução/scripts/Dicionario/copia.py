contatos = {
    "felipe@gmail.com": {"nome": "Felipe", "telefone": "1234-5678"},
    "nicolle@gmail.com": {"nome": "Nicolle", "telefone": "1234-5678"},
    "maria@gmail.com": {"nome": "Maria", "telefone": "9876-5432"},
    "joao@gmail.com": {"nome": "João", "telefone": "5678-1234"}
}

#duas listas com as mesmas chaves e valores, porém não são vinculados, o que faço em uma não pega em outra
copia = contatos.copy()
copia["felipe@gmail.com"] = {"nome": "raszejas", "telefone": "9999-9999"}
contatos ["nicolle@gmail.com"] #{"nome": "Nicolle", "telefone": "1234-5678"}

copia["felipe@gmail.com"] #{"nome": "raszejas", "telefone": "9999-9999"}