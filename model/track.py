from dataclasses import dataclass


@dataclass
class Track:
    id: int
    name: str
    album_id: int
    milliseconds: int

    @property
    def duration_min(self) -> float:
        return self.milliseconds / 60000.0

    def __str__(self):
        return f"{self.name} (Album {self.album_id} - {self.duration_min:.2f} min)"

    # TODO: Aggiungere i metodi necessari per usare Track come nodo di un grafo NetworkX

    def __repr__(self):
        return self.__str__()

    def __hash__(self):
        return hash(self.id)

    def __eq__(self, other:object):
        if not isinstance(other, Track):
            return False
        return self.id == other.id

    def duration(self):
        return round(self.milliseconds / 60000.0, 2)

