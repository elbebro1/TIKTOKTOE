def check_input(board, row, col):
    return 0 <= row < 3 and 0 <= col < 3 and board[row][col] == " "
def next_turn(current_player):
    return "O" if current_player == "X" else "X"
