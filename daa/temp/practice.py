N = 8
board = [[0] * N for _ in range(N)]

def is_safe(row, col):
    # check the column
    for i in range(N):
        if board[i][col] == 1:
            return False

    # check the left diagonal
    i, j = row-1, col-1
    while i>=0 and j>=0:
        if board[i][j] == 1:
            return False
        i -= 1
        j -= 1

    # check the right diagonal
    i, j = row-1, col+1
    while i>=0 and j<N:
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

            if solve(row+1):
                return True

        board[row][col] = 0
    return False

board[0][0] = 1
if solve(1):
    print("matrix: ")
    for row in board:
        print(*row)
else:
    print("solution not possible")