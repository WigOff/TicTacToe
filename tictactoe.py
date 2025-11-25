"""
Tic Tac Toe Player
"""
import copy
import math


X = "X"
O = "O"
MOVE = 0
EMPTY = None
WIN = [([0, 0], [1, 0], [2, 0]), ([0, 1], [1, 1], [2, 1]), ([0, 2], [1, 2], [2, 2]), ([0, 0], [0, 1], [0, 2]),
       ([1, 0], [1, 1], [1, 2]), ([2, 0], [2, 1], [2, 2]), ([0, 0], [1, 1], [2, 2]), ([0, 2], [1, 1], [2, 0])]


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    """
    Returns player who has the next turn on a board.
    """
    x_count = sum(row.count(X) for row in board)
    o_count = sum(row.count(O) for row in board)
    
    turn = X if x_count <= o_count else O
    return turn


def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """
    actions = set()
    for i in range(0, 3):
        for j in range(0, 3):
            if board[i][j] is EMPTY:
                actions.add((i, j))
    return actions


def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """
    cp = copy.deepcopy(board)  # make a deepcopy of the board
    
    i = action[0]
    j = action[1]
    
    if i > 2 or i < 0 or j > 2 or j < 0:
        raise ValueError("Move is illegal")
    if board[i][j] != EMPTY:
        raise ValueError("Move is illegal.")  # raise an exception if the move is illegal.
     
    if player(board) == X:
        cp[i][j] = X
    else:
        cp[i][j] = O
    return cp


def winner(board):
    """
    Returns the winner of the game, if there is one.
    """
    for ((i, j), (k, l), (a, b)) in WIN:
        if board[i][j] is not None and board[i][j] == board[k][l] == board[a][b]:
            return board[i][j]
    return None
        

def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    action = actions(board)
    if winner(board) is not None:
        return True
    elif len(action) == 0:
        return True
    else:
        return False


def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    n = winner(board)
    if n == X:
        return 1
    elif n == O:
        return -1
    else:
        return 0


def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """
    
    if terminal(board):
        return None
    
    "Maximising the state running a for loop of all the actions possible."
    
    def maxvalue(board):
        v = float('-inf')
        if terminal(board):
            return utility(board)
        else:
            for action in actions(board):
                v = max(v, minvalue(result(board, action)))
        return v
        
    def minvalue(board):
        v = float('inf')
        if terminal(board):
            return utility(board)
        else:
            for action in actions(board):
                v = min(v, maxvalue(result(board, action)))
        return v
        
    "Current Player"
    
    plyr = player(board)
    
    if plyr == X:
        best = float('-inf')
        moves = actions(board)
        act = next(iter(moves))
        for i in moves:
            v = minvalue(result(board, i))
            if v > best:
                best = v
                act = i
        return act

    else:
        best = float('inf')

        moves = actions(board)
        act = next(iter(moves))
        for i in moves:
            v = maxvalue(result(board, i))
            if v < best:
                best = v
                act = i
        return act
                
                  
# def minimax(board):
#     """
#     Returns the optimal action for the current player on the board.
#     """
    
#     if terminal(board):
#         return None
    
#     "Maximising the state running a for loop of all the actions possible."
    
#     def maxvalue(board, alpha, beta):
#         v = float('-inf')
#         if terminal(board):
#             return utility(board)
#         else:
#             for action in actions(board):
#                 v = max(v, minvalue(result(board, action), alpha, beta))
#                 if beta <= v:
#                     return v
#                 alpha = max(alpha, v)
#         return v
        
#     def minvalue(board, alpha, beta):
#         v = float('inf')
#         if terminal(board):
#             return utility(board)
#         else:
#             for action in actions(board):
#                 v = min(v, maxvalue(result(board, action), alpha, beta))
#                 if alpha >= v:
#                     return v
#                 beta = min(v, beta)
#         return v
        
#     "Current Player"
    
#     plyr = player(board)
    
#     if plyr == X:
#         alpha = float('-inf')
#         beta = float('inf')
#         best = float('-inf')
#         moves = actions(board)
#         act = next(iter(moves))
#         for i in moves:
#             v = minvalue(result(board, i), alpha, beta)
#             if v > best:
#                 best = v
#                 act = i
#         return act

#     else:
#         best = float('inf')
#         alpha = float('-inf')
#         beta = float('inf')
#         moves = actions(board)
#         act = next(iter(moves))
#         for i in moves:
#             v = maxvalue(result(board, i), alpha, beta)
#             if v < best:
#                 best = v
#                 act = i
#         return act