import hashlib, hmac
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.core.clipboard import Clipboard
from kivy.core.window import Window

Window.clearcolor = (0.06, 0.09, 0.16, 1)

SECRET_SALT = b"SERVISAT_DZ_2026_ULTRA_SECURE_KEY_9981"

def generate_lifetime_code(mac_clean):
    mac_clean = mac_clean.strip().upper().replace(":", "").replace("-", "")
    if len(mac_clean) != 12:
        return None
    payload = f"{mac_clean}:LIFETIME_PRO".encode("utf-8")
    sig = hmac.new(SECRET_SALT, payload, hashlib.sha256).hexdigest()[:12].upper()
    return f"SRV-PRO-{sig}"

class KeyGenApp(App):
    def build(self):
        self.title = "SERVISAT KeyGen"
        root = BoxLayout(orientation="vertical", padding=24, spacing=14)

        root.add_widget(Label(
            text="SERVISAT PRO - LIFETIME KEYGEN",
            font_size="20sp", bold=True, color=(0.98, 0.75, 0.14, 1),
            size_hint_y=None, height=50
        ))

        root.add_widget(Label(
            text="Device MAC ID (12 chars):",
            font_size="15sp", color=(0.95, 0.96, 0.98, 1),
            size_hint_y=None, height=30, halign="left"
        ))

        row_in = BoxLayout(orientation="horizontal", spacing=8, size_hint_y=None, height=52)
        self.e_mac = TextInput(
            hint_text="A1B2C3D4E5F6", multiline=False, font_size="18sp",
            halign="center", padding_y=[14, 14]
        )
        btn_paste = Button(
            text="PASTE", size_hint_x=0.32, bold=True,
            background_normal="", background_color=(0.11, 0.31, 0.85, 1)
        )
        btn_paste.bind(on_press=self.do_paste)
        row_in.add_widget(self.e_mac)
        row_in.add_widget(btn_paste)
        root.add_widget(row_in)

        btn_gen = Button(
            text="GENERATE ACTIVATION CODE", size_hint_y=None, height=56,
            bold=True, font_size="16sp",
            background_normal="", background_color=(0.02, 0.47, 0.34, 1)
        )
        btn_gen.bind(on_press=self.do_gen)
        root.add_widget(btn_gen)

        root.add_widget(Label(
            text="Generated Activation Code:",
            font_size="15sp", color=(0.95, 0.96, 0.98, 1),
            size_hint_y=None, height=30
        ))

        row_out = BoxLayout(orientation="horizontal", spacing=8, size_hint_y=None, height=52)
        self.e_out = TextInput(
            readonly=True, multiline=False, font_size="18sp",
            halign="center", padding_y=[14, 14],
            background_color=(0.99, 0.98, 0.76, 1), foreground_color=(0.02, 0.37, 0.27, 1)
        )
        btn_copy = Button(
            text="COPY", size_hint_x=0.32, bold=True,
            background_normal="", background_color=(0.85, 0.47, 0.02, 1)
        )
        btn_copy.bind(on_press=self.do_copy)
        row_out.add_widget(self.e_out)
        row_out.add_widget(btn_copy)
        root.add_widget(row_out)

        self.lbl_status = Label(
            text="", font_size="15sp", bold=True,
            color=(0.20, 0.83, 0.60, 1), size_hint_y=None, height=40
        )
        root.add_widget(self.lbl_status)
        root.add_widget(Label())
        return root

    def do_paste(self, instance):
        txt = (Clipboard.paste() or "").strip()
        if txt:
            self.e_mac.text = txt
            self.lbl_status.color = (0.20, 0.83, 0.60, 1)
            self.lbl_status.text = "MAC pasted from clipboard"
        else:
            self.lbl_status.color = (0.97, 0.44, 0.44, 1)
            self.lbl_status.text = "Clipboard is empty!"

    def do_gen(self, instance):
        code = generate_lifetime_code(self.e_mac.text)
        if not code:
            self.lbl_status.color = (0.97, 0.44, 0.44, 1)
            self.lbl_status.text = "Invalid MAC ID (must be 12 chars)"
            return
        self.e_out.text = code
        Clipboard.copy(code)
        self.lbl_status.color = (0.20, 0.83, 0.60, 1)
        self.lbl_status.text = "Code generated & copied automatically!"

    def do_copy(self, instance):
        val = self.e_out.text.strip()
        if val:
            Clipboard.copy(val)
            self.lbl_status.color = (0.20, 0.83, 0.60, 1)
            self.lbl_status.text = "Code copied to clipboard!"

if __name__ == "__main__":
    KeyGenApp().run()
