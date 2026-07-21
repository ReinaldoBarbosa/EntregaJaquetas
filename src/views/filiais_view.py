import customtkinter as ctk


class FiliaisView(ctk.CTkFrame):

    def __init__(self, master):
        super().__init__(master)

        titulo = ctk.CTkLabel(
            self,
            text="Filiais",
            font=("Segoe UI", 28, "bold")
        )

        titulo.pack(anchor="nw", padx=30, pady=30)