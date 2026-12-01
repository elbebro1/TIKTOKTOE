def check_input(board, row, col):
    return 0 <= row < 3 and 0 <= col < 3 and board[row][col] == " "
def next_turn(current_player):
    return "O" if current_player == "X" else "X"
def check_win(board, player):
    lines = board + [list(col) for col in zip(*board)] + [
        [board[i][i] for i in range(3)],
        [board[i][2 - i] for i in range(3)]
    ]
    return any(all(cell == player for cell in line) for line in lines)
def check_draw(board):
    return all(cell != " " for row in board for cell in row)
def restart_game():
    return [[" " for _ in range(3)] for _ in range(3)]
