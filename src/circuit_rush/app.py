from rich.text import Text
from textual.app import App
from textual.widgets import Footer , Header, Static

from circuit_rush.boards import Board

LEVEL = [
    "........",
    ".S......",
    "...##...",
    "......B.",
    "........",
]


class CircuitRush(App):
    TITLE = "Circuit Rush"
    BINDINGS = [("q", "quit", "Quit")]

    def compose(self):
        yield Header()
        yield Static("Light every bulb before time runs out!")
        yield Static(id="board")
        yield Footer()

    def on_mount(self):
        self.board = Board(LEVEL)
        self.draw_board()

    def draw_board(self):
        picture = Text()
        for r in range(self.board.height):
            for c in range(self.board.width):
              symbol, colour = self.look((r, c))
              picture.append(symbol + " ", colour)
            picture.append("\n")
        self.query_one("#board", Static).update(picture)

    def look(self, cell):
        if cell in self.board.walls:
            return "\u2588", "grey50"
        if cell == self.board.source:
            return "S", "bold cyan"
        if cell in self.board.bulbs:
            return "○", "bold red"
        return ".", "grey70"


def main():
    CircuitRush().run()


if __name__ == "__main__":
    main()