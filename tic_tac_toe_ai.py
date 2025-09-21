#!/usr/bin/env python3
"""
Tic-Tac-Toe with Simple AI

Author: Suleiman Abubakar Abdullahi
Date: 2025-09-17

Description:
    A simple Python program that lets a human play Tic-Tac-Toe against a
    very basic AI agent. The AI plays by choosing random available moves.

Features:
- Defines the game board (3x3)
- Allows human player ("X") vs computer AI ("O")
- Checks if a player has won
- Checks if the game is a tie
- Runs in a main game loop until win/tie
"""

import random

def create_board():
    return [[" " for _ in range(3)] for _ in range(3)]

def print_board(board):
    print("\n")
    for row in board:
        print(" | ".join(row))
        print("-" * 5)
    print("\n")

def check_winner(board, player):
    for i in range(3):
        if all(board[i][j] == player for j in range(3)):
            return True
        if all(board[j][i] == player for j in range(3)):
            return True
    if all(board[i][i] == player for i in range(3)):
        return True
    if all(board[i][2 - i] == player for i in range(3)):
        return True
    return False

def check_tie(board):
    return all(cell != " " for row in board for cell in row)

def player_move(board):
    while True:
        try:
            move = int(input("Enter your move (1-9): ")) - 1
            row, col = divmod(move, 3)
            if board[row][col] == " ":
                board[row][col] = "X"
                break
            else:
                print("Cell already taken! Try again.")
        except (ValueError, IndexError):
            print("Invalid input. Enter a number between 1 and 9.")

def ai_move(board):
    empty_cells = [(r, c) for r in range(3) for c in range(3) if board[r][c] == " "]
    if empty_cells:
        row, col = random.choice(empty_cells)
        board[row][col] = "O"

def main():
    board = create_board()
    print("Welcome to Tic-Tac-Toe! You are 'X', AI is 'O'.")
    print("Board positions are numbered 1-9 from top-left to bottom-right.")
    print_board(board)

    while True:
        player_move(board)
        print_board(board)
        if check_winner(board, "X"):
            print("🎉 You win!")
            break
        if check_tie(board):
            print("It's a tie!")
            break

        ai_move(board)
        print("AI played:")
        print_board(board)
        if check_winner(board, "O"):
            print("🤖 AI wins!")
            break
        if check_tie(board):
            print("It's a tie!")
            break

if __name__ == "__main__":
    main()
