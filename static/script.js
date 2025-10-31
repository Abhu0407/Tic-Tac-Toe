let board = [[' ', ' ', ' '], [' ', ' ', ' '], [' ', ' ', ' ']];
let gameOver = false;

// Initialize the game board
function initializeBoard() {
    const gameBoard = document.getElementById('gameBoard');
    gameBoard.innerHTML = '';
    
    for (let row = 0; row < 3; row++) {
        for (let col = 0; col < 3; col++) {
            const cell = document.createElement('div');
            cell.className = 'cell';
            cell.dataset.row = row;
            cell.dataset.col = col;
            cell.addEventListener('click', handleCellClick);
            gameBoard.appendChild(cell);
        }
    }
    
    gameOver = false;
    board = [[' ', ' ', ' '], [' ', ' ', ' '], [' ', ' ', ' ']];
    updateMessage('');
}

// Handle cell click
async function handleCellClick(event) {
    if (gameOver) return;
    
    const cell = event.target;
    const row = parseInt(cell.dataset.row);
    const col = parseInt(cell.dataset.col);
    
    // Check if cell is already occupied
    if (board[row][col] !== ' ') return;
    
    // Make the move
    try {
        const response = await fetch('/make_move', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ row, col })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            board = data.board;
            updateDisplay(board);
            
            if (data.game_over) {
                gameOver = true;
                handleGameOver(data);
            }
        } else {
            updateMessage(data.error || 'Error making move', 'error');
        }
    } catch (error) {
        console.error('Error:', error);
        updateMessage('Network error. Please try again.', 'error');
    }
}

// Update the display with current board state
function updateDisplay(boardState) {
    const cells = document.querySelectorAll('.cell');
    boardState.forEach((row, rowIndex) => {
        row.forEach((cell, colIndex) => {
            const cellElement = cells[rowIndex * 3 + colIndex];
            if (cell !== ' ') {
                cellElement.textContent = cell;
                cellElement.classList.add(cell.toLowerCase());
                cellElement.classList.add('occupied');
            } else {
                cellElement.textContent = '';
                cellElement.classList.remove('x', 'o', 'occupied');
            }
        });
    });
}

// Handle game over state
function handleGameOver(data) {
    let messageClass = 'draw';
    if (data.winner === 'X') {
        messageClass = 'success';
    } else if (data.winner === 'O') {
        messageClass = 'error';
    }
    
    updateMessage(data.message, messageClass);
    
    // Disable all cells
    const cells = document.querySelectorAll('.cell');
    cells.forEach(cell => {
        cell.style.cursor = 'not-allowed';
    });
}

// Update message display
function updateMessage(message, type = '') {
    const messageElement = document.getElementById('message');
    messageElement.textContent = message;
    messageElement.className = 'message ' + type;
}

// Reset game
async function resetGame() {
    try {
        const response = await fetch('/reset', {
            method: 'POST'
        });
        
        const data = await response.json();
        
        if (response.ok) {
            board = data.board;
            gameOver = false;
            initializeBoard();
        }
    } catch (error) {
        console.error('Error:', error);
    }
}

// Attach reset button event listener
document.getElementById('resetBtn').addEventListener('click', resetGame);

// Initialize the game when page loads
document.addEventListener('DOMContentLoaded', initializeBoard);

