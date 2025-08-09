import customtkinter as ctk
import json
import os
import subprocess

SETTINGS_FILE = "settings.json"

class GameLauncher(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Game Launcher")
        self.geometry("400x360")
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("dark-blue")

        self.settings = self.load_settings()

        self.build_ui()

    def build_ui(self):
        ctk.CTkLabel(self, text="розмір екрану", 
                     font=ctk.CTkFont(size=16, weight="bold")).pack(pady=(10, 0))


        ctk.CTkLabel(self, text="Ширина",
                     font=ctk.CTkFont(size=16, weight="bold")).pack(pady=(15, 0))

        self.entry_width = ctk.CTkEntry(self, placeholder_text="Width")
        self.entry_width.insert(0, str(self.settings["width"]))
        self.entry_width.pack(pady=5)

        ctk.CTkLabel(self, text="Висота",
                     font=ctk.CTkFont(size=16, weight="bold")).pack(pady=(15, 0))

        self.entry_height = ctk.CTkEntry(self, placeholder_text="height")
        self.entry_height.insert(0, str(self.settings["height"]))
        self.entry_height.pack(pady=5)

        ctk.CTkLabel(self, text="Гучність",
                     font=ctk.CTkFont(size=16, weight="bold")).pack(pady=(5, 0))

        self.slider_volume = ctk.CTkSlider(self, from_=0, to=100)
        self.slider_volume.set(self.settings["volume"])
        self.slider_volume.pack(pady=10)

        ctk.CTkButton(
            self,text="Почати гру", command=self.start_game,
            width=200,height=40, font=ctk.CTkFont(size=16, weight="bold")
        ).pack(pady=(15, 10))
        
    def start_game(self):
        self.save_settings()
        subprocess.run(["python", "client.py"])

    def save_settings(self):
        settings = {
            "width": int(self.entry_width.get()),
            "height": int(self.entry_height.get()),
            "volume": int(self.slider_volume.get())
        }
        with open(SETTINGS_FILE, "w") as f:
            json.dump(settings, f, indent=4)
        self.destroy()

    def load_settings(self):
        if os.path.exists(SETTINGS_FILE):
            with open(SETTINGS_FILE, "r") as f:
                return json.load(f)
        return {"width": 800, "height": 600, "volume": 30}

app = GameLauncher()
app.mainloop()