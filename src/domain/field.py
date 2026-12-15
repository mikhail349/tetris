from .tetrominoes import TetrominoType

WIDTH = 10
HEIGHT = 20


class Field:
    def __init__(self) -> None:
        self.cells: list[list[TetrominoType | None]] = [
            [None] * WIDTH for _ in range(HEIGHT)
        ]

    def put_tetromino(self, tetromino: TetrominoType) -> None:
        pass
