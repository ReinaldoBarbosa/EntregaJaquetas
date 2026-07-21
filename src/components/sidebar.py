import customtkinter as ctk

from src.views.dashboard_view import DashboardView
from src.views.colaboradores_view import ColaboradoresView
from src.views.filiais_view import FiliaisView
from src.views.relatorios_view import RelatoriosView
from src.views.configuracoes_view import ConfiguracoesView


class Sidebar(ctk.CTkFrame):

    def __init__(self, master, on_change_view, on_change_theme):
        super().__init__(master, width=240, corner_radius=0)

        self.on_change_view = on_change_view
        self.on_change_theme = on_change_theme

        self.grid(row=0, column=0, sticky="ns")

        self.create_widgets()

    def create_widgets(self):

        titulo = ctk.CTkLabel(
            self,
            text="📦 Jaquetas",
            font=("Segoe UI", 22, "bold")
        )

        titulo.pack(pady=(30, 40))

        botoes = [
            ("🏠 Dashboard", DashboardView),
            ("👥 Colaboradores", ColaboradoresView),
            ("🚚 Filiais", FiliaisView),
            ("📄 Relatórios", RelatoriosView),
            ("⚙ Configurações", ConfiguracoesView),
        ]

        for texto, tela in botoes:

            ctk.CTkButton(
                self,
                text=texto,
                height=42,
                command=lambda t=tela: self.on_change_view(t)
            ).pack(fill="x", padx=15, pady=8)

        ctk.CTkLabel(
            self,
            text="Tema",
            font=("Segoe UI", 14, "bold")
        ).pack(pady=(20, 5))

        self.theme_menu = ctk.CTkOptionMenu(
            self,
            values=["System", "Light", "Dark"],
            command=self.on_change_theme
        )

        self.theme_menu.set("System")

        self.theme_menu.pack(
            fill="x",
            padx=15,
            pady=(0, 20)
        )