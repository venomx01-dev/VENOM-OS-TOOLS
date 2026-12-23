import customtkinter as ctk
from venom.core.security import encode_base64, decode_base64, new_uuid
from venom.theme import COLORS

class DeveloperPage(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="transparent")
        ctk.CTkLabel(self, text="Developer Utilities", font=ctk.CTkFont(size=27, weight="bold")).pack(anchor="w", pady=10)
        self.input = ctk.CTkTextbox(self, height=120, fg_color=COLORS["surface"])
        self.input.pack(fill="x", pady=8)
        row = ctk.CTkFrame(self, fg_color="transparent")
        row.pack(anchor="w", pady=6)
        ctk.CTkButton(row, text="Base64 Encode", command=self.encode, fg_color=COLORS["accent"]).pack(side="left", padx=4)
        ctk.CTkButton(row, text="Base64 Decode", command=self.decode).pack(side="left", padx=4)
        ctk.CTkButton(row, text="Generate UUID", command=self.uuid).pack(side="left", padx=4)
        self.output = ctk.CTkTextbox(self, height=120, fg_color=COLORS["surface"])
        self.output.pack(fill="x", pady=8)

    def show(self, value):
        self.output.delete("1.0", "end")
        self.output.insert("end", value)

    def encode(self):
        self.show(encode_base64(self.input.get("1.0", "end-1c")))

    def decode(self):
        try:
            self.show(decode_base64(self.input.get("1.0", "end-1c")))
        except Exception as exc:
            self.show(f"Invalid Base64: {exc}")

    def uuid(self):
        self.show(new_uuid())
