contatos = {
    "felipe@gmail.com": {"nome": "Felipe", "telefone": "1234-5678"},
    "nicolle@gmail.com": {"nome": "Nicolle", "telefone": "1234-5678"},
    "maria@gmail.com": {"nome": "Maria", "telefone": "9876-5432"},
    "joao@gmail.com": {"nome": "João", "telefone": "5678-1234"}
}


contatos["chave"]

contatos.get("chave") #None
contatos.get("chave", {}) #{}
contatos.get("guilherme@gmail.com", {"nome": "Guilherme", "telefone": "0000-0000"}) #{"nome": "Guilherme", "telefone": "0000-0000"}