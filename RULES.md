# Quago: Official Rules

Quago is a two-player, perfect-information, combinatorial strategy game played on a square grid. The objective is to have a higher score than your opponent when the game concludes.

## 1. Components

-   **Game Board:** An infinite grid of square spaces.
-   **Players:** Two players, Player 1 (represented by 'O') and Player 2 (represented by 'X').
-   **Tiles:** The game uses a set of 6 rotationally unique tiles. Each tile is a square with four edges, where each edge can be either "shaded" or "unshaded". The canonical forms of the 6 tiles (represented by a 4-bit integer for Top, Right, Bottom, Left edges) are:
    -   `0000` (0)
    -   `0001` (1)
    -   `0011` (3)
    -   `0101` (5)
    -   `0111` (7)
    -   `1111` (15)

## 2. Setup

-   The game begins with an empty board.
-   Each player receives their own identical hand, containing one of each of the 6 unique tiles.
-   Player 1 takes the first turn.

## 3. Gameplay & Placement

On a player's turn, they must select one tile from their hand, choose a rotation, and place it on an empty square of the board according to the following rules:

-   **First Move:** The first tile of the game may be placed on any empty square.
-   **Subsequent Moves:** Every subsequent tile must be placed adjacent (not diagonally) to at least one previously placed tile.
-   **Edge Matching:** All edges of the newly placed tile that touch existing tiles must match perfectly. A shaded edge must touch a shaded edge, and an unshaded edge must touch an unshaded edge.

## 4. Scoring

A player's score is determined by the connections on the board at the end of every turn. The score is not cumulative; it is entirely recalculated from the board state.

-   A point is scored for **each unique connection** between two of a player's **own** tiles.
-   A "connection" is defined as two tiles sharing an edge where **both touching sides are shaded**.

## 5. Capturing

Placing a tile may cause other tiles to be captured.

-   **Condition:** If a move causes any tile on the board (belonging to any player) to be completely surrounded on all four of its sides, that tile is captured.
-   **Consequence 1 (Removal):** The captured tile is immediately removed from the board.
-   **Consequence 2 (Return):** The tile is returned to its owner's hand. It can be played again on a future turn.
-   **Consequence 3 (Scoring):** Because the score is recalculated from the board state, any points the captured tile was contributing are immediately and automatically nullified upon its removal.

## 6. End of Game

The game ends when one of two conditions is met:

1.  Both players have played every tile from their hands.
2.  It is a player's turn, but they have no possible valid moves they can make with any of the tiles remaining in their hand.

The player with the highest final score wins. If the scores are tied, the game is a draw.
