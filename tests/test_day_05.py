from advent_of_code_2026 import day_05
from pytest import mark, param

TEST_INPUT = "[9] [*9] [/2] [1->9] [oct] [bksp]"
EXPECTED_SUM = 4268
EXPECTED_SUM_2 = 35332647

@mark.parametrize("test_input,expected_sum",[[TEST_INPUT, EXPECTED_SUM]])
def test_solve_first_part(test_input,expected_sum):
    assert day_05.solve_first_part(test_input) == expected_sum

@mark.parametrize("test_input,expected_sum",[[TEST_INPUT, EXPECTED_SUM_2]])
def test_solve_second_part(test_input,expected_sum):
    assert day_05.solve_second_part(test_input) == expected_sum
