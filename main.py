from kivy.app import App
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput

# Set a clean, compact window size and light gray background
Window.size = (420, 320)
Window.clearcolor = (0.93, 0.93, 0.93, 1)


class SalesTaxApp(App):

    def build(self):
        self.title = 'Sales Tax Calculator'

        root = BoxLayout(orientation="vertical", padding=25, spacing=15)

        title = Label(
            text="Sales Tax Calculator",
            font_size = 28,
            bold = True,
            color = (0, 0, 0, 0.1),
            halign = "left",
            valign = "middle",
            size_hint_y = None,
            height = 45,
        )

        title.bind(size=title.setter("text_size"))
        root.add_widget(title)

        #Row 1: Price
        price_row = BoxLayout(orientation="horizontal", spacing=10, size_hint_y=None, height=36)
        price_label = Label(
            text="Price",
            color=(0, 0, 0, 1),
            font_size=16,
            size_hint_x = 0.35,
            halign="right",
            valign="middle",
        )
        price_label.bind(size=price_label.setter("text_size"))

        self.price_input = TextInput(
            text="45",
            multiline=False,
            font_size=16,
            halign="right",
            input_filter="float",
            size_hint_x=0.65,
        )
        price_row.add_widget(price_label)
        price_row.add_widget(self.price_input)
        root.add_widget(price_row)

        #Row 2: Tax Rate %

        tax_row = BoxLayout(orientation="horizontal", spacing=10, size_hint_y=None, height=36)
        tax_label = Label(
            text="Tax Rate %",
            color=(0, 0, 0, 1),
            font_size=16,
            size_hint_x=0.35,
            halign="right",
            valign="middle",
        )
        tax_label.bind(size=tax_label.setter("text_size"))

        self.tax_input = TextInput(
            text="20",
            multiline=False,
            font_size=16,
            input_filter="float",
            size_hint_x=0.25,
        )

        # Spacer to keep the tax box narrow
        spacer = Label(size_hint_x=0.4)

        tax_row.add_widget(tax_label)
        tax_row.add_widget(self.tax_input)
        tax_row.add_widget(spacer)
        root.add_widget(tax_row)

        # Row 3: Calculate Button
        btn_row = BoxLayout(orientation="horizontal", size_hint_y=None, height=38)
        btn_row.add_widget(Label(size_hint_x=0.35))
        calc_btn = Button(
            text="Calculate Tax",
            font_size = 15,
            size_hint_x = 0.45,
            background_normal = "",
            background_color = (1, 1, 1, 1),
            color = (0, 0, 0, 1),
        )
        calc_btn.bind(on_press=self.calculate_tax)
        btn_row.add_widget(calc_btn)
        btn_row.add_widget(Label(size_hint_x=0.2))
        root.add_widget(btn_row)

        # Row 4: Result Output
        self.result_label = Label(
            text="The total price with tax is: 0.00",
            font_size=16,
            color=(0, 0, 0, 1),
            halign="left",
            valign="middle",
            size_hint_y=None,
            height=40,
        )
        self.result_label.bind(size=self.result_label.setter("text_size"))
        root.add_widget(self.result_label)

        return root

    def calculate_tax(self, instance):
        try:
            price = float(self.price_input.text)
            tax_rate = float(self.tax_input.text)
            total = price + (price * (tax_rate/100))
            self.result_label.text = f"The total price with tax is : {total:.2f}"
        except ValueError:
            self.result_label.text = "Please enter valid numbers"

if __name__ == "__main__":
    SalesTaxApp().run()
