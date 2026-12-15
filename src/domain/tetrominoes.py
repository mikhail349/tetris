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
            [TT.I, TT.I, TT.I, TT.I],
            [None, None, None, None],
            [None, None, None, None],
            [None, None, None, None],
        ]
    ]

    random.shuffle(bag)
    return bag


def rotate_cw(tetromino: Tetromino) -> Tetromino:
    size = len(tetromino)
    return [[tetromino[size - 1 - i][j] for i in range(size)] for j in range(size)]
