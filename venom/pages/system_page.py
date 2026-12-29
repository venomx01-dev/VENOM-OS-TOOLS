import json
from datetime import datetime, timezone
from tkinter import filedialog, messagebox

import customtkinter as ctk

from venom.core.system_info import system_snapshot
from venom.theme import COLORS


class SystemPage(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="transparent")
        ctk.CTkLabel(self, text="System Monitor",
                     font=ctk.CTkFont(size=27, weight="bold")).pack(anchor="w", pady=10)
        self.output = ctk.CTkTextbox(self, fg_color=COLORS["surface"])
        self.output.pack(fill="both", expand=True, pady=12)
        actions = ctk.CTkFrame(self, fg_color="transparent")
        actions.pack(anchor="w")
        ctk.CTkButton(actions, text="Refresh system information",
                      command=self.refresh, fg_color=COLORS["accent"]).pack(side="left", padx=(0, 8))
        ctk.CTkButton(actions, text="Export JSON report",
                      command=self.export_report).pack(side="left")
        self.refresh()

    def refresh(self):
        try:
            self.data = system_snapshot()
            self.output.delete("1.0", "end")
            for key, value in self.data.items():
                self.output.insert("end", f"{key.replace('_', ' ').title():18} {value}\n")
        except Exception as exc:
            messagebox.showerror("System monitor error", str(exc))

    def export_report(self):
        path = filedialog.asksaveasfilename(
            title="Save system diagnostic report",
            defaultextension=".json",
            filetypes=[("JSON report", "*.json")],
            initialfile="venom-system-report.json",
        )
        if not path:
            return
        report = {
            "application": "VENOM OS TOOLS",
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "system": system_snapshot(),
        }
        try:
            with open(path, "w", encoding="utf-8") as stream:
                json.dump(report, stream, indent=2)
            messagebox.showinfo("Report exported", f"Saved report to:\n{path}")
        except OSError as exc:
            messagebox.showerror("Export failed", str(exc))
