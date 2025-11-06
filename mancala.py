class Mancala:
    def __init__(self, pits_per_player=3, stones_per_pit = 2):
        self.pits_per_player = pits_per_player                                      # Number of pits per player
        self.board = [stones_per_pit] * ((pits_per_player+1) * 2)                   # Initial stones in each pit 
        self.players = 2                                                            # Number of players                                
        self.current_player = 1                                                     # Player 1 starts first                            
        self.moves = []                                                             # List to keep track of moves made                                                      # Counter for turns played
        self.p1_pits_index = [0, self.pits_per_player-1]                            # Start and end indices for Player 1's pits  
        self.p1_mancala_index = self.pits_per_player                                # Index for Player 1's Mancala
        self.p2_pits_index = [self.pits_per_player+1, len(self.board)-1-1]          # Start and end indices for Player 2's pits
        self.p2_mancala_index = len(self.board)-1                                   # Index for Player 2's Mancala   
        
        # Zeroing the Mancala for both players
        self.board[self.p1_mancala_index] = 0
        self.board[self.p2_mancala_index] = 0

    def display_board(self):
        player_1_pits = self.board[self.p1_pits_index[0]: self.p1_pits_index[1]+1]
        player_1_mancala = self.board[self.p1_mancala_index]
        player_2_pits = self.board[self.p2_pits_index[0]: self.p2_pits_index[1]+1]
        player_2_mancala = self.board[self.p2_mancala_index]

        print('P1               P2')
        print('     ____{}____     '.format(player_2_mancala))
        for i in range(self.pits_per_player):
            if i == self.pits_per_player - 1:
                print('{} -> |_{}_|_{}_| <- {}'.format(i+1, player_1_pits[i], 
                        player_2_pits[-(i+1)], self.pits_per_player - i))
            else:    
                print('{} -> | {} | {} | <- {}'.format(i+1, player_1_pits[i], 
                        player_2_pits[-(i+1)], self.pits_per_player - i))
            
        print('         {}         '.format(player_1_mancala))
        turn = 'P1' if self.current_player == 1 else 'P2'
        print('Turn: ' + turn)
        
    def valid_move(self, pit):
        """
        Function to check if a move is valid (i.e., the selected pit is not empty)
        
        """
        if not isinstance(pit, int): #is the input an integer
            return False
        pit0 = pit - 1 # Convert to 0-based index
        if pit0 < 0 or pit0 >= self.pits_per_player: 
            return False
    
        if self.current_player == 1:
            start_index = self.p1_pits_index[0] + pit0
        else:
            start_index = self.p2_pits_index[0] + pit0
    
        return self.board[start_index] > 0

        
    def random_move_generator(self):
        """
        Function to generate random valid moves with non-empty pits for the random player
        """
        import random
    
        # create a list of possible moves that the CPU can take at the current state
        possible = [i for i in range(self.pits_per_player) if self.valid_move(i)]
    
        if not possible:
            return None
            
        return random.choice(possible)
    
    def play(self, pit):
        """
        Function to execute a move for the current player"""
        pit0 = pit - 1
    
        if not self.valid_move(pit):
            print("INVALID MOVE")
            return self.board
    
        if self.winning_eval():
            print("GAME OVER")
            return self.board
        self.moves.append((self.current_player, pit))
    
        n = len(self.board)
        start_index = pit0 if self.current_player == 1 else (self.p2_pits_index[0] + pit0)
    
        stones = self.board[start_index]
        if stones <= 0:
            print("INVALID MOVE")
            return self.board
            
        self.board[start_index] = 0 # Pick up the stones from the starting pit
    
        p1_mancala, p2_mancala = self.p1_mancala_index, self.p2_mancala_index
        p1_lo, p1_hi = self.p1_pits_index # Unpack Player 1 pit indices
        p2_lo, p2_hi = self.p2_pits_index # Unpack Player 2 pit indices


        #code i used a lot that i just wrapped into functions
        def is_p1_pit(idx): return p1_lo <= idx <= p1_hi
        def is_p2_pit(idx): return p2_lo <= idx <= p2_hi
        def is_own_pit(idx, player): return is_p1_pit(idx) if player == 1 else is_p2_pit(idx)
        def own_mancala(player): return p1_mancala if player == 1 else p2_mancala
        def opp_mancala(player): return p2_mancala if player == 1 else p1_mancala
        def opposite(idx): return (n - 2) - idx
    
        idx = start_index
        last_idx = None
        while stones > 0: # Distribute the stones
            idx = (idx + 1) % n # Move to next pit (mod for circular board)
            if idx == opp_mancala(self.current_player): # Skip opponent's Mancala
                continue
            self.board[idx] += 1 # Place a stone in the pit
            stones -= 1
            last_idx = idx
    
        if is_own_pit(last_idx, self.current_player) and self.board[last_idx] == 1: # Capture condition
            opp_idx = opposite(last_idx)
            captured = self.board[opp_idx] + 1
            self.board[own_mancala(self.current_player)] += captured
            self.board[last_idx] = 0
            self.board[opp_idx] = 0
    
        def side_empty(lo, hi): return all(self.board[i] == 0 for i in range(lo, hi + 1))
        p1_empty = side_empty(p1_lo, p1_hi)
        p2_empty = side_empty(p2_lo, p2_hi)
    
        if p1_empty or p2_empty:
            if not p1_empty:
                take = sum(self.board[i] for i in range(p1_lo, p1_hi + 1))
                for i in range(p1_lo, p1_hi + 1): self.board[i] = 0
                self.board[p1_mancala] += take # Add remaining stones to Player 1's Mancala
            if not p2_empty:
                take = sum(self.board[i] for i in range(p2_lo, p2_hi + 1))
                for i in range(p2_lo, p2_hi + 1): self.board[i] = 0
                self.board[p2_mancala] += take # Add remaining stones to Player 2's Mancala
            return self.board
    
        self.current_player = 2 if self.current_player == 1 else 1
        return self.board

        
    def winning_eval(self):
        """
        Function to evaluate if the game is over (i.e., one player has no stones left in their pits)
        """
        p1_lo, p1_hi = self.p1_pits_index
        p2_lo, p2_hi = self.p2_pits_index
        p1_empty = all(self.board[i] == 0 for i in range(p1_lo, p1_hi + 1))
        p2_empty = all(self.board[i] == 0 for i in range(p2_lo, p2_hi + 1))
        return p1_empty or p2_empty
        
game = Mancala()
game.display_board()