from enum import StrEnum


class Tetromino(StrEnum):
    I = 'straight line'
    O = 'square'
    T = 'T-shape'
    S = 'skewed right'
    Z = 'skewed left'
    J = 'L-shape facing left'
    L = 'L-shape facing right'
