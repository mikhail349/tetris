import pytest

from src.domain.field import Field
from src.domain.tetrominoes import TetrominoType as TT


@pytest.fixture
def square_tetromino():
    return [
        [TT.O, TT.O],
        [TT.O, TT.O],
    ]


@pytest.fixture
def mocked_generate_bag(mocker, square_tetromino):
    return mocker.patch(
        'src.domain.field.generate_bag', return_value=[square_tetromino]
    )


@pytest.mark.usefixtures('mocked_generate_bag')
class TestField:
    def test_field_size(self):
        expected_width = 10
        expected_height = 20

        field = Field()

        assert len(field.cells) == expected_height
        assert len(field.cells[0]) == expected_width

    def test_initialize_falling_tetramino(self, square_tetromino):
        field = Field()
        assert field.falling_tetromino.tetromino == square_tetromino
        assert field.falling_tetromino.field_position == [4, 21]

    def test_fall_one_row(self):
        field = Field()
        field.fall_one_row()
        assert field.falling_tetromino.field_position == [4, 20]

    def test_move_one_col_left(self):
        field = Field()
        field.move_one_col(direction=-1)
        assert field.falling_tetromino.field_position == [3, 21]

    def test_move_one_col_right(self):
        field = Field()
        field.move_one_col(direction=+1)
        assert field.falling_tetromino.field_position == [5, 21]
