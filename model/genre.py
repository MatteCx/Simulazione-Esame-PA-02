from dataclasses import dataclass


@dataclass
class Genre:
    id: int
    name: str

    def __str__(self):
        return self.name
