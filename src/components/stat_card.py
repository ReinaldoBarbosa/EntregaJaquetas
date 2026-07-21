import customtkinter as ctk


class StatCard(ctk.CTkFrame):

    def __init__(self, master, title, value, icon):

        super().__init__(
            master,
            corner_radius=15,
            height=120
        )

        self.grid_propagate(False)

        icon_label = ctk.CTkLabel(
            self,
            text=icon,
            font=("Segoe UI Emoji", 26)
        )

        icon_label.pack(anchor="nw", padx=15, pady=(12,0))

        value_label = ctk.CTkLabel(
            self,
            text=value,
            font=("Segoe UI",28,"bold")
        )

        value_label.pack(anchor="w", padx=15)

        title_label = ctk.CTkLabel(
            self,
            text=title,
            font=("Segoe UI",13)
        )

        title_label.pack(anchor="w", padx=15)