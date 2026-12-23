import time
import customtkinter as ctk
import psutil


from venom.core.system_info import system_snapshot
from venom.theme import COLORS




def human_rate(value):
    for unit in ("B/s", "KB/s", "MB/s", "GB/s"):
        if value < 1024 or unit == "GB/s":
            return f"{value:.1f} {unit}"
        value /= 1024




class DashboardPage(ctk.CTkFrame):


    def __init__(self, master):
        super().__init__(master, fg_color="transparent")


        ctk.CTkLabel(
            self,
            text="Command Center",
            font=ctk.CTkFont(size=29, weight="bold"),
            text_color=COLORS["text"]
        ).pack(anchor="w", pady=(8, 2))


        ctk.CTkLabel(
            self,
            text="LIVE SYSTEM PERFORMANCE / VENOM MONITOR",
            text_color=COLORS["muted"]
        ).pack(anchor="w", pady=(0, 18))


        cards = ctk.CTkFrame(self, fg_color="transparent")
        cards.pack(fill="x")


        self.values = {}


        for key, title in [
            ("cpu", "CPU LOAD"),
            ("ram", "MEMORY"),
            ("disk", "DISK USAGE")
        ]:
            card = ctk.CTkFrame(
                cards,
                fg_color=COLORS["surface"],
                corner_radius=12
            )


            card.pack(
                side="left",
                fill="both",
                expand=True,
                padx=(0, 10)
            )


            ctk.CTkLabel(
                card,
                text=title,
                text_color=COLORS["muted"]
            ).pack(anchor="w", padx=14, pady=(14, 4))


            label = ctk.CTkLabel(
                card,
                text="--%",
                font=ctk.CTkFont(size=27, weight="bold"),
                text_color=COLORS["accent"]
            )


            label.pack(anchor="w", padx=14, pady=(0, 14))
            self.values[key] = label


        net = ctk.CTkFrame(
            self,
            fg_color=COLORS["surface"],
            corner_radius=12
        )


        net.pack(fill="x", pady=14)


        ctk.CTkLabel(
            net,
            text="NETWORK THROUGHPUT",
            text_color=COLORS["muted"]
        ).pack(anchor="w", padx=16, pady=(12, 3))


        self.net_label = ctk.CTkLabel(
            net,
            text="↓ 0 B/s     ↑ 0 B/s",
            font=ctk.CTkFont(size=20, weight="bold")
        )


        self.net_label.pack(anchor="w", padx=16, pady=(0, 12))


        self.info = ctk.CTkTextbox(
            self,
            height=180,
            fg_color=COLORS["surface"],
            text_color=COLORS["text"]
        )


        self.info.pack(fill="both", expand=True)


        self.prev = psutil.net_io_counters()
        self.prev_time = time.monotonic()


        self.refresh()


    def refresh(self):


        data = system_snapshot()


        for key in self.values:
            self.values[key].configure(
                text=f"{data[key]:.1f}%"
            )


        now = time.monotonic()
        current = psutil.net_io_counters()


        elapsed = max(now - self.prev_time, 0.01)


        down = max(
            0,
            current.bytes_recv - self.prev.bytes_recv
        ) / elapsed


        up = max(
            0,
            current.bytes_sent - self.prev.bytes_sent
        ) / elapsed


        self.net_label.configure(
            text=f"↓ {human_rate(down)}     ↑ {human_rate(up)}"
        )


        self.prev = current
        self.prev_time = now


        self.info.delete("1.0", "end")


        self.info.insert(
            "end",
            f"HOSTNAME   {data['hostname']}\n"
            f"OS   {data['os']}\n"
            f"ARCHITECTURE   {data['machine']}\n"
            f"CPU   {data['cpu']:.1f}%\n"
            f"RAM   {data['ram']:.1f}%\n"
            f"DISK   {data['disk']:.1f}%\n"
        )


        self.after(2000, self.refresh)
