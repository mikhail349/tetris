from dataclasses import dataclass
from typing import Literal

from .tetrominoes import Tetromino, TetrominoType, generate_bag, pop_tetromino

WIDTH = 10
HEIGHT = 20


@dataclass
class FallingTetromino:
    tetromino: Tetromino
    field_position: list[int]  # use list to update in-place


class Field:
    def __init__(self) -> None:
        self.cells: list[list[TetrominoType | None]] = [
            [None] * WIDTH for _ in range(HEIGHT)
        ]
        self.bag = generate_bag()
        self.falling_tetromino = self._initialize_falling_tetromino()

    def _initialize_falling_tetromino(self) -> FallingTetromino:
        tetromino = pop_tetromino(self.bag)
        row_ix = len(self.cells) + 1
        col_ix = len(self.cells[0]) // 2 - len(tetromino[0]) // 2

        return FallingTetromino(tetromino=tetromino, field_position=[col_ix, row_ix])

    def fall_one_row(self) -> None:
        self.falling_tetromino.field_position[1] -= 1

        if self.falling_tetromino.field_position[1] == 0:
            tetromino_height = len(self.falling_tetromino.tetromino)

            for row_ix in reversed(range(tetromino_height)):
                reversed_row_ix = tetromino_height - 1 - row_ix
                cell_row_ix = self.falling_tetromino.field_position[1] + reversed_row_ix

                for col_ix in range(len(self.falling_tetromino.tetromino[row_ix])):
                    tetromino_type = self.falling_tetromino.tetromino[row_ix][col_ix]
                    if tetromino_type is None:
                        continue

                    cell_col_ix = self.falling_tetromino.field_position[0] + col_ix
                    self.cells[cell_row_ix][cell_col_ix] = tetromino_type

            self.falling_tetromino = self._initialize_falling_tetromino()

    def move_one_col(self, direction: Literal[-1, +1]) -> None:
        self.falling_tetromino.field_position[0] += direction

    def put_tetromino(self, tetromino: TetrominoType) -> None:
        pass
