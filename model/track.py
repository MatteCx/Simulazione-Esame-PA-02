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
