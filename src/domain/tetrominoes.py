import random
from enum import StrEnum


class TetrominoType(StrEnum):
    I = 'straight line'
    O = 'square'
    T = 'T-shape'
    S = 'skewed right'
    Z = 'skewed left'
    J = 'L-shape facing left'
    L = 'L-shape facing right'


type Tetromino = list[list[TetrominoType | None]]


def generate_bag() -> list[Tetromino]:
    TT = TetrominoType

    bag: list[Tetromino] = [
        # straight line
        [
            [None, None, None, None],
            [None, None, None, None],
            [None, None, None, None],
            [TT.I, TT.I, TT.I, TT.I],
        ],
        # square
        [
            [TT.O, TT.O],
            [TT.O, TT.O],
        ],
        # T-shape
        [
            [None, None, None],
            [None, TT.T, None],
            [TT.T, TT.T, TT.T],
        ],
        # skewed right
        [
            [None, None, None],
            [None, TT.S, TT.S],
            [TT.S, TT.S, None],
        ],
        # skewed left
        [
            [None, None, None],
            [TT.Z, TT.Z, None],
            [None, TT.Z, TT.Z],
        ],
        # L-shape facing left
        [
            [None, None, TT.J],
            [None, None, TT.J],
            [None, TT.J, TT.J],
        ],
        # L-shape facing right
        [
            [TT.L, None, None],
            [TT.L, None, None],
            [TT.L, TT.L, None],
        ],
    ]

    random.shuffle(bag)
    return bag


def rotate_cw(tetromino: Tetromino) -> Tetromino:
    size = len(tetromino)
    return [[tetromino[size - 1 - i][j] for i in range(size)] for j in range(size)]


def pop_tetromino(bag: list[Tetromino]) -> Tetromino:
    return bag.pop(0)
