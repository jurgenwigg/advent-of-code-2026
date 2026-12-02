from advent_of_code_2026 import day_02
from pytest import mark

TEST_PROGRAMS_1:list[str]=[
    "obbvb",
    "roygbv",
    "vbgyor",
    "vvvvvv"]
EXPECTED_RESULTS_1:list[int]=[
    16,
    11,
    30,
    35
]

TEST_PROGRAMS_2:list[str]=[
    "rybryb",
    "vrvbvg",
    "groovyyoyo",
    "roygbvroygbvroygbv",
]
EXPECTED_RESULTS_2:list[int]=[
    32,
    33,
    55,
    103,
]

@mark.parametrize('test_program,expected',zip(TEST_PROGRAMS_1,EXPECTED_RESULTS_1))
def test_solve_first_part(test_program, expected):
    assert day_02.solve_first_part(test_program) == expected

@mark.parametrize('test_program,expected',zip(TEST_PROGRAMS_2,EXPECTED_RESULTS_2))
def test_solve_second_part(test_program, expected):
    assert day_02.solve_second_part(test_program) == expected
