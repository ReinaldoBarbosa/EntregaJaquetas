import customtkinter as ctk

from src.components.sidebar import Sidebar
from src.views.dashboard_view import DashboardView

# Configuração inicial
ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")


class MainWindow(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Sistema de Entrega de Jaquetas")
        self.geometry("1400x800")
        self.minsize(1200, 700)

        # Grid principal
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Área principal
        self.main = ctk.CTkFrame(self)
        self.main.grid(row=0, column=1, sticky="nsew")

        # Sidebar
        self.sidebar = Sidebar(
            master=self,
            on_change_view=self.show_view,
            on_change_theme=self.change_theme
        )

        # Primeira tela
        self.show_view(DashboardView)

    def show_view(self, view_class):

        if hasattr(self, "current_view"):
            self.current_view.destroy()

        self.current_view = view_class(self.main)
        self.current_view.pack(fill="both", expand=True)

    def change_theme(self, mode):

        mode = mode.lower()

        ctk.set_appearance_mode(mode)