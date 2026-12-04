from advent_of_code_2026 import day_03
from pytest import mark, param

_SQUARE_MAPS=[
param(["#...#",".....",".....",".....","#...#"],1, id="one_suqare-corners"),
param([".#..#",".....",".....",".#..#","....."],1, id="one_square-smaller_corners"),
param([".....",".....",".##..",".##..","....."],1, id="one_square-min_square"),
param(["#.###",".##.#","##.##",".#.#.",".##.#"],1, id="one_square-hidden-square"),
param(["#..#",".##.",".##.","#..#"],2),
param(["#...#",".....","..#.#",".....","#.#.#"],2),
param(["#...#..",".......","..#...#",".......","#...#..",".......","..#...#"],2),
param([".##.. ",".##.# ","..... ","#.##. ","..##. "],2),
param(["#.#.#",".....","#.#.#",".....","#.#.#"],5),
param(["#####","#####","#####","#####","#####",],30),
]

_ROTATED_MAPS=[
param(["#######","#######","#######","#######","#######","#######","#######",],196),
]

@mark.parametrize("test_map,expected_squares",_SQUARE_MAPS)
def test_solve_first_part(test_map, expected_squares):
    assert day_03.solve_first_part(test_map) == expected_squares

@mark.parametrize("test_map,expected_squares",_ROTATED_MAPS)
def test_solve_second_part(test_map, expected_squares):
    assert day_03.solve_second_part(test_map) == expected_squares


