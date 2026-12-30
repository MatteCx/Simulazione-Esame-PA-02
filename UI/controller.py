import flet as ft
from networkx.classes import neighbors

from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def populate_dd_genre(self):
        # TODO: Popolare self._view.ddGenre con i generi ordinati per nome
        self._view.ddGenre.options.clear()
        generi = self._model.get_genres()
        for genere in generi:
            self._view.ddGenre.options.append(ft.DropdownOption(key=genere.id, text=str(genere)))

    def handle_create_graph(self, e):
        # TODO
        genere = self._view.ddGenre.value #key = id
        if not self._view.txtMinDuration:
            self._view.show_alert("Inserire un valore valido")
            return
        try:
            durata_min_ms = int(self._view.txtMinDuration.value) * 1000
            if durata_min_ms < 0:
                self._view.show_alert("Inserire un valore valido")
                return
        except ValueError:
            self._view.show_alert("Inserire un valore valido")
            return
        n_nodes, n_edges, n_con_comp, dim_biggest_compon = self._model.build_graph(genere, durata_min_ms)
        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(
            ft.Text(f"{n_nodes} nodi, {n_edges} archi, {n_con_comp} componenti connesse, dimensione componente più grande = {dim_biggest_compon}."))
        self._view.ddTrack.disabled = False
        self._view.btnAnalyze.disabled = False
        self._view.txtMaxDuration.disabled = False
        self._view.txtMaxPerAlbum.disabled = False
        self._view.btnCreatePlaylist.disabled = False
        self.popola_dd()

    def popola_dd(self):
        self._view.ddTrack.options.clear()
        for brano in self._model.get_nodes():
            self._view.ddTrack.options.append(ft.DropdownOption(key=brano.id, text=str(brano)))

    def handle_analyze_component(self, e):
        # TODO
        brano = int(self._view.ddTrack.value)
        if not brano:
            self._view.show_alert("Scegliere prima un brano")
            return
        conn_component_dim, total_duration, neighbors = self._model.get_component_analysis(brano)
        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(ft.Text(f"Dimensione componente connessa: {conn_component_dim} brani | Durata totale componente: {total_duration} min"))
        self._view.txt_result.controls.append(ft.Text(f"Vicini diretti: {len(neighbors)}; primi 5 in ordine"))
        neighbors = sorted(neighbors, key=lambda e : (self._model.get_weight(brano, e), e.name))[:5]
        for neighbor in neighbors:
            self._view.txt_result.controls.append(ft.Text(f" -> {neighbor} — Δ durata: {self._model.get_weight(brano, neighbor)} s"))

    def handle_create_playlist(self, e):
        # TODO
        pass
