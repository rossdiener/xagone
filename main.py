
from quago.game import Game
from quago.solver import Solver
from visualizer import visualize_board

def main():
    game = Game()
    turn_counter = 1
    
    while not game.is_game_over():
        solver = Solver(game, max_depth=5)
        move = solver.get_best_move()
        
        if move:
            print(f"\n--- Turn {turn_counter} ---")
            print(f"Player {game.current_player} plays Tile({move[0].edges:04b}) at ({move[1]}, {move[2]}) with rotation {move[3]:04b}")
            game.make_move(*move)
            scores = game.get_scores()
            print(f"Scores: Player 1: {scores[1]}, Player 2: {scores[2]}")
            visualize_board(game.board)
            turn_counter += 1
        else:
            print(f"Player {game.current_player} has no moves.")
            break
            
    winner = game.get_winner()
    print("\n--- Game Over ---")
    if winner == 0:
        print("It's a draw!")
    else:
        print(f"Player {winner} wins!")

if __name__ == "__main__":
    main()
