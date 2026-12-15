import arcade

from src.domain.field import Field
from src.domain.tetrominoes import TetrominoType

TITLE = 'Tetris'
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
BACKGROUND_COLOR = arcade.color.TROLLEY_GREY
CELL_SIZE = 20

TETROMINO_TYPE_COLORS = {
    TetrominoType.I: arcade.color.CYAN,
    TetrominoType.O: arcade.color.YELLOW,
    TetrominoType.T: arcade.color.PURPLE,
    TetrominoType.S: arcade.color.GREEN,
    TetrominoType.Z: arcade.color.RED,
    TetrominoType.J: arcade.color.BLUE,
    TetrominoType.L: arcade.color.ORANGE,
}
EMPTY_CELL_COLOR = arcade.color.ONYX


class Game(arcade.Window):
    def __init__(self) -> None:
        super().__init__(SCREEN_WIDTH, SCREEN_HEIGHT, TITLE)

        self.background_color = BACKGROUND_COLOR

        self.field = Field()
        self.world_camera = arcade.Camera2D(position=_get_camera_position(self.field))

    def on_draw(self) -> None:
        self.clear()
        self.world_camera.use()

        _draw_field(self.field)

    def on_update(self, dt: float) -> None:
        pass

    def on_key_press(self, symbol: int, *args, **kwargs) -> None:
        pass

    def on_key_release(self, symbol: int, *args, **kwargs) -> None:
        pass


def _get_camera_position(field: Field) -> tuple[float, float]:
    field_height = len(field.cells) * CELL_SIZE
    field_width = len(field.cells[0]) * CELL_SIZE
    return field_width / 2, field_height / 2


def _draw_field(field: Field) -> None:
    for row_ix in range(len(field.cells)):
        for col_ix in range(len(field.cells[row_ix])):
            tetromino_type = field.cells[row_ix][col_ix]
            cell_color = (
                TETROMINO_TYPE_COLORS[tetromino_type]
                if tetromino_type
                else EMPTY_CELL_COLOR
            )
            arcade.draw_lbwh_rectangle_filled(
                col_ix * CELL_SIZE,
                row_ix * CELL_SIZE,
                CELL_SIZE,
                CELL_SIZE,
                cell_color,
            )
