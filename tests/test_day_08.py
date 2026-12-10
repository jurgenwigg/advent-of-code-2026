from advent_of_code_2026 import day_08
from pytest import mark, param

TEST_SEED = 'abcde'
TEST_PASS_POS = 60
TEST_PASS_LEN = 8
EXPECTED_PASS = "dceacbed"
EXPECTED_PASS_2 = "edebcaac"

def test_solve_first_part():
    assert day_08.solve_first_part(TEST_SEED, TEST_PASS_POS, TEST_PASS_LEN) == EXPECTED_PASS

def test_solve_second_part():
    assert day_08.solve_password(TEST_SEED, 100000000000000+TEST_PASS_POS, TEST_PASS_LEN) == EXPECTED_PASS_2
