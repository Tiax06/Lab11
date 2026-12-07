from dataclasses import dataclass

#creo la classe Stazione
@dataclass
class Stazione:
    id : int
    nome: str
    localita : str
    altitudine : int
    binari : int
    attiva : int

    def __eq__(self, other):
        return isinstance(other, Stazione) and self.id == other.id

    def __str__(self):
        return f"{self.id} - {self.nome})"

    def __repr__(self):
        return f"{self.id})"

    def __hash__(self):
        return hash(self.id)