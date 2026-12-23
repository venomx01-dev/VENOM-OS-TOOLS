import customtkinter as ctk
from tkinter import filedialog
from venom.core.security import sha256_file
from venom.core.logging_utils import log_event
from venom.theme import COLORS

class SecurityPage(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="transparent")
        ctk.CTkLabel(self, text="Security Utilities", font=ctk.CTkFont(size=27, weight="bold")).pack(anchor="w", pady=10)
        ctk.CTkLabel(self, text="Defensive file integrity tools", text_color=COLORS["muted"]).pack(anchor="w")
        ctk.CTkButton(self, text="Choose file and calculate SHA-256", command=self.hash_file,
                      fg_color=COLORS["accent"]).pack(anchor="w", pady=16)
        self.output = ctk.CTkTextbox(self, fg_color=COLORS["surface"], height=140)
        self.output.pack(fill="x", pady=8)

    def hash_file(self):
        path = filedialog.askopenfilename()
        if not path:
            return
        try:
            digest = sha256_file(path)
            self.output.delete("1.0", "end")
            self.output.insert("end", f"File: {path}\nSHA-256: {digest}")
            log_event("SHA-256 hash generated")
        except Exception as exc:
            self.output.insert("end", f"Error: {exc}")
