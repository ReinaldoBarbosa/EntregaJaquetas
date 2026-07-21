import customtkinter as ctk


class ColaboradoresView(ctk.CTkFrame):

    def __init__(self, master):
        super().__init__(master)

        titulo = ctk.CTkLabel(
            self,
            text="Colaboradores",
            font=("Segoe UI", 28, "bold")
        )

        titulo.pack(anchor="nw", padx=30, pady=30)