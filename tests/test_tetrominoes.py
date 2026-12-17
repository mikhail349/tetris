import pytest

from src.domain.tetrominoes import (
    get_left_boundaries,
    get_lower_boundaries,
    get_right_boundaries,
    rotate_cw,
)


class TestRotateCW:
    def test_rotate_cw(self):
        matrix = [
            [True, True, True, True],
            [None, None, None, None],
            [None, None, None, None],
            [None, None, None, None],
        ]

        rotated_matrix = rotate_cw(matrix)

        assert rotated_matrix == [
            [None, None, None, True],
            [None, None, None, True],
            [None, None, None, True],
            [None, None, None, True],
        ]


class TestGetBoundaries:
    @pytest.mark.parametrize(
        ('matrix', 'lower_boundaries'),
        [
            (
                [
                    [None, None, None, None],
                    [None, None, None, None],
                    [None, None, None, None],
                    [True, True, True, True],
                ],
                [(3, 0), (3, 1), (3, 2), (3, 3)],
            ),
            (
                [
                    [None, None, None, True],
                    [None, None, None, True],
                    [None, None, None, True],
                    [None, None, None, True],
                ],
                [(3, 3)],
            ),
            (
                [
                    [None, None, None],
                    [True, True, None],
                    [None, True, True],
                ],
                [(1, 0), (2, 1), (2, 2)],
            ),
        ],
    )
    def test_get_lower_boundaries(self, matrix, lower_boundaries):
        result = get_lower_boundaries(matrix)
        assert set(result) == set(lower_boundaries)

    @pytest.mark.parametrize(
        ('matrix', 'left_boundaries'),
        [
            (
                [
                    [None, None, None, None],
                    [None, None, None, None],
                    [None, None, None, None],
                    [True, True, True, True],
                ],
                [(3, 0)],
            ),
            (
                [
                    [None, None, None, True],
                    [None, None, None, True],
                    [None, None, None, True],
                    [None, None, None, True],
                ],
                [(0, 3), (1, 3), (2, 3), (3, 3)],
            ),
            (
                [
                    [None, None, None],
                    [True, True, None],
                    [None, True, True],
                ],
                [(1, 0), (2, 1)],
            ),
        ],
    )
    def test_get_left_boundaries(self, matrix, left_boundaries):
        result = get_left_boundaries(matrix)
        assert set(result) == set(left_boundaries)

    @pytest.mark.parametrize(
        ('matrix', 'right_boundaries'),
        [
            (
                [
                    [None, None, None, None],
                    [None, None, None, None],
                    [None, None, None, None],
                    [True, True, True, True],
                ],
                [(3, 3)],
            ),
            (
                [
                    [None, None, None, True],
                    [None, None, None, True],
                    [None, None, None, True],
                    [None, None, None, True],
                ],
                [(0, 3), (1, 3), (2, 3), (3, 3)],
            ),
            (
                [
                    [None, None, None],
                    [True, True, None],
                    [None, True, True],
                ],
                [(1, 1), (2, 2)],
            ),
        ],
    )
    def test_get_right_boundaries(self, matrix, right_boundaries):
        result = get_right_boundaries(matrix)
        assert set(result) == set(right_boundaries)
