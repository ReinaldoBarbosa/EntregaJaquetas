import customtkinter as ctk


class SearchBar(ctk.CTkFrame):

    def __init__(self, master):
        super().__init__(master)

        self.create_widgets()


    def create_widgets(self):

        self.grid_columnconfigure(0, weight=1)


        self.entry = ctk.CTkEntry(
            self,
            placeholder_text="Pesquisar colaborador, jaqueta ou filial...",
            height=40
        )

        self.entry.grid(
            row=0,
            column=0,
            sticky="ew",
            padx=(10,5),
            pady=10
        )


        self.button = ctk.CTkButton(
            self,
            text="🔍",
            width=50
        )

        self.button.grid(
            row=0,
            column=1,
            padx=(5,10),
            pady=10
        )