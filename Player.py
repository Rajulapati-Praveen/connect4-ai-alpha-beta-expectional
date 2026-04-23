import numpy as np


class AIPlayer:
    def __init__(self, player_number):
        self.player_number = player_number
        self.type = 'ai'
        self.player_string = 'Player {}:ai'.format(player_number)
        self.depth=4
        if player_number==1:
            self.opponent=2
        else:
           self.opponent=1            
    def alpha_beta(self,board,depth,alpha,beta,max_player):
        if depth==0:
            return self.evaluation_function(board)
        moves=self.get_valid_moves(board)
        if max_player:
            value=float('-inf')
            for m in moves:
                value=max(value,self.alpha_beta(self.make_move(board,m,self.player_number),depth-1,alpha,beta,False))
                alpha=max(alpha,value)
                if alpha>=beta:
                    break
            return value
        else:
            value=float("inf")
            for m in moves:
                value=min(value,self.alpha_beta(self.make_move(board,m,self.opponent),depth-1,alpha,beta,True))
                beta=min(beta,value)
                if beta<=alpha:
                    break
            return value
    def make_move(self,board,c,player):
        n_b=board.copy()
        for r in range(board.shape[0]-1,-1,-1):
            if n_b[r][c]==0:
                n_b[r][c]=player
                break    
        return n_b    
    def get_valid_moves(self,board):
        v_c=[]
        for c in range(board.shape[1]):
            if 0 in board[:,c]:
                v_c.append(c)
        return v_c      
    def get_alpha_beta_move(self, board):
        """
        Given the current state of the board, return the next move based on
        the alpha-beta pruning algorithm

        This will play against either itself or a human player

        INPUTS:
        board - a numpy array containing the state of the board using the
                following encoding:
                - the board maintains its same two dimensions
                    - row 0 is the top of the board and so is
                    
                      the last row filled
                - spaces that are unoccupied are marked as 0
                - spaces that are occupied by player 1 have a 1 in them
                - spaces that are occupied by player 2 have a 2 in them

        RETURNS:
        The 0 based index of the column that represents the next move
        """
    
      
        b_s=float('-inf')
        b_m=None
        valid_move=self.get_valid_moves(board)
        for move in valid_move:
            n_b=self.make_move(board,move,self.player_number)
            score=self.alpha_beta(n_b,self.depth,float('-inf'),float('inf'),False)
            if score>b_s:
                b_s=score
                b_m=move
        return b_m       
        #raise NotImplementedError('Whoops I don\'t know what to do')
    def expectimax(self,board,depth,max_player):
        if depth==0:
            return self.evaluation_function(board)
        moves=self.get_valid_moves(board)
        if max_player:
            return max(self.expectimax(self.make_move(board,m,self.player_number),depth-1,False)for m in moves)
        else:
            return sum(self.expectimax(self.make_move(board,m,self.opponent),depth-1,True)for m in moves)/len(moves)
      #  raise NotImplementedError('Whoops I don\'t know what to do')      
    def get_expectimax_move(self, board):
        """
        Given the current state of the board, return the next move based on
        the expectimax algorithm.

        This will play against the random player, who chooses any valid move
        with equal probability

        INPUTS:
        board - a numpy array containing the state of the board using the
                following encoding:
                - the board maintains its same two dimensions
                    - row 0 is the top of the board and so is
                      the last row filled
                - spaces that are unoccupied are marked as 0
                - spaces that are occupied by player 1 have a 1 in them
                - spaces that are occupied by player 2 have a 2 in them

        RETURNS:
        The 0 based index of the column that represents the next move
        """

        b_s=float('-inf')
        b_m=None
        valid_move=self.get_valid_moves(board)
        for move in valid_move:
            n_b=self.make_move(board,move,self.player_number)
            score=self.expectimax(n_b,self.depth,False)
            if score>b_s:
                b_s=score
                b_m=move
        return b_m        
    def check_w(self,board,player):
        row,col=board.shape
        for r in range(row):
            for c in range(col-3):
                if board[r][c]==player and board[r][c+1]==player and board[r][c+2]==player and board[r][c+3]==player:
                    return True          
        for r in range(row-3):
            for c in range (col):
                if board[r][c]==player and board[r+1][c]==player and board[r+2][c]==player and  board[r+3][c]==player:
                    return True
        for r in range(row-3):
            for c in range (col-3):
                if board[r][c]== player and board[r+1][c+1]==player and board[r+2][c+2]==player and board[r+3][c+3]==player:
                    return True
        for r in range (3,row):
            for c in range(col-3):
                if board[r][c]==player and board[r-1][c+1]==player and board[r-2][c+2]==player and board[r-3][c+3]==player:
                    return True
        return False      
    def evaluation_function(self, board):
        """
        Given the current stat of the board, return the scalar value that 
        represents the evaluation function for the current player
       
        INPUTS:
        board - a numpy array containing the state of the board using the
                following encoding:
                - the board maintains its same two dimensions
                    - row 0 is the top of the board and so is
                      the last row filled
                - spaces that are unoccupied are marked as 0
                - spaces that are occupied by player 1 have a 1 in them
                - spaces that are occupied by player 2 have a 2 in them

        RETURNS:
        The utility value for the current board

        """
        if self.check_w(board,self.player_number):
            return 10000
        if self.check_w(board,self.opponent):
            return -10000

        return np.sum(board==self.player_number)-np.sum(board==self.opponent)

class RandomPlayer:
    def __init__(self, player_number):
        self.player_number = player_number
        self.type = 'random'
        self.player_string = 'Player {}:random'.format(player_number)

    def get_move(self, board):
        """
        Given the current board state select a random column from the available
        valid moves.

        INPUTS:
        board - a numpy array containing the state of the board using the
                following encoding:
                - the board maintains its same two dimensions
                    - row 0 is the top of the board and so is
                      the last row filled
                - spaces that are unoccupied are marked as 0
                - spaces that are occupied by player 1 have a 1 in them
                - spaces that are occupied by player 2 have a 2 in them

        RETURNS:
        The 0 based index of the column that represents the next move
        """
        valid_cols = []
        for col in range(board.shape[1]):
            if 0 in board[:,col]:
                valid_cols.append(col)

        return np.random.choice(valid_cols)


class HumanPlayer:
    def __init__(self, player_number):
        self.player_number = player_number
        self.type = 'human'
        self.player_string = 'Player {}:human'.format(player_number)

    def get_move(self, board):
        """
        Given the current board state returns the human input for next move

        INPUTS:
        board - a numpy array containing the state of the board using the
                following encoding:
                - the board maintains its same two dimensions
                    - row 0 is the top of the board and so is
                      the last row filled
                - spaces that are unoccupied are marked as 0
                - spaces that are occupied by player 1 have a 1 in them
                - spaces that are occupied by player 2 have a 2 in them

        RETURNS:
        The 0 based index of the column that represents the next move
        """

        valid_cols = []
        for i, col in enumerate(board.T):
            if 0 in col:
                valid_cols.append(i)

        move = int(input('Enter your move: '))

        while move not in valid_cols:
            print('Column full, choose from:{}'.format(valid_cols))
            move = int(input('Enter your move: '))

        return move

