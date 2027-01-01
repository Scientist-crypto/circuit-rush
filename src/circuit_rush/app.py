from textual.app import App
from textual.widgets import Footer , Header, Static


class CircuitRushApp(App):
    TITLE = "Circuit Rush"
    BINDINGS = [("q", "quit", "Quit")]

    def compose (self):
        yield Header()
        yield Static("Light every bulb before time runs out!")
        yield Footer()


def main():
    CircuitRushApp().run()


if __name__ == "__main__":
    main()
            