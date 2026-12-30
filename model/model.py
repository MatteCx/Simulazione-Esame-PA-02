import networkx as nx
from database.dao import DAO


class Model:
    def __init__(self):
        self._graph = nx.Graph()
        self._genres = DAO.get_all_genres()

    def get_genres(self):
        return self._genres

    def build_graph(self, genre_id: int, min_duration_sec: int):
        # TODO
        pass

    def get_component_analysis(self, track_id: int):
        # TODO
        pass

    def find_optimal_playlist(self, start_track_id: int, max_duration_min: float, max_per_album: int):
        # TODO
        pass
