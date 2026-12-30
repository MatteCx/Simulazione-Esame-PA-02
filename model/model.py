import networkx as nx
from database.dao import DAO


class Model:
    def __init__(self):
        self._graph = nx.Graph()
        self._genres = DAO.get_all_genres()
        self._index = {}
        self._max_per_album = 0
        self._max_duration_ms = 0
        self.total_duration = 0
        self.optimum_playlist = []

    def get_genres(self):
        return self._genres

    def build_graph(self, genre_id: int, min_duration_sec: int):
        # TODO
        self._graph.clear()
        nodes = DAO.get_nodes(genre_id, min_duration_sec)
        for node in nodes:
            self._graph.add_node(node)
        self.index()
        edges = DAO.get_edges(genre_id, min_duration_sec)
        for edge in edges:
            self._graph.add_edge(self._index[edge['id1']], self._index[edge['id2']], weight=edge['weight'])
        n_nodes = self._graph.number_of_nodes()
        n_edges = self._graph.number_of_edges()
        n_con_comp = nx.number_connected_components(self._graph)
        dim_biggest_compon = max([len(el) for el in nx.connected_components(self._graph)])
        return n_nodes, n_edges, n_con_comp, dim_biggest_compon

    def index(self):
        for node in self._graph.nodes():
            self._index[node.id] = node

    def get_nodes(self):
        return [el for el in self._graph.nodes()] #shallow copy

    def get_component_analysis(self, track_id: int):
        # TODO
        conn_comp =nx.node_connected_component(self._graph, self._index[track_id])
        total_duration = 0
        for comp in conn_comp:
            total_duration += comp.duration()
        conn_component_dim = len(conn_comp)
        neighbors = self._graph.neighbors(self._index[track_id])
        return conn_component_dim, total_duration, [el for el in neighbors]

    def get_weight(self, t1, t2):
        if t1 == t2:
            return -1
        return round(self._graph[self._index[t1]][t2]['weight'], 2)

    def find_optimal_playlist(self, start_track_id: int, max_duration_min: float, max_per_album: int):
        # TODO
        start_track = self._index[start_track_id]
        insieme = list(nx.node_connected_component(self._graph, start_track) - {start_track})
        for el in insieme:
            print(el)
        self._max_duration_ms = max_duration_min * 60000
        self._max_per_album = max_per_album
        self.recursive(None, [start_track], insieme, max_duration_min, max_per_album)

    def recursive(self, point, ps, tot_set, cd):
        if not point:
            pass
        elif cd + point.milliseconds > self._max_per_album:
            if len(ps) > len(self.optimum_playlist) or (len(ps) == len(self.optimum_playlist) and cd > self.total_duration):
                self.optimum_playlist = ps
                self.total_duration = cd
            return
        for track in tot_set:
            if

