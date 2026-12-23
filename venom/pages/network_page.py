import threading
import customtkinter as ctk
from venom.core.network import local_addresses, dns_lookup, ping_host
from venom.core.logging_utils import log_event
from venom.theme import COLORS

class NetworkPage(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="transparent")
        ctk.CTkLabel(self, text="Network Diagnostics", font=ctk.CTkFont(size=27, weight="bold")).pack(anchor="w", pady=10)
        ctk.CTkLabel(self, text="Use only on networks and hosts you own or are authorized to test.",
                     text_color=COLORS["muted"]).pack(anchor="w", pady=(0, 12))
        self.host = ctk.CTkEntry(self, placeholder_text="Hostname or IP address", width=360)
        self.host.pack(anchor="w", pady=6)
        row = ctk.CTkFrame(self, fg_color="transparent")
        row.pack(anchor="w", pady=6)
        ctk.CTkButton(row, text="Ping", command=self.run_ping, fg_color=COLORS["accent"]).pack(side="left", padx=(0, 8))
        ctk.CTkButton(row, text="DNS lookup", command=self.run_dns).pack(side="left", padx=8)
        ctk.CTkButton(row, text="Local IPs", command=self.show_ips).pack(side="left", padx=8)
        self.output = ctk.CTkTextbox(self, fg_color=COLORS["surface"])
        self.output.pack(fill="both", expand=True, pady=12)

    def write(self, value):
        self.output.delete("1.0", "end")
        self.output.insert("end", value)

    def run_ping(self):
        host = self.host.get()
        self.write("Running ping…")
        def work():
            try:
                result = ping_host(host)
                self.after(0, lambda: self.write(result))
                log_event(f"Ping diagnostic run for {host}")
            except Exception as exc:
                self.after(0, lambda: self.write(f"Error: {exc}"))
        threading.Thread(target=work, daemon=True).start()

    def run_dns(self):
        try:
            result = dns_lookup(self.host.get())
            self.write("\n".join(result))
            log_event("DNS lookup completed")
        except Exception as exc:
            self.write(f"Error: {exc}")

    def show_ips(self):
        self.write("\n".join(local_addresses()))
