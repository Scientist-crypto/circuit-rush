from rich.text import Text
from textual.app import App
from textual.widgets import Footer, Header, Static

from circuit_rush.board import DOWN, LEFT, RIGHT, UP, Board, step

LEVEL = [
    "........",
    ".S......",
    "...##...",
    "......B.",
    "........",
]


MOVES = {"up": UP, "down": DOWN, "left": LEFT, "right": RIGHT}
WIRE_SHAPES = " ╹╻┃╸┛┓┫╺┗┏┣━┻┳╋"


class CircuitRush(App):
    TITLE = "Circuit Rush"
    BINDINGS = [
        ("up", "move('up')", "Up"),
        ("down", "move('down')", "Down"),
        ("left", "move('left')", "Left"),
        ("right", "move('right')", "Right"),
        ("space", "toggle_wire", "Wire on/off"),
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
        self.drawing = False
        self.draw_board()

    def action_move(self, name):
        direction = MOVES[name]
        target = step(self.cursor, direction)
        if self.board.is_open(target):
            if self.drawing:
                self.board.add_wire(self.cursor, direction)
            self.cursor = target
            self.draw_board()

    def action_toggle_wire(self):
        self.drawing = not self.drawing
        self.draw_board()

    def draw_board(self):
        live = self.board.powered()
        picture = Text()
        for r in range(self.board.height):
            for c in range(self.board.width):
                cell = (r, c)
                symbol, colour = self.look(cell, live)
                if cell == self.cursor:
                    colour = "black on yellow" if self.drawing else "black on white"
                picture.append(symbol, colour)
                if self.board.has_wire(cell, RIGHT):
                    picture.append("━", self.wire_colour(cell, live))
                else:
                    picture.append(" ")
            picture.append("\n")
        self.query_one("#board", Static).update(picture)

    def wire_colour(self, cell, live):
        return "bright_yellow" if cell in live else "grey70"

    def wire_shape(self, cell):
        number = 0
        for value, direction in ((1, UP), (2, DOWN), (4, LEFT), (8, RIGHT)):
            if self.board.has_wire(cell, direction):
                number += value
        return WIRE_SHAPES[number]

    def look(self, cell, live):
        if cell in self.board.walls:
            return "█", "grey37"
        if cell == self.board.source:
            return "S", "bold cyan"
        if cell in self.board.bulbs:
            return ("●", "bold yellow") if cell in live else ("○", "bold red")
        shape = self.wire_shape(cell)
        if shape == " ":
            return "·", "grey42"
        return shape, self.wire_colour(cell, live)


def main():
    CircuitRush().run()


if __name__ == "__main__":
    main()
