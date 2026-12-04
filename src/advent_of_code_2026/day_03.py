import math
from pathlib import Path


def solve_first_part(task_input):
    grid_height = len(task_input)
    grid_width = len(task_input[0])
    found_positions = 0

    for dimension in range(1, min(grid_width, grid_height)):
        for top_row in range(grid_height - dimension):
            for left_column in range(grid_width - dimension):
                bottom_row = top_row + dimension
                right_column = left_column + dimension

                corners_are_filled = (
                    task_input[top_row][left_column] == "#"
                    and task_input[top_row][right_column] == "#"
                    and task_input[bottom_row][left_column] == "#"
                    and task_input[bottom_row][right_column] == "#"
                )
                if corners_are_filled:
                    found_positions += 1

    return found_positions



def solve_second_part(task_input):
    """Liczy kwadraty o dowolnej orientacji, których wszystkie cztery rogi są na '#'."""
    marked_points = set()
    for row_index, line in enumerate(task_input):
        for column_index, character in enumerate(line):
            if character == "#":
                marked_points.add((row_index, column_index))

    squares_counted_per_side = 0
    for start_row, start_column in marked_points:
        for end_row, end_column in marked_points:
            if (start_row, start_column) == (end_row, end_column):
                continue

            side_row_change = end_row - start_row
            side_column_change = end_column - start_column

            # Obrót wektora boku o 90 stopni daje kierunek kolejnego boku
            turned_row_change = -side_column_change
            turned_column_change = side_row_change

            third_corner = (end_row + turned_row_change, end_column + turned_column_change)
            fourth_corner = (start_row + turned_row_change, start_column + turned_column_change)

            if third_corner in marked_points and fourth_corner in marked_points:
                squares_counted_per_side += 1

    # Każdy kwadrat jest liczony raz dla każdego z czterech boków
    return squares_counted_per_side // 4

if __name__ == "__main__":
    DAY = Path(__file__).stem
    PUZZLE_INPUT = Path(f'./puzzles/{DAY}.txt').read_text().splitlines()
    print(solve_first_part(PUZZLE_INPUT))
    print(solve_second_part(PUZZLE_INPUT))
