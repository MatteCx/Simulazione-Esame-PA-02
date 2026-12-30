import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def populate_dd_genre(self):
        # TODO: Popolare self._view.ddGenre con i generi ordinati per nome
        pass

    def handle_create_graph(self, e):
        # TODO
        pass

    def handle_analyze_component(self, e):
        # TODO
        pass

    def handle_create_playlist(self, e):
        # TODO
        pass
