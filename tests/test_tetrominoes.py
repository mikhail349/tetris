from src.domain.tetrominoes import TetrominoType as TT
from src.domain.tetrominoes import rotate_cw


class TestRotateCW:
    def test_rotate_cw(self):
        tetromino = [
            [TT.I, TT.I, TT.I, TT.I],
            [None, None, None, None],
            [None, None, None, None],
            [None, None, None, None],
        ]

        rotated_tetromino = rotate_cw(tetromino)

        assert rotated_tetromino == [
            [None, None, None, TT.I],
            [None, None, None, TT.I],
            [None, None, None, TT.I],
            [None, None, None, TT.I],
        ]
