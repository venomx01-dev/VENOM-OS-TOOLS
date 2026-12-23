import customtkinter as ctk
from venom.theme import APP_NAME, VERSION, COLORS
from venom.pages.dashboard import DashboardPage
from venom.pages.system_page import SystemPage
from venom.pages.network_page import NetworkPage
from venom.pages.security_page import SecurityPage
from venom.pages.developer_page import DeveloperPage
from venom.pages.settings_page import SettingsPage
from venom.pages.process_page import ProcessPage

class VenomApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("dark-blue")
        self.title(f"{APP_NAME} | v{VERSION}")
        self.geometry("1120x720")
        self.minsize(900, 600)
        self.configure(fg_color=COLORS["background"])
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.sidebar = ctk.CTkFrame(self, width=220, corner_radius=0, fg_color=COLORS["surface"])
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_propagate(False)
        ctk.CTkLabel(self.sidebar, text="VENOM", font=ctk.CTkFont(size=29, weight="bold"),
                     text_color=COLORS["accent"]).pack(pady=(28, 0))
        ctk.CTkLabel(self.sidebar, text="OS TOOLS  •  ULTIMATE", text_color=COLORS["muted"],
                     font=ctk.CTkFont(size=10, weight="bold")).pack(pady=(0, 28))

        self.content = ctk.CTkFrame(self, corner_radius=0, fg_color=COLORS["background"])
        self.content.grid(row=0, column=1, sticky="nsew", padx=18, pady=18)
        self.pages = {
            "Dashboard": DashboardPage,
            "System Monitor": SystemPage,
            "Network Tools": NetworkPage,
            "Security Utilities": SecurityPage,
            "Developer Tools": DeveloperPage,
            "Settings": SettingsPage,
            "Process Manager": ProcessPage,
        }
        for name in self.pages:
            ctk.CTkButton(self.sidebar, text=name, anchor="w", height=42,
                          fg_color="transparent", hover_color=COLORS["surface_alt"],
                          text_color=COLORS["text"], command=lambda n=name: self.show_page(n)
                          ).pack(fill="x", padx=14, pady=4)
        ctk.CTkLabel(self.sidebar, text=f"VERSION {VERSION}", text_color=COLORS["muted"]
                     ).pack(side="bottom", pady=18)
        self.show_page("Dashboard")

    def show_page(self, name):
        for child in self.content.winfo_children():
            child.destroy()
        page = self.pages[name](self.content)
        page.pack(fill="both", expand=True)
