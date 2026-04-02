class Cliente:
    def __init__(self, id, nome, email, senha):
        self.id = id
        self.nome = nome
        self.email = email
        self.senha = senha

    def login(self, email, senha):
        return self.email == email and self.senha == senha