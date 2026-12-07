from dataclasses import dataclass

#creo la classe Tratta
@dataclass
class Tratta:
    id : int
    id_stazione1: int
    id_stazione2 : int
    distanza : float
    tipo : str
    durata : float
    anno : int

    def __eq__(self, other):
        return isinstance(other, Tratta) and self.id == other.id

    def __str__(self):
        return f"{self.id} va da ({self.id_stazione1} a {self.id_stazione2})"

    def __repr__(self):
        return f" tratta: {self.id})"

    def __hash__(self):
        return hash(self.id)