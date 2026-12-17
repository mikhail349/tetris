from dataclasses import dataclass
from typing import Literal

from .tetrominoes import (
    Tetromino,
    TetrominoGeometry,
    TetrominoType,
    build_tetrominoes_geometry,
    generate_bag,
    pop_tetromino,
)

WIDTH = 10
HEIGHT = 20


@dataclass
class OverFieldTetromino:
    tetromino: Tetromino
    field_position: list[int]  # use list to update in-place


class Field:
    def __init__(self) -> None:
        self.cells: list[list[TetrominoType | None]] = [
            [None] * WIDTH for _ in range(HEIGHT)
        ]
        self.tetrominoes_geometry = build_tetrominoes_geometry()
        self.bag = generate_bag()
        self._initialize_falling_tetromino()

    def fall_one_row(self) -> None:
        self.falling_tetromino.field_position[1] -= 1

        if self.falling_tetromino.field_position[1] == 0:
            tetromino_geometry = self.get_tetromino_geometry(
                self.falling_tetromino.tetromino
            )
            tetromino_height = len(tetromino_geometry.matrix)

            for row_ix in reversed(range(tetromino_height)):
                reversed_row_ix = tetromino_height - 1 - row_ix
                cell_row_ix = self.falling_tetromino.field_position[1] + reversed_row_ix

                for col_ix in range(len(tetromino_geometry.matrix[row_ix])):
                    cell_value = tetromino_geometry.matrix[row_ix][col_ix]
                    if cell_value is None:
                        continue

                    cell_col_ix = self.falling_tetromino.field_position[0] + col_ix
                    self.cells[cell_row_ix][cell_col_ix] = (
                        self.falling_tetromino.tetromino.type_
                    )

            self._initialize_falling_tetromino()

    def move_one_col(self, direction: Literal[-1, +1]) -> None:
        self.falling_tetromino.field_position[0] += direction

    def put_tetromino(self, tetromino: TetrominoType) -> None:
        pass

    def get_tetromino_geometry(self, tetromino: Tetromino) -> TetrominoGeometry:
        return self.tetrominoes_geometry[tetromino.type_][tetromino.rotation_ix]

    def _initialize_falling_tetromino(self) -> None:
        tetromino = pop_tetromino(self.bag)
        tetromino_geometry = self.get_tetromino_geometry(tetromino)

        row_ix = len(self.cells) + 1
        col_ix = len(self.cells[0]) // 2 - len(tetromino_geometry.matrix[0]) // 2

        self.falling_tetromino = OverFieldTetromino(
            tetromino=tetromino,
            field_position=[col_ix, row_ix],
        )
