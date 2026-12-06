from advent_of_code_2026 import day_04
from pytest import mark, param

TEST_CONTAINERS = [
param(["rgbrgbrgbr"],"rgb",3),
param(["?rv"],'vr',2),
param(["o??v???y"],'ovyvoovy',5),
param(["??bg?v??"],"bvbgbvbg",4),
param(["??b?????"],"b",1),
param(["???"],"r",1)
]


@mark.parametrize("test_container,instructions,expected_no_of_instr",TEST_CONTAINERS)
def test_solve_first_part(test_container,instructions,expected_no_of_instr):
    assert day_04.solve_first_part(test_container) == expected_no_of_instr

# @mark.parametrize("test_map,expected_squares",_ROTATED_MAPS)
# def test_solve_second_part(test_map, expected_squares):
#     assert day_03.solve_second_part(test_map) == expected_squares

