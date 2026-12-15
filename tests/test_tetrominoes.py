from src.domain.tetrominoes import TetrominoType as TT
from src.domain.tetrominoes import rotate_cw


class TestRotateCW:
    def test_rotate_cw_4x4(self):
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

    def test_rotate_cw_3x3(self):
        tetromino = [
            [None, None, None],
            [None, TT.T, None],
            [TT.T, TT.T, TT.T],
        ]

        rotated_tetromino = rotate_cw(tetromino)

        assert rotated_tetromino == [
            [TT.T, None, None],
            [TT.T, TT.T, None],
            [TT.T, None, None],
        ]
