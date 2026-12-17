from textual import on
from textual.app import App, ComposeResult
from textual.containers import Container, Horizontal, Vertical
from textual.widgets import Button, Footer, Header, Input, Label, Select, Static

CATEGORY_UNITS: dict[str, list[tuple[str, str]]] = {
    "length": [
        ("Meter", "meter"),
        ("Km", "km"),
        ("Cm", "cm"),
        ("Miles", "miles"),
        ("Feet", "feet"),
        ("Inches", "inches"),
        ("Yards", "yards"),
    ],
    "weight": [
        ("Kg", "kg"),
        ("Gram", "gram"),
        ("Pound", "pound"),
        ("Oz", "oz"),
    ],
    "temperature": [
        ("Celsius", "celsius"),
        ("Fahrenheit", "fahrenheit"),
        ("Kelvin", "kelvin"),
    ],
    "storage": [
        ("KB", "kb"),
        ("MB", "mb"),
        ("GB", "gb"),
        ("TB", "tb"),
    ],
    "speed": [
        ("m/s", "m/s"),
        ("km/h", "km/h"),
        ("mph", "mph"),
        ("knots", "knots"),
    ],
    "area": [
        ("sq_m", "sq_m"),
        ("sq_km", "sq_km"),
        ("sq_ft", "sq_ft"),
        ("acres", "acres"),
        ("hectares", "hectares"),
    ],
    "volume": [
        ("ml", "ml"),
        ("liter", "liter"),
        ("gallon", "gallon"),
        ("cup", "cup"),
        ("fl_oz", "fl_oz"),
    ],
}


def is_valid_amount_input(raw: str, category: str) -> bool:
    if not raw:
        return False
    if category == "temperature":
        cleaned = raw.replace(".", "", 1).strip("-")
    else:
        cleaned = raw.replace(".", "", 1)
    if not cleaned.isdigit():
        return False
    try:
        float(raw)
        return True
    except ValueError:
        return False


def convert_length(from_unit: str, to_unit: str, amount: float) -> float:
    if from_unit == "cm":
        meters = amount / 100.0
    elif from_unit == "meter":
        meters = amount
    elif from_unit == "km":
        meters = amount * 1000.0
    elif from_unit == "miles":
        meters = amount * 1609.344
    elif from_unit == "feet":
        meters = amount * 0.3048
    elif from_unit == "inches":
        meters = amount * 0.0254
    elif from_unit == "yards":
        meters = amount * 0.9144
    else:
        raise ValueError("Unknow Unit")

    if to_unit == "cm":
        output = meters * 100.0
    elif to_unit == "meter":
        output = meters
    elif to_unit == "km":
        output = meters / 1000.0
    elif to_unit == "miles":
        output = meters / 1609.344
    elif to_unit == "feet":
        output = meters / 0.3048
    elif to_unit == "inches":
        output = meters / 0.0254
    elif to_unit == "yards":
        output = meters / 0.9144
    else:
        raise ValueError("Unknow Unit")

    return round(output, 2)


def convert_weight(from_unit: str, to_unit: str, amount: float) -> float:
    if from_unit == "gram":
        grams = amount
    elif from_unit == "kg":
        grams = amount * 1000.0
    elif from_unit == "pound":
        grams = amount * 453.59237
    elif from_unit == "oz":
        grams = amount * 28.349523125
    else:
        raise ValueError("Unknow Unit")

    if to_unit == "gram":
        output = grams
    elif to_unit == "kg":
        output = grams / 1000.0
    elif to_unit == "pound":
        output = grams / 453.59237
    elif to_unit == "oz":
        output = grams / 28.349523125
    else:
        raise ValueError("Unknow Unit")

    return round(output, 2)


def convert_temperature(from_unit: str, to_unit: str, amount: float) -> float:
    if from_unit == "celsius":
        c = amount
    elif from_unit == "fahrenheit":
        c = (amount - 32.0) * 5.0 / 9.0
    elif from_unit == "kelvin":
        c = amount - 273.15
    else:
        raise ValueError("Unknow Unit")

    if to_unit == "celsius":
        output = c
    elif to_unit == "fahrenheit":
        output = (c * 9.0 / 5.0) + 32.0
    elif to_unit == "kelvin":
        output = c + 273.15
    else:
        raise ValueError("Unknow Unit")

    return round(output, 2)


def convert_storage(from_unit: str, to_unit: str, amount: float) -> float:
    if from_unit == "kb":
        kilobytes = amount
    elif from_unit == "mb":
        kilobytes = amount * 1024.0
    elif from_unit == "gb":
        kilobytes = amount * 1024.0 * 1024.0
    elif from_unit == "tb":
        kilobytes = amount * 1024.0 * 1024.0 * 1024.0
    else:
        raise ValueError("Unknow Unit")

    if to_unit == "kb":
        output = kilobytes
    elif to_unit == "mb":
        output = kilobytes / 1024.0
    elif to_unit == "gb":
        output = kilobytes / (1024.0 * 1024.0)
    elif to_unit == "tb":
        output = kilobytes / (1024.0 * 1024.0 * 1024.0)
    else:
        raise ValueError("Unknow Unit")

    return round(output, 2)


def convert_speed(from_unit: str, to_unit: str, amount: float) -> float:
    if from_unit == "m/s":
        mps = amount
    elif from_unit == "km/h":
        mps = amount / 3.6
    elif from_unit == "mph":
        mps = amount * 0.44704
    elif from_unit == "knots":
        mps = amount * 0.5144444444444445
    else:
        raise ValueError("Unknow Unit")

    if to_unit == "m/s":
        output = mps
    elif to_unit == "km/h":
        output = mps * 3.6
    elif to_unit == "mph":
        output = mps / 0.44704
    elif to_unit == "knots":
        output = mps / 0.5144444444444445
    else:
        raise ValueError("Unknow Unit")

    return round(output, 2)


def convert_area(from_unit: str, to_unit: str, amount: float) -> float:
    if from_unit == "sq_m":
        sq_meters = amount
    elif from_unit == "sq_km":
        sq_meters = amount * 1_000_000.0
    elif from_unit == "sq_ft":
        sq_meters = amount * 0.09290304
    elif from_unit == "acres":
        sq_meters = amount * 4046.8564224
    elif from_unit == "hectares":
        sq_meters = amount * 10_000.0
    else:
        raise ValueError("Unknow Unit")

    if to_unit == "sq_m":
        output = sq_meters
    elif to_unit == "sq_km":
        output = sq_meters / 1_000_000.0
    elif to_unit == "sq_ft":
        output = sq_meters / 0.09290304
    elif to_unit == "acres":
        output = sq_meters / 4046.8564224
    elif to_unit == "hectares":
        output = sq_meters / 10_000.0
    else:
        raise ValueError("Unknow Unit")

    return round(output, 2)


def convert_volume(from_unit: str, to_unit: str, amount: float) -> float:
    if from_unit == "ml":
        milliliters = amount
    elif from_unit == "liter":
        milliliters = amount * 1000.0
    elif from_unit == "gallon":
        milliliters = amount * 3785.411784
    elif from_unit == "cup":
        milliliters = amount * 236.5882365
    elif from_unit == "fl_oz":
        milliliters = amount * 29.5735295625
    else:
        raise ValueError("Unknow Unit")

    if to_unit == "ml":
        output = milliliters
    elif to_unit == "liter":
        output = milliliters / 1000.0
    elif to_unit == "gallon":
        output = milliliters / 3785.411784
    elif to_unit == "cup":
        output = milliliters / 236.5882365
    elif to_unit == "fl_oz":
        output = milliliters / 29.5735295625
    else:
        raise ValueError("Unknow Unit")

    return round(output, 2)


def convert_amount(category: str, from_unit: str, to_unit: str, amount: float) -> float:
    if category == "length":
        return convert_length(from_unit, to_unit, amount)
    if category == "weight":
        return convert_weight(from_unit, to_unit, amount)
    if category == "temperature":
        return convert_temperature(from_unit, to_unit, amount)
    if category == "storage":
        return convert_storage(from_unit, to_unit, amount)
    if category == "speed":
        return convert_speed(from_unit, to_unit, amount)
    if category == "area":
        return convert_area(from_unit, to_unit, amount)
    if category == "volume":
        return convert_volume(from_unit, to_unit, amount)
    raise ValueError("Unknow Category")


class UnitConverterApp(App):
    TITLE = "Unit Converter"
    BINDINGS = [("q", "quit", "Quit")]

    CSS = """
    Screen {
        align: center middle;
        background: $surface;
    }

    #card {
        width: 74;
        max-width: 95%;
        height: auto;
        padding: 1 2;
        border: round $accent;
        background: $panel;
    }

    .field-label {
        margin-top: 1;
        text-style: bold;
    }

    #unit-row {
        height: auto;
        margin-top: 1;
    }

    #from-box, #to-box {
        width: 1fr;
        height: auto;
    }

    #from-box {
        margin-right: 1;
    }

    #button-row {
        height: auto;
        margin-top: 1;
    }

    #convert-btn {
        margin-right: 1;
    }

    #result-box {
        margin-top: 1;
        padding: 1 2;
        border: solid $success;
        background: $boost;
        min-height: 3;
    }

    #history-box {
        margin-top: 1;
        padding: 1 2;
        border: round $secondary;
        background: $surface;
        min-height: 4;
        max-height: 10;
        overflow-y: auto;
    }
    """

    def __init__(self) -> None:
        super().__init__()
        self.history: list[str] = []

    def compose(self) -> ComposeResult:
        yield Header(show_clock=True)
        with Container(id="card"):
            yield Label("Category", classes="field-label")
            yield Select[str](
                [
                    ("Length", "length"),
                    ("Weight", "weight"),
                    ("Temperature", "temperature"),
                    ("Storage", "storage"),
                    ("Speed", "speed"),
                    ("Area", "area"),
                    ("Volume", "volume"),
                ],
                value="length",
                allow_blank=False,
                id="category-select",
            )

            with Horizontal(id="unit-row"):
                with Vertical(id="from-box"):
                    yield Label("Convert FROM", classes="field-label")
                    yield Select[str](
                        CATEGORY_UNITS["length"],
                        value="meter",
                        allow_blank=False,
                        id="from-select",
                    )
                with Vertical(id="to-box"):
                    yield Label("Convert TO", classes="field-label")
                    yield Select[str](
                        CATEGORY_UNITS["length"],
                        value="cm",
                        allow_blank=False,
                        id="to-select",
                    )

            yield Label("Amount", classes="field-label")
            yield Input(placeholder="Enter a number (e.g. 10 or 2.5)", id="amount-input")

            with Horizontal(id="button-row"):
                yield Button("Convert", variant="primary", id="convert-btn")
                yield Button("Clear", id="clear-btn")

            yield Static("[RESULT]: Enter an amount and press Convert.", id="result-box")

            yield Label("Conversion History", classes="field-label")
            yield Static("No conversions recorded yet.", id="history-box")
        yield Footer()

    def refresh_history_display(self) -> None:
        history_box = self.query_one("#history-box", Static)
        if not self.history:
            history_box.update("No conversions recorded yet.")
            return
        lines = [f"{i + 1}. {entry}" for i, entry in enumerate(self.history)]
        history_box.update("\n".join(lines))

    def record_history(self, record: str) -> None:
        if not self.history or self.history[-1] != record:
            self.history.append(record)
            self.refresh_history_display()

    @on(Select.Changed, "#category-select")
    def handle_category_changed(self, event: Select.Changed) -> None:
        category = str(event.value)
        options = CATEGORY_UNITS[category]
        from_select = self.query_one("#from-select", Select)
        to_select = self.query_one("#to-select", Select)

        from_select.set_options(options)
        to_select.set_options(options)

        from_select.value = options[0][1]
        to_select.value = options[1][1] if len(options) > 1 else options[0][1]
        self.recalculate_if_valid(record=False)

    @on(Select.Changed, "#from-select")
    @on(Select.Changed, "#to-select")
    @on(Input.Changed, "#amount-input")
    def handle_live_update(self) -> None:
        self.recalculate_if_valid(record=False)

    @on(Button.Pressed, "#convert-btn")
    def handle_convert_pressed(self) -> None:
        self.calculate_and_display(show_empty_error=True, record=True)

    @on(Input.Submitted, "#amount-input")
    def handle_amount_submitted(self) -> None:
        self.calculate_and_display(show_empty_error=True, record=True)

    @on(Button.Pressed, "#clear-btn")
    def handle_clear_pressed(self) -> None:
        self.query_one("#amount-input", Input).value = ""
        self.query_one("#result-box", Static).update(
            "[RESULT]: Enter an amount and press Convert."
        )

    def recalculate_if_valid(self, record: bool = False) -> None:
        raw_amount = self.query_one("#amount-input", Input).value.strip()
        if not raw_amount:
            return
        self.calculate_and_display(show_empty_error=False, record=record)

    def calculate_and_display(self, show_empty_error: bool, record: bool = False) -> None:
        category = str(self.query_one("#category-select", Select).value)
        from_unit = str(self.query_one("#from-select", Select).value)
        to_unit = str(self.query_one("#to-select", Select).value)
        raw_amount = self.query_one("#amount-input", Input).value.strip()
        result_box = self.query_one("#result-box", Static)

        if not raw_amount:
            if show_empty_error:
                result_box.update("Amount cannot be empty. Enter a number.")
            return

        if not is_valid_amount_input(raw_amount, category):
            result_box.update("Invalid number. Try again.")
            return

        amount = float(raw_amount)
        if category != "temperature" and amount < 0:
            result_box.update("Amount cannot be negative for this category.")
            return

        result = convert_amount(category, from_unit, to_unit, amount)
        record_text = f"{amount} {from_unit} = {result} {to_unit}"
        result_box.update(f"[RESULT]: {record_text}")

        if record:
            self.record_history(record_text)


if __name__ == "__main__":
    UnitConverterApp().run()