# ChessVar – A Modified Chess Game

**Author:** Ken Wheeler  
**GitHub Username:** wheelken  
**Date:** 12/11/2023  

---

## 📖 Overview
This project implements a **modified version of chess** called **ChessVar**.  
The game engine is built around the `ChessVar` class, with supporting classes for pieces, players, squares, and the chessboard.  

### Key Differences from Standard Chess
- **Win condition:** The first player to capture *all* of an opponent’s pieces of one type wins.  
  - Examples: capturing both knights, all eight pawns, or the single king/queen.  
- **No checkmate, castling, en passant, or pawn promotion.**  
- **Movement and capture mechanics** are otherwise identical to standard chess.  
- **Starting positions** are identical to standard chess.  

---

## ⚙️ Classes and Responsibilities

### 🔹 `ChessVar`
- Attributes:  
  - `_game_state` → `'UNFINISHED'`, `'WHITE_WON'`, or `'BLACK_WON'`  
  - Two `Player` instances (WHITE and BLACK)  
  - One `ChessBoard` instance  
- Methods:  
  - `get_game_state()` → returns current state  
  - `make_move()` → executes moves and captures  
  - `_translate()` → helper to convert algebraic notation (e.g., "1A") to indices  
  - `print_board()` → prints current board state  
  - `show_turn()` → displays whose turn it is  
  - `_check_for_winner()` → updates game state  

---

### 🔹 `Player`
- Represents WHITE or BLACK player.  
- Methods:  
  - `starting_pieces()` → initializes starting pieces  
  - `make_move_and_capture()` → combines move and capture logic  
  - `all_pieces_captured()` → checks win condition  

---

### 🔹 `Square`
- Represents individual squares on the board.  
- Attributes: color, occupied piece.  
- Methods:  
  - `get_color()` → returns square color  
  - `set_occupied()` → places a piece on the square
