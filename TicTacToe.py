import math
import random

class TicTacToe:
    def __init__(self):
        # Initialize the board as a 3x3 grid
        self.board = [[' ' for _ in range(3)] for _ in range(3)]
        self.human_player = 'X'
        self.ai_player = 'O'

    def print_board(self):
        """Prints the current state of the board."""
        print("\n  0 1 2")
        for i, row in enumerate(self.board):
            print(f"{i} {' | '.join(row)}")
            if i < 2:
                print("  -----")
        print()

    def get_available_moves(self):
        """Returns a list of (row, col) tuples for empty cells."""
        moves = []
        for r in range(3):
            for c in range(3):
                if self.board[r][c] == ' ':
                    moves.append((r, c))
        return moves

    def is_winner(self, player):
        """Checks if the specified player has won."""
        # Check rows
        for r in range(3):
            if all(self.board[r][c] == player for c in range(3)):
                return True
        # Check columns
        for c in range(3):
            if all(self.board[r][c] == player for r in range(3)):
                return True
        # Check diagonals
        if all(self.board[i][i] == player for i in range(3)):
            return True
        if all(self.board[i][2 - i] == player for i in range(3)):
            return True
        return False

    def is_board_full(self):
        """Checks if the board is full (draw)."""
        return len(self.get_available_moves()) == 0

    def check_game_over(self):
        """Checks for win or draw. Returns True if game is over."""
        if self.is_winner(self.human_player):
            print("Congratulations! You (X) win!")
            return True
        if self.is_winner(self.ai_player):
            print("AI (O) wins! Better luck next time.")
            return True
        if self.is_board_full():
            print("It's a draw!")
            return True
        return False

    def minimax(self, depth, is_maximizing_player):
        """
        The Minimax algorithm.
        'is_maximizing_player' is True for AI (O) and False for Human (X).
        """
        
        # Base cases: check for terminal states (win/loss/draw)
        if self.is_winner(self.ai_player):
            return 10 - depth  # AI (O) wins. Prefer shallower wins.
        if self.is_winner(self.human_player):
            return depth - 10  # Human (X) wins. Avoid this.
        if self.is_board_full():
            return 0  # Draw

        if is_maximizing_player:
            # --- AI's turn (Maximizer) ---
            best_score = -math.inf
            for r, c in self.get_available_moves():
                # Make the move
                self.board[r][c] = self.ai_player
                # Recurse
                score = self.minimax(depth + 1, False)
                # Undo the move
                self.board[r][c] = ' '
                # Update best score
                best_score = max(score, best_score)
            return best_score
        else:
            # --- Human's turn (Minimizer) ---
            best_score = math.inf
            for r, c in self.get_available_moves():
                # Make the move
                self.board[r][c] = self.human_player
                # Recurse
                score = self.minimax(depth + 1, True)
                # Undo the move
                self.board[r][c] = ' '
                # Update best score
                best_score = min(score, best_score)
            return best_score

    def find_best_move(self):
        """
        Finds the best move for the AI (O) by calling minimax
        for all available moves and choosing the one with the highest score.
        """
        best_score = -math.inf
        best_move = None
        
        # Get available moves and shuffle them to make AI's opening moves
        # less predictable if multiple moves have the same best score.
        available_moves = self.get_available_moves()
        random.shuffle(available_moves)

        for r, c in available_moves:
            # Make the move
            self.board[r][c] = self.ai_player
            # Call minimax for the *opponent's* turn (minimizer)
            move_score = self.minimax(0, False)
            # Undo the move
            self.board[r][c] = ' '
            
            # If this move is better than the current best, update
            if move_score > best_score:
                best_score = move_score
                best_move = (r, c)
                
        return best_move

    def get_human_move(self):
        """Prompts the human player for a move and validates it."""
        while True:
            try:
                move = input("Enter your move (row col), e.g., '0 1': ")
                r, c = map(int, move.split())
                
                if not (0 <= r <= 2 and 0 <= c <= 2):
                    print("Invalid coordinates. Row/col must be 0, 1, or 2.")
                elif self.board[r][c] != ' ':
                    print("This cell is already taken. Choose another.")
                else:
                    return (r, c)
            except ValueError:
                print("Invalid input. Please enter row and column as two numbers separated by a space.")
            except Exception as e:
                print(f"An error occurred: {e}")

    def play(self):
        """Main game loop."""
        print("--- Welcome to Tic-Tac-Toe (vs Minimax AI) ---")
        print("You are 'X', the AI is 'O'.")
        self.print_board()

        while True:
            # --- Human Player's Turn ---
            r, c = self.get_human_move()
            self.board[r][c] = self.human_player
            self.print_board()

            if self.check_game_over():
                break

            # --- AI Player's Turn ---
            print("AI is thinking...")
            ai_move = self.find_best_move()
            
            if ai_move:
                self.board[ai_move[0]][ai_move[1]] = self.ai_player
                print(f"AI chose move: {ai_move[0]} {ai_move[1]}")
            
            self.print_board()

            if self.check_game_over():
                break

# --- Main Execution ---
if __name__ == "__main__":
    game = TicTacToe()
    game.play()
