from circuit_rush.boards import DOWN, UP, LEFT, RIGHT, Board, step


def test_reads_the_level():
    board = Board(["S.#", "..B"])
    assert board.source == (0,0)
    assert board.bulbs == {(1,2)}
    assert board.walls == {(0,2)}


def test_wires_join_both_ways():
    board = Board(["S.B"])
    assert board.add_wire((0,0), RIGHT)
    assert board.has_wire((0, 0), RIGHT)
    assert board.has_wire((0, 1), LEFT)


def test_walls_and_edges_block_wire():
    board = Board(["S#B"])
    assert not board.add_wire((0, 0), RIGHT)
    assert not board.add_wire((0, 0), LEFT)
    assert not board.wires


def test_erase():
    board = Board(["S.B"])
    board.add_wire((0, 0), RIGHT)
    board.add_wire((0, 1), RIGHT)
    board.erase((0, 1))
    assert not board.wires
  