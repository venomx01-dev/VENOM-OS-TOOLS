import customtkinter as ctk
from venom.theme import VERSION, COLORS

class SettingsPage(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="transparent")
        ctk.CTkLabel(self, text="Settings & About", font=ctk.CTkFont(size=27, weight="bold")).pack(anchor="w", pady=10)
        panel = ctk.CTkFrame(self, fg_color=COLORS["surface"], corner_radius=12)
        panel.pack(fill="x", pady=12)
        ctk.CTkLabel(panel, text=f"VENOM OS TOOLS v{VERSION}", font=ctk.CTkFont(size=20, weight="bold"),
                     text_color=COLORS["accent"]).pack(anchor="w", padx=18, pady=(18, 6))
        ctk.CTkLabel(panel, text="A modular Linux utility suite for local administration and defensive diagnostics.",
                     wraplength=650, justify="left").pack(anchor="w", padx=18, pady=(0, 18))
        ctk.CTkLabel(self, text="Theme: Black / Red\nPlatform: Linux\nLicense: MIT",
                     justify="left", text_color=COLORS["muted"]).pack(anchor="w", pady=8)
