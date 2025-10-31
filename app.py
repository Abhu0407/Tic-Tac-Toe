from flask import Flask, render_template, request, jsonify, session
import random
import math
import os

app = Flask(__name__)
app.secret_key = os.urandom(24)  # Generate a random secret key for sessions

class TicTacToe:
    def __init__(self):
        self.board = [[' ' for _ in range(3)] for _ in range(3)]
        self.human_player = 'X'
        self.ai_player = 'O'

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

    def check_game_state(self):
        """Checks for win or draw. Returns (is_over, winner, message)."""
        if self.is_winner(self.human_player):
            return (True, 'X', 'Congratulations! You win!')
        if self.is_winner(self.ai_player):
            return (True, 'O', 'AI wins! Better luck next time.')
        if self.is_board_full():
            return (True, None, "It's a draw!")
        return (False, None, '')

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


def create_game():
    """Create a new game instance."""
    return TicTacToe()


@app.route('/')
def index():
    """Main game page."""
    # Initialize or reset the game
    session['game_board'] = [[' ' for _ in range(3)] for _ in range(3)]
    return render_template('index.html')


@app.route('/make_move', methods=['POST'])
def make_move():
    """Handle player moves and AI responses."""
    data = request.json
    row = int(data['row'])
    col = int(data['col'])
    
    # Get current board from session
    board = session.get('game_board', [[' ' for _ in range(3)] for _ in range(3)])
    
    # Create game instance with current board state
    game = TicTacToe()
    game.board = board
    
    # Validate move
    if game.board[row][col] != ' ':
        return jsonify({'error': 'Invalid move: cell is already taken'}), 400
    
    # Make human move
    game.board[row][col] = game.human_player
    
    # Check if human won
    is_over, winner, message = game.check_game_state()
    if is_over:
        session['game_board'] = game.board
        return jsonify({
            'board': game.board,
            'game_over': True,
            'winner': winner,
            'message': message,
            'ai_move': None
        })
    
    # AI makes move
    ai_move = game.find_best_move()
    if ai_move:
        game.board[ai_move[0]][ai_move[1]] = game.ai_player
    
    # Check game state after AI move
    is_over, winner, message = game.check_game_state()
    
    # Save board to session
    session['game_board'] = game.board
    
    return jsonify({
        'board': game.board,
        'game_over': is_over,
        'winner': winner,
        'message': message,
        'ai_move': ai_move
    })


@app.route('/reset', methods=['POST'])
def reset():
    """Reset the game."""
    session['game_board'] = [[' ' for _ in range(3)] for _ in range(3)]
    return jsonify({'success': True, 'board': session['game_board']})


if __name__ == '__main__':
    app.run(debug=True)

