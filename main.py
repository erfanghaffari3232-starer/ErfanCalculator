from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button

class CalculatorApp(App):
    def build(self):
        self.title = "ماشین حساب - سازنده: عرفان غفاری"
        self.current = ""
        root = BoxLayout(orientation="vertical", padding=10, spacing=6)
        self.display = TextInput(text="0", readonly=True, multiline=False,
                                 font_size=32, halign="right", size_hint_y=.22)
        root.add_widget(self.display)
        grid = GridLayout(cols=4, spacing=5)
        for text in ["C","±","%","÷","7","8","9","×","4","5","6","-","1","2","3","+","0",".","="]:
            b = Button(text=text, font_size=24)
            b.bind(on_release=self.press)
            grid.add_widget(b)
        root.add_widget(grid)
        return root

    def press(self, button):
        value = button.text
        try:
            if value == "C":
                self.current = ""; self.display.text = "0"
            elif value == "=":
                if self.current:
                    expr = self.current.replace("×","*").replace("÷","/")
                    result = eval(expr, {"__builtins__": {}}, {})
                    self.current = str(result); self.display.text = self.current
            elif value == "±":
                if self.current:
                    self.current = self.current[1:] if self.current.startswith("-") else "-" + self.current
                    self.display.text = self.current
            elif value == "%":
                if self.current:
                    expr = self.current.replace("×","*").replace("÷","/")
                    result = eval(expr, {"__builtins__": {}}, {}) / 100
                    self.current = str(result); self.display.text = self.current
            else:
                self.current += value; self.display.text = self.current
        except Exception:
            self.current = ""; self.display.text = "خطا"

CalculatorApp().run()
