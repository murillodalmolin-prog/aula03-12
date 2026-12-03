class Pessoa:
    def __init__(self,id,nome,idade):
        self.id=id
        self.nome=nome
        self.idade=idade

    def __str__(self):
        return f"ID{self.id},NOME:{self.nome}"

    def to_dict(self):
        return {"nome":self.nome,"idade":self.idade}


