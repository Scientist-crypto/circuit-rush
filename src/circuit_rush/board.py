UP = (-1, 0)
DOWN = (1, 0)
LEFT = (0, -1)
RIGHT = (0, 1)


def step(cell, direction):
    return cell[0] + direction[0], cell[1] + direction[1]


class Board:
    def __init__(self, rows):
        self.height = len(rows)
        self.width = len(rows[0])
        self.walls = set()
        self.bulbs = set()
        self.source = None
        self.wires = set()

        for r, row in enumerate(rows):
            for c, symbol in enumerate(row):
                if symbol == "#":
                    self.walls.add((r, c))
                elif symbol == "B":
                    self.bulbs.add((r, c))
                elif symbol == "S":
                    self.source = (r, c)

    def is_open(self, cell):
        r, c = cell
        inside = 0 <= r < self.height and 0 <= c < self.width
        return inside and cell not in self.walls

    def has_wire(self, cell, direction):
        return frozenset((cell, step(cell, direction))) in self.wires

    def add_wire(self, cell, direction):
        target = step(cell, direction)
        if not self.is_open(cell) or not self.is_open(target):
            return False
        self.wires.add(frozenset((cell, target)))
        return True

    def erase(self, cell):
        self.wires = {wire for wire in self.wires if cell not in wire}

    def powered(self):
        found = {self.source}
        to_check = [self.source]
        while to_check:
            cell = to_check.pop()
            for direction in (UP, DOWN, LEFT, RIGHT):
                neighbour = step(cell, direction)
                if self.has_wire(cell, direction) and neighbour not in found:
                    found.add(neighbour)
                    to_check.append(neighbour)
        return found

    def lit_bulbs(self):
        return self.bulbs & self.powered()

    def is_solved(self):
        return self.lit_bulbs() == self.bulbs 