# Tic Tac Toe Web Application

A beautiful web-based Tic Tac Toe game featuring an unbeatable AI opponent powered by the Minimax algorithm. Built with Flask for the backend and modern HTML/CSS/JavaScript for the frontend.

## Features

- 🎮 **Interactive Gameplay**: Click-based interface with smooth animations
- 🤖 **Smart AI**: Unbeatable AI opponent using Minimax algorithm
- 📱 **Responsive Design**: Works on desktop and mobile devices
- 🎨 **Beautiful UI**: Modern gradient design with smooth transitions
- ⚡ **Real-time Updates**: Instant feedback on moves and game state

## Installation

1. Install Python 3.7 or higher if you haven't already.

2. Install the required dependencies:
```bash
pip install -r requirements.txt
```

## Running the Application

1. Start the Flask server:
```bash
python app.py
```

2. Open your web browser and navigate to:
```
http://localhost:5000
```

3. Start playing! You are X, and the AI is O.

## How to Play

1. Click on any empty cell to make your move (X)
2. The AI will automatically respond with its move (O)
3. Try to get three X's in a row (horizontal, vertical, or diagonal)
4. If the board fills up without a winner, it's a draw
5. Click "New Game" to start over

## Project Structure

```
tic toc tic/
├── app.py                 # Flask application with game logic
├── TicTacToe.py          # Original console-based game (preserved)
├── requirements.txt       # Python dependencies
├── templates/
│   └── index.html        # Main game page
└── static/
    ├── style.css         # Styling and animations
    └── script.js         # Frontend game logic
```

## Technical Details

- **Backend**: Flask web framework
- **AI Algorithm**: Minimax with alpha-beta pruning optimization
- **Frontend**: Vanilla JavaScript, HTML5, CSS3
- **Game Logic**: Server-side game state management with Flask sessions

## Game Difficulty

The AI uses the Minimax algorithm, which explores all possible game outcomes to find the optimal move. This means:
- The AI will **always** make the best possible move
- The AI will **never** lose (best case is a draw for the player)
- Perfect play from both sides results in a draw

## License

This project is open source and available for personal and educational use.

## Credits

Built with the Minimax algorithm and Flask web framework.

