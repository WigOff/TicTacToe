from tictactoe import initial_state

X = "X"
O = "O"
MOVE = 0
EMPTY = None

def player(board):
    """
    Returns player who has the next turn on a board.
    """
    x_count = sum(row.count(X) for row in board)
    o_count = sum(row.count(O) for row in board)
    
    turn =  X if x_count <= o_count else O
    print(turn)
    return turn
b = initial_state()

b[1][1] = "O"

print("Board after human plays O:")
for row in b:
    print(row)

print("Next player should be X ->", player(b))
