import customtkinter as ctk, random, os
from tkinter import filedialog, messagebox

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class Gen1Randomiser(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Pokemon Virtual Console Randomiser")
        self.geometry("600x500")

        self.rom_path = None
        self.rom_data = None

        self.create_ui()

    def create_ui(self):
        ctk.CTkLabel(
            self,
            text="Red/Blue",
            font=("Arial", 22)
        ).pack(pady=20)

        ctk.CTkButton(
            self,
            text="Select ROM (.gb)",
            command=self.select_rom
        ).pack(pady=10)

        self.rom_label = ctk.CTkLabel(self, text="No ROM Selected")
        self.rom_label.pack(pady=5)

        self.starter_var = ctk.BooleanVar()
        ctk.CTkCheckBox(
            self,
            text="Randomise Starters",
            variable=self.starter_var
        ).pack(pady=5)

        self.seed_entry = ctk.CTkEntry(
            self,
            placeholder_text="Seed (optional)"
        )
        self.seed_entry.pack(pady=10)

        ctk.CTkButton(
            self,
            text="Generate Randomised ROM",
            command=self.generate
        ).pack(pady=20)

        self.status = ctk.CTkLabel(self, text="")
        self.status.pack(pady=10)

    def select_rom(self):
        path = filedialog.askopenfilename(
            filetypes=[("Game Boy ROM", "*.gb")]
        )

        if not path:
            return

        with open(path, "rb") as f:
            rom = bytearray(f.read())

        if not self.verify_red_blue(rom):
            messagebox.showerror("Error", "Not Pokémon Red/Blue.")
            return

        self.rom_path = path
        self.rom_data = rom

        self.rom_label.configure(text=os.path.basename(path))
        self.status.configure(text="ROM Loaded")

    def verify_red_blue(self, rom):
        title = rom[0x134:0x144].decode(errors="ignore").upper()
        return "RED" in title or "BLUE" in title

    def generate(self):
        if not self.rom_data:
            messagebox.showerror("Error", "Please select RED/BLUE ROM first.")
            return

        rom = bytearray(self.rom_data)

        seed_input = self.seed_entry.get()
        seed = int(seed_input) if seed_input else random.randint(0, 999999)
        random.seed(seed)

        if self.starter_var.get():
            self.randomise_starters(rom)

        output = self.create_output_filename(seed)

        with open(output, "wb") as f:
            f.write(rom)

        self.status.configure(text=f"Seed: {seed}")
        messagebox.showinfo("Success", f"Randomised ROM created.\nSeed: {seed}")

    def randomise_starters(self, rom):
        STARTER_1_OFFSET = 0x01D11F
        STARTER_2_OFFSET = 0x01D130
        STARTER_3_OFFSET = 0x01D10E

        rom[STARTER_1_OFFSET] = random.randint(1, 151)
        rom[STARTER_2_OFFSET] = random.randint(1, 151)
        rom[STARTER_3_OFFSET] = random.randint(1, 151)

        print(rom[STARTER_1_OFFSET])
        print(rom[STARTER_2_OFFSET])
        print(rom[STARTER_3_OFFSET])

    def create_output_filename(self, seed):
        base = os.path.splitext(self.rom_path)[0]
        return f"{base}_r_{seed}.gb"

if __name__ == "__main__":
    app = Gen1Randomiser()
    app.mainloop()
