import arcade

TITLE = 'Tetris'
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
BACKGROUND_COLOR = arcade.color.TROLLEY_GREY


class Game(arcade.Window):
    def __init__(self) -> None:
        super().__init__(SCREEN_WIDTH, SCREEN_HEIGHT, title=TITLE)

        self.background_color = BACKGROUND_COLOR
        self.world_camera = arcade.Camera2D(position=(0, 0))

    def on_draw(self) -> None:
        self.clear()
        self.world_camera.use()

    def on_update(self, dt: float) -> None:
        pass

    def on_key_press(self, symbol: int, *args, **kwargs) -> None:
        pass

    def on_key_release(self, symbol: int, *args, **kwargs) -> None:
        pass
