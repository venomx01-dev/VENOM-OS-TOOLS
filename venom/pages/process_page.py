import customtkinter as ctk
from tkinter import messagebox
import psutil


from venom.core.logging_utils import log_event
from venom.theme import COLORS




class ProcessPage(ctk.CTkFrame):


    def __init__(self, master):


        super().__init__(master, fg_color="transparent")


        ctk.CTkLabel(
            self,
            text="Process Manager",
            font=ctk.CTkFont(size=27, weight="bold")
        ).pack(anchor="w", pady=10)


        ctk.CTkLabel(
            self,
            text="Inspect local running processes",
            text_color=COLORS["muted"]
        ).pack(anchor="w")


        bar = ctk.CTkFrame(self, fg_color="transparent")
        bar.pack(fill="x", pady=8)


        self.search = ctk.CTkEntry(
            bar,
            placeholder_text="Filter process name or PID"
        )


        self.search.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(0, 8)
        )


        ctk.CTkButton(
            bar,
            text="Refresh",
            command=self.refresh,
            fg_color=COLORS["accent"]
        ).pack(side="left")


        ctk.CTkButton(
            bar,
            text="Terminate selected",
            command=self.terminate
        ).pack(side="left", padx=8)


        self.output = ctk.CTkTextbox(
            self,
            fg_color=COLORS["surface"]
        )


        self.output.pack(fill="both", expand=True, pady=8)


        self.selected_pid = None
        self.output.bind("<Button-1>", self.select_row)


        self.refresh()


    def refresh(self):


        query = self.search.get().strip().lower()
        self.rows = []


        for proc in psutil.process_iter(
            ["pid", "name", "cpu_percent", "memory_percent"]
        ):


            try:
                info = proc.info


                line = (
                    f"{info['pid']:>7}  "
                    f"{str(info.get('name') or '')[:25]:25} "
                    f"CPU {info.get('cpu_percent') or 0:5.1f}% "
                    f"RAM {info.get('memory_percent') or 0:5.1f}%"
                )


                if not query or query in line.lower():
                    self.rows.append((info["pid"], line))


            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue


        self.output.delete("1.0", "end")


        self.output.insert(
            "end",
            "Click a process row to select it.\n"
            "PID     PROCESS                   CPU       RAM\n"
            + "-" * 65 + "\n"
        )


        for _, line in self.rows[:500]:
            self.output.insert("end", line + "\n")


        self.selected_pid = None


    def select_row(self, event):


        line = int(
            self.output.index(
                f"@{event.x},{event.y}"
            ).split(".")[0]
        ) - 3


        if 0 <= line < min(len(self.rows), 500):
            self.selected_pid = self.rows[line][0]


    def terminate(self):


        if self.selected_pid is None:
            messagebox.showinfo(
                "Select process",
                "Click a process row first."
            )
            return


        if self.selected_pid == psutil.Process().pid:
            messagebox.showwarning(
                "Protected",
                "VENOM OS TOOLS cannot terminate itself."
            )
            return


        if not messagebox.askyesno(
            "Confirm",
            f"Terminate PID {self.selected_pid}? "
            "Unsaved work may be lost."
        ):
            return


        try:
            psutil.Process(self.selected_pid).terminate()


            log_event(
                f"Termination requested for PID {self.selected_pid}"
            )


            self.refresh()


        except (psutil.NoSuchProcess, psutil.AccessDenied) as exc:
            messagebox.showerror(
                "Could not terminate",
                str(exc)
            )
