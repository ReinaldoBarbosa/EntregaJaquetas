import customtkinter as ctk
from src.components.stat_card import StatCard
from src.components.searchbar import SearchBar


class DashboardView(ctk.CTkFrame):

    def __init__(self, master):
        super().__init__(master)

        # Uma coluna que ocupa toda a largura
        self.grid_columnconfigure(0, weight=1)

        # A linha da tabela cresce quando a janela aumenta
        self.grid_rowconfigure(3, weight=1)

        self.create_widgets()

    def create_widgets(self):

        self.create_header()

        self.create_cards()

        self.create_search()

        self.create_table()

    def create_header(self):

        titulo = ctk.CTkLabel(
        self,
        text="Dashboard",
        font=("Segoe UI", 28, "bold")
        )

        titulo.grid(
            row=0,
            column=0,
            sticky="w",
            padx=30,
            pady=(20, 10)
        )

    def create_cards(self):
        cards_frame = ctk.CTkFrame(self)

        cards_frame.grid(
            row=1,
            column=0,
            sticky="ew",
            padx=30,
            pady=10
        )

        # Configura as colunas
        for i in range(4):
            cards_frame.grid_columnconfigure(i, weight=1)

        total_card = StatCard(
            cards_frame,
            title="Total",
            value="236",
            icon="📦"
        )

        total_card.grid(
            row=0,
            column=0,
            padx=10,
            sticky="ew"
        )

        entregue_card = StatCard(
            cards_frame,
            title="Entregues",
            value="0",
            icon="✅"
        )

        entregue_card.grid(
            row=0,
            column=1,
            padx=10,
            sticky="ew"
        )

        pendente_card = StatCard(
            cards_frame,
            title="Pendentes",
            value="236",
            icon="⏳"
        )

        pendente_card.grid(
            row=0,
            column=2,
            padx=10,
            sticky="ew"
        )

        filial_card = StatCard(
            cards_frame,
            title="Filiais",
            value="6",
            icon="🚚"
        )

        filial_card.grid(
            row=0,
            column=3,
            padx=10,
            sticky="ew"
        )

    def create_search(self):

        search = SearchBar(self)

        search.grid(
            row=2,
            column=0,
            sticky="ew",
            padx=30,
            pady=10
        )

    def create_table(self):
        pass