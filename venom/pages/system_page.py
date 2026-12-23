import customtkinter as ctk
from venom.core.system_info import system_snapshot
from venom.theme import COLORS

class SystemPage(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="transparent")
        ctk.CTkLabel(self, text="System Monitor", font=ctk.CTkFont(size=27, weight="bold")).pack(anchor="w", pady=10)
        self.output = ctk.CTkTextbox(self, fg_color=COLORS["surface"])
        self.output.pack(fill="both", expand=True, pady=12)
        ctk.CTkButton(self, text="Refresh system information", command=self.refresh,
                      fg_color=COLORS["accent"]).pack(anchor="w")
        self.refresh()

    def refresh(self):
        d = system_snapshot()
        self.output.delete("1.0", "end")
        for key, value in d.items():
            self.output.insert("end", f"{key.replace('_', ' ').title():18} {value}\n")
