import random
from time import sleep
def create_board():
    return [[0,0,0],
           [0,0,0],
           [0,0,0]
           ]
def possibilities(board):
    moves=[]
    for i in range(3):
        for j in range(3):
            if board[i][j]==0:
                moves.append((i,j))
    return moves
def random_place(board,player):
    loc=random.choice(possibilities(board))
    board[loc[0]][loc[1]]= player
    return board
def row_win(board,player):
    for row in board:
        if all(cell==player for cell in row):
            return True
    return False
def col_win(board,player):
    for col in range(3):
        if all(board[row][col]== player for row in range(3)):
            return True
    return False
def diag_win(board,player):
    if all(board[i][i] for i in range(3)):
        return True
    if all(board[i][2-i] for i in range(3)):
        return True
    return False
def evaluate(board):
    for player in [1,2]:
        if row_win(board,player) or  col_win(board,player) or diag_win(board,player):
            return player
        if all(cell!=0 for row in board for cell in row):
            return -1
        return 0
def play_game():
    board=create_board()
    winner=0
    move=1
    print("Initial board")
    for row in board:
        print(row)
    sleep(1)
    while winner==0:
        for player in [1,2]:
            board=random_place(board,player)
            print(f"\n Board after move {move}:")
            for row in board:
                print(row)
            sleep(1)
            move+=1
            winner=evaluate(board)
            if winner!=1:
                break
    return winner
print(f"The winner is {play_game()} ")