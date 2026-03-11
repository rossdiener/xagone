
import math
from quago.game import Game
from copy import deepcopy

class Solver:
    def __init__(self, game: Game, max_depth=3):
        self.game = game
        self.max_depth = max_depth

    def get_best_move(self):
        best_move = None
        best_eval = -math.inf
        
        for move in self.game.get_all_valid_moves_for_current_player():
            
            game_copy = deepcopy(self.game)
            game_copy.make_move(*move)
            
            eval = self.minimax(game_copy, self.max_depth - 1, -math.inf, math.inf, False)
            if eval > best_eval:
                best_eval = eval
                best_move = move
        return best_move

    def minimax(self, game: Game, depth: int, alpha: float, beta: float, maximizing_player: bool):
        if depth == 0 or game.is_game_over():
            return self.evaluate(game)

        if maximizing_player:
            max_eval = -math.inf
            for move in game.get_all_valid_moves_for_current_player():
                game_copy = deepcopy(game)
                game_copy.make_move(*move)
                eval = self.minimax(game_copy, depth - 1, alpha, beta, False)
                max_eval = max(max_eval, eval)
                alpha = max(alpha, eval)
                if beta <= alpha:
                    break
            return max_eval
        else:
            min_eval = math.inf
            for move in game.get_all_valid_moves_for_current_player():
                game_copy = deepcopy(game)
                game_copy.make_move(*move)
                eval = self.minimax(game_copy, depth - 1, alpha, beta, True)
                min_eval = min(min_eval, eval)
                beta = min(beta, eval)
                if beta <= alpha:
                    break
            return min_eval

    def evaluate(self, game: Game):
        scores = game.get_scores()
        # The perspective of the original player (not the current player in the copy)
        original_player = self.game.current_player
        opponent = 2 if original_player == 1 else 1
        
        score_diff = scores[original_player] - scores[opponent]
        return score_diff
