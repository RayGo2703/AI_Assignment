import math

BOARD_SIZE = 3

AI_PLAYER = 'X'
HUMAN_PLAYER = 'O'
EMPTY_CELL = '_'

WINNING_LINES = [
    [(0, 0), (0, 1), (0, 2)],
    [(1, 0), (1, 1), (1, 2)],
    [(2, 0), (2, 1), (2, 2)],
    [(0, 0), (1, 0), (2, 0)],
    [(0, 1), (1, 1), (2, 1)],
    [(0, 2), (1, 2), (2, 2)],
    [(0, 0), (1, 1), (2, 2)],
    [(0, 2), (1, 1), (2, 0)]
]


def print_board(board):
    print("\nCurrent Board:")
    for row in board:
        print(" | ".join(row))
        print("-" * 9)


def get_empty_cells(board):
    empty_cells = []

    for row in range(BOARD_SIZE):
        for col in range(BOARD_SIZE):
            if board[row][col] == EMPTY_CELL:
                empty_cells.append((row, col))

    return empty_cells


def is_moves_left(board):
    for row in board:
        if EMPTY_CELL in row:
            return True
    return False


def evaluate(board):
    for line in WINNING_LINES:
        r1, c1 = line[0]
        r2, c2 = line[1]
        r3, c3 = line[2]

        if (board[r1][c1] != EMPTY_CELL and
                board[r1][c1] == board[r2][c2] == board[r3][c3]):

            if board[r1][c1] == AI_PLAYER:
                return 10
            else:
                return -10

    return 0


def minimax(board, depth, is_maximizing):

    score = evaluate(board)

    # Terminal states
    if score == 10:
        return score - depth

    if score == -10:
        return score + depth

    if not is_moves_left(board):
        return 0

    # AI's turn (Maximizer)
    if is_maximizing:
        best_value = -math.inf

        for row, col in get_empty_cells(board):

            board[row][col] = AI_PLAYER

            value = minimax(board, depth + 1, False)

            board[row][col] = EMPTY_CELL

            best_value = max(best_value, value)

        return best_value

    # Human's turn (Minimizer)
    else:
        best_value = math.inf

        for row, col in get_empty_cells(board):

            board[row][col] = HUMAN_PLAYER

            value = minimax(board, depth + 1, True)

            board[row][col] = EMPTY_CELL

            best_value = min(best_value, value)

        return best_value


def find_best_move(board):
    best_value = -math.inf
    best_move = (-1, -1)

    for row, col in get_empty_cells(board):

        board[row][col] = AI_PLAYER

        move_value = minimax(board, 0, False)

        board[row][col] = EMPTY_CELL

        if move_value > best_value:
            best_value = move_value
            best_move = (row, col)

    return best_move


def get_human_move(board):
    while True:
        try:
            row = int(input("Enter row (0-2): "))
            col = int(input("Enter column (0-2): "))

            if (row in range(BOARD_SIZE) and
                    col in range(BOARD_SIZE) and
                    board[row][col] == EMPTY_CELL):
                return row, col

            print("Invalid move. Try again.")

        except ValueError:
            print("Please enter valid numbers.")


def main():

    board = [
        [EMPTY_CELL] * BOARD_SIZE
        for _ in range(BOARD_SIZE)
    ]

    print("Tic-Tac-Toe: Human (O) vs AI (X)")
    print_board(board)

    while True:

        # Human Turn
        print("\nYour Turn")
        row, col = get_human_move(board)

        board[row][col] = HUMAN_PLAYER
        print_board(board)

        if evaluate(board) == -10:
            print("You Win!")
            break

        if not is_moves_left(board):
            print("It's a Draw!")
            break

        # AI Turn
        print("\nAI is thinking...")

        ai_row, ai_col = find_best_move(board)

        board[ai_row][ai_col] = AI_PLAYER

        print(f"AI played at ({ai_row}, {ai_col})")
        print_board(board)

        if evaluate(board) == 10:
            print("AI Wins!")
            break

        if not is_moves_left(board):
            print("It's a Draw!")
            break


if __name__ == "__main__":
    main()