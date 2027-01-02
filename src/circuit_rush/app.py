from rich.text import Text
from textual.app import App
from textual.widgets import Footer, Header, Static

from circuit_rush.boards  import DOWN, LEFT, RIGHT, UP, Board, step

LEVEL = [
    "........",
    ".S......",
    "...##...",
    "......B.",
    "........",
]


MOVES = {"up": UP, "down": DOWN, "left": LEFT, "right": RIGHT}


class CircuitRush(App):
    TITLE = "Circuit Rush"
    BINDINGS = [
        ("up", "move('up')", "Up"),
        ("down", "move('down')", "Down"),
        ("left", "move('left')", "Left"),
        ("right", "move('right')", "Right"),
        ("q", "quit", "Quit"),
    ]

    def compose(self):
        yield Header()
        yield Static("Light every bulb before time runs out!")
        yield Static(id="board")
        yield Footer()

    def on_mount(self):
        self.board = Board(LEVEL)
        self.cursor = self.board.source
        self.draw_board()

    def action_move(self, name):
        target = step(self.cursor, MOVES[name])
        if self.board.is_open(target):
            self.cursor = target
            self.draw_board()

    def draw_board(self):
        picture = Text()
        for r in range(self.board.height):
            for c in range(self.board.width):
                symbol, colour = self.look((r, c))
                if (r, c) == self.cursor:
                    colour = "black on white"
                picture.append(symbol, colour)
                picture.append(" ")
            picture.append("\n")
        self.query_one("#board", Static).update(picture)

    def look(self, cell):
        if cell in self.board.walls:
            return "█", "grey37"
        if cell == self.board.source:
            return "S", "bold cyan"
        if cell in self.board.bulbs:
            return "○", "bold red"
        return "·", "grey42"


def main():
    CircuitRush().run()


if __name__ == "__main__":
    main()