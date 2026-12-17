import random
from dataclasses import dataclass
from enum import StrEnum
from typing import Literal


class TetrominoType(StrEnum):
    I = 'straight line'
    O = 'square'
    T = 'T-shape'
    S = 'skewed right'
    Z = 'skewed left'
    J = 'L-shape facing left'
    L = 'L-shape facing right'


@dataclass
class Tetromino:
    type_: TetrominoType
    rotation_ix: Literal[0, 1, 2, 3] = 0


type TetrominoMatrix = list[list[Literal[True, None]]]


@dataclass
class TetrominoGeometry:
    matrix: TetrominoMatrix
    right_boundaries: list[tuple[int, int]]
    lower_boundaries: list[tuple[int, int]]
    left_boundaries: list[tuple[int, int]]


def build_tetrominoes_geometry() -> dict[TetrominoType, list[TetrominoGeometry]]:
    types_base_matrix: dict[TetrominoType, TetrominoMatrix] = {
        TetrominoType.I: [
            [None, None, None, None],
            [None, None, None, None],
            [None, None, None, None],
            [True, True, True, True],
        ],
        TetrominoType.O: [
            [True, True],
            [True, True],
        ],
        TetrominoType.T: [
            [None, None, None],
            [None, True, None],
            [True, True, True],
        ],
        TetrominoType.S: [
            [None, None, None],
            [None, True, True],
            [True, True, None],
        ],
        TetrominoType.Z: [
            [None, None, None],
            [True, True, None],
            [None, True, True],
        ],
        TetrominoType.J: [
            [None, None, True],
            [None, None, True],
            [None, True, True],
        ],
        TetrominoType.L: [
            [True, None, None],
            [True, None, None],
            [True, True, None],
        ],
    }

    tetrominoes_geometry: dict[TetrominoType, list[TetrominoGeometry]] = {}
    for type_, matrix in types_base_matrix.items():
        tetrominoes_geometry[type_] = []

        for _ in range(4):
            tetromino_geometry = TetrominoGeometry(
                matrix=matrix,
                right_boundaries=get_right_boundaries(matrix),
                lower_boundaries=get_lower_boundaries(matrix),
                left_boundaries=get_left_boundaries(matrix),
            )
            tetrominoes_geometry[type_].append(tetromino_geometry)
            matrix = rotate_cw(matrix)

    return tetrominoes_geometry


def generate_bag() -> list[Tetromino]:
    bag = [Tetromino(type_=type_) for type_ in list(TetrominoType)]
    random.shuffle(bag)
    return bag


def rotate_cw(matrix: TetrominoMatrix) -> TetrominoMatrix:
    size = len(matrix)
    return [[matrix[size - 1 - i][j] for i in range(size)] for j in range(size)]


def pop_tetromino(bag: list[Tetromino]) -> Tetromino:
    return bag.pop(0)


def get_lower_boundaries(matrix: TetrominoMatrix) -> list[tuple[int, int]]:
    lower_boundaries = []
    tetromino_width = len(matrix[0])

    for col_ix in range(tetromino_width):
        for row_ix in reversed(range(len(matrix))):
            if matrix[row_ix][col_ix]:
                lower_boundaries.append((row_ix, col_ix))
                break

    return lower_boundaries


def get_left_boundaries(matrix: TetrominoMatrix) -> list[tuple[int, int]]:
    left_boundaries = []

    for row_ix in reversed(range(len(matrix))):
        for col_ix in range(len(matrix[row_ix])):
            if matrix[row_ix][col_ix]:
                left_boundaries.append((row_ix, col_ix))
                break

    return left_boundaries


def get_right_boundaries(matrix: TetrominoMatrix) -> list[tuple[int, int]]:
    right_boundaries = []

    for row_ix in reversed(range(len(matrix))):
        for col_ix in reversed(range(len(matrix[row_ix]))):
            if matrix[row_ix][col_ix]:
                right_boundaries.append((row_ix, col_ix))
                break

    return right_boundaries
