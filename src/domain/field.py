from .tetrominoes import Tetromino

WIDTH = 10
HEIGHT = 20


class Field:
    def __init__(self) -> None:
        self.cells: list[list[Tetromino | None]] = [
            [None] * WIDTH for _ in range(HEIGHT)
        ]

    def put_tetromino(self, tetromino: Tetromino) -> None:
        pass
