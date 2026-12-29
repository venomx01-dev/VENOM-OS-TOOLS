import threading

import customtkinter as ctk

from venom.core.logging_utils import log_event
from venom.core.network import dns_lookup, local_addresses, ping_host
from venom.theme import COLORS


class NetworkPage(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="transparent")
        self._destroyed = False
        ctk.CTkLabel(self, text="Network Diagnostics",
                     font=ctk.CTkFont(size=27, weight="bold")).pack(anchor="w", pady=10)
        ctk.CTkLabel(self, text="Use only on networks and hosts you own or are authorized to test.",
                     text_color=COLORS["muted"]).pack(anchor="w", pady=(0, 12))
        self.host = ctk.CTkEntry(self, placeholder_text="Hostname or IP address", width=360)
        self.host.pack(anchor="w", pady=6)
        row = ctk.CTkFrame(self, fg_color="transparent")
        row.pack(anchor="w", pady=6)
        ctk.CTkButton(row, text="Ping", command=self.run_ping,
                      fg_color=COLORS["accent"]).pack(side="left", padx=(0, 8))
        ctk.CTkButton(row, text="DNS lookup", command=self.run_dns).pack(side="left", padx=8)
        ctk.CTkButton(row, text="Local IPs", command=self.show_ips).pack(side="left", padx=8)
        self.output = ctk.CTkTextbox(self, fg_color=COLORS["surface"])
        self.output.pack(fill="both", expand=True, pady=12)

    def write(self, value):
        if self._destroyed or not self.winfo_exists():
            return
        self.output.delete("1.0", "end")
        self.output.insert("end", str(value))

    def run_task(self, task, description):
        self.write(f"{description}…")
        def work():
            try:
                result = task()
                message = result if isinstance(result, str) else "\n".join(result)
                log_event(f"{description} completed")
            except Exception as exc:
                message = f"Error: {exc}"
            if not self._destroyed:
                try:
                    self.after(0, lambda value=message: self.write(value))
                except RuntimeError:
                    pass
        threading.Thread(target=work, daemon=True).start()

    def run_ping(self):
        host = self.host.get()
        self.run_task(lambda: ping_host(host), f"Ping diagnostic for {host}")

    def run_dns(self):
        host = self.host.get()
        self.run_task(lambda: dns_lookup(host), f"DNS lookup for {host}")

    def show_ips(self):
        self.write("\n".join(local_addresses()))

    def destroy(self):
        self._destroyed = True
        super().destroy()
