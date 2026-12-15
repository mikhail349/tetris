from src.domain.field import Field


class TestField:
    def test_field_size(self):
        expected_width = 10
        expected_height = 20

        field = Field()

        assert len(field.cells) == expected_height
        assert len(field.cells[0]) == expected_width
