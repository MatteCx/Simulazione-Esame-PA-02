import flet as ft
from UI.alert import AlertManager


class View:
    def __init__(self, page: ft.Page):
        self._page = page
        self._page.title = "Programmazione Avanzata - Simulazione Esame 02 - iTunes"
        self._page.horizontal_alignment = "CENTER"
        self._page.theme_mode = ft.ThemeMode.LIGHT
        self._controller = None

        # Alert
        self.alert = AlertManager(page)

        # Controlli UI
        self.ddGenre = None
        self.txtMinDuration = None
        self.btnCreateGraph = None

        self.ddTrack = None
        self.btnAnalyze = None

        self.txtMaxDuration = None
        self.txtMaxPerAlbum = None
        self.btnCreatePlaylist = None

        self.txt_result = None

    def load_interface(self):
        self._title = ft.Text("Rete di Brani Musicali e Playlist Ottima", color="blue", size=24)
        self._page.controls.append(self._title)

        # Row 1: Selezione genere e costruzione grafo
        self.ddGenre = ft.Dropdown(label="Genere", width=260)
        self._controller.populate_dd_genre()

        self.txtMinDuration = ft.TextField(label="Durata Minima (secondi)", width=220)
        self.btnCreateGraph = ft.Button(
            content="Crea Grafo",
            on_click=self._controller.handle_create_graph
        )
        row1 = ft.Row(
            [self.ddGenre, self.txtMinDuration, self.btnCreateGraph],
            alignment=ft.MainAxisAlignment.CENTER
        )
        self._page.controls.append(row1)

        # Row 2: Analisi componente connessa e vicini
        self.ddTrack = ft.Dropdown(label="Brano", width=340, disabled=True)
        self.btnAnalyze = ft.Button(
            content="Analizza Componente",
            width=200,
            disabled=True,
            on_click=self._controller.handle_analyze_component
        )
        row2 = ft.Row(
            [self.ddTrack, self.btnAnalyze],
            alignment=ft.MainAxisAlignment.CENTER
        )
        self._page.controls.append(row2)

        # Row 3: Parte 2 - Ricerca ricorsiva playlist ottima
        self.txtMaxDuration = ft.TextField(label="Durata Max Playlist (minuti)", width=240, disabled=True)
        self.txtMaxPerAlbum = ft.TextField(label="Max Brani per Album (K_alb)", width=230, disabled=True)
        self.btnCreatePlaylist = ft.Button(
            content="Crea Playlist Ottima",
            width=200,
            disabled=True,
            on_click=self._controller.handle_create_playlist
        )
        row3 = ft.Row(
            [self.txtMaxDuration, self.txtMaxPerAlbum, self.btnCreatePlaylist],
            alignment=ft.MainAxisAlignment.CENTER
        )
        self._page.controls.append(row3)

        # Area risultati
        self.txt_result = ft.ListView(expand=1, spacing=10, padding=20, auto_scroll=True)
        self._page.controls.append(self.txt_result)
        self._page.update()

    @property
    def controller(self):
        return self._controller

    @controller.setter
    def controller(self, controller):
        self._controller = controller

    def set_controller(self, controller):
        self._controller = controller

    def show_alert(self, messaggio: str):
        self.alert.show_alert(messaggio)

    def update_page(self):
        self._page.update()
