
def is_safe(board, row, col, n):

    # Check left side of row
    for j in range(col):
        if board[row][j] == 1:
            return False

    # Check upper diagonal
    i = row
    j = col

    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        i -= 1
        j -= 1

    # Check lower diagonal
    i = row
    j = col

    while i < n and j >= 0:
        if board[i][j] == 1:
            return False
        i += 1
        j -= 1

    return True


def solve_n_queens(board, col, n):

    if col >= n:
        return True

    for row in range(n):

        if is_safe(board, row, col, n):

            board[row][col] = 1

            if solve_n_queens(board, col + 1, n):
                return True

            # Backtracking
            board[row][col] = 0

    return False


n = int(input("Enter board size: "))

board = [[0 for j in range(n)] for i in range(n)]

first_row = int(input("Enter first queen row (0 to n-1): "))

if n < 1 or first_row < 0 or first_row >= n:
    print("Invalid input")

else:
    # Place first queen in first column
    board[first_row][0] = 1

    if solve_n_queens(board, 1, n):

        print("\nN-Queens Solution:")

        for row in board:
            print(*row)

    else:
        print("Solution does not exist")
