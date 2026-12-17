import arcade

from src.domain.field import Field, OverFieldTetromino
from src.domain.tetrominoes import TetrominoType

TITLE = 'Tetris'
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
BACKGROUND_COLOR = arcade.color.TROLLEY_GREY
CELL_SIZE = 20
FREE_FALLING_INTERVAL = 0.8
SPEED_FALLING_INTERVAL = 0.04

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
        self.falling_timer = 0.0
        self.falling_interval = FREE_FALLING_INTERVAL

        self.world_camera = arcade.Camera2D(position=_get_camera_position(self.field))

    def on_draw(self) -> None:
        self.clear()
        self.world_camera.use()

        _draw_field(self.field)
        _draw_falling_tetromino(self.field, self.field.falling_tetromino)

    def on_update(self, dt: float) -> None:
        self.falling_timer += dt
        if self.falling_timer >= self.falling_interval:
            self.falling_timer = 0.0
            self.field.fall_one_row()

    def on_key_press(self, symbol: int, *args, **kwargs) -> None:
        if symbol == arcade.key.DOWN:
            self.falling_interval = SPEED_FALLING_INTERVAL

        if symbol == arcade.key.LEFT:
            self.field.move_one_col(direction=-1)
        elif symbol == arcade.key.RIGHT:
            self.field.move_one_col(direction=+1)

    def on_key_release(self, symbol: int, *args, **kwargs) -> None:
        if symbol == arcade.key.DOWN:
            self.falling_interval = FREE_FALLING_INTERVAL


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


def _draw_falling_tetromino(
    field: Field, falling_tetromino: OverFieldTetromino
) -> None:
    tetromino_geometry = field.get_tetromino_geometry(falling_tetromino.tetromino)
    tetromino_height = len(tetromino_geometry.matrix)

    for row_ix in reversed(range(tetromino_height)):
        reversed_row_ix = tetromino_height - 1 - row_ix
        cell_row_ix = falling_tetromino.field_position[1] + reversed_row_ix

        for col_ix in range(len(tetromino_geometry.matrix[row_ix])):
            cell_value = tetromino_geometry.matrix[row_ix][col_ix]
            if cell_value is None:
                continue

            cell_col_ix = falling_tetromino.field_position[0] + col_ix
            arcade.draw_lbwh_rectangle_filled(
                cell_col_ix * CELL_SIZE,
                cell_row_ix * CELL_SIZE,
                CELL_SIZE,
                CELL_SIZE,
                TETROMINO_TYPE_COLORS[falling_tetromino.tetromino.type_],
            )
