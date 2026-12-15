# Design 8-Queens matrix having first Queen placed. Use backtracking to place remaining Queens to generate the final 8-queen’s matrix.

N = 8
board = [[0] * N for _ in range(N)]


def is_safe(row, col):
    # Check the same column
    for i in range(row):
        if board[i][col] == 1:
            return False

    # Check upper-left diagonal
    i, j = row - 1, col - 1
    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        i -= 1
        j -= 1

    # Check upper-right diagonal
    i, j = row - 1, col + 1
    while i >= 0 and j < N:
        if board[i][j] == 1:
            return False
        i -= 1
        j += 1

    return True


def solve(row):
    if row == N:
        return True

    for col in range(N):
        if is_safe(row, col):
            board[row][col] = 1

            if solve(row + 1):
                return True

            # Backtrack
            board[row][col] = 0

    return False


# Fix the first queen at row 1, column 1
board[0][0] = 1

if solve(1):
    print("Solution matrix:")
    for row in board:
        print(*row)
else:
    print("No solution exists.")


# The 8-Queens problem using backtracking is to place 8 queens on an \(8\times8\) chessboard so that no two queens attack each other.

# Since the first queen is already placed, we keep its position fixed and use backtracking to place the remaining 7 queens.
# Algorithm
# 1. Create an \(8\times8\) matrix initialized with zeros.
# 2. Place the first queen at the given position and mark it as 1.
# 3. For each remaining row, try placing a queen in each column.
# 4. Check whether the position is safe: no other queen can be in the same column or either diagonal.
# 5. If safe, place the queen and recursively process the next row.
# 6. If no position works, remove the previous queen and try another column.
# 7. Print the matrix when all 8 queens have been placed.