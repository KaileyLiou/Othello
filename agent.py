import math
import random
from model import N, Othello

WEIGHT_MATRIX = [
    [ 100, -20, 10,  5,  5, 10, -20, 100],
    [ -20, -50, -2, -2, -2, -2, -50, -20],
    [  10,  -2,  1,  1,  1,  1,  -2,  10],
    [   5,  -2,  1,  0,  0,  1,  -2,   5],
    [   5,  -2,  1,  0,  0,  1,  -2,   5],
    [  10,  -2,  1,  1,  1,  1,  -2,  10],
    [ -20, -50, -2, -2, -2, -2, -50, -20],
    [ 100, -20, 10,  5,  5, 10, -20, 100],
]

class RandomBot:
    def __init__(self, name: str = "RandomBot"):
        self.name = name
        self.nodes_visited = 1

    def choose_move(self, game: Othello) -> tuple[int, int]:
        return random.choice(game.get_valid_moves())


class MinimaxBot:
    def __init__(self, name: str = "MinimaxBot", depth: int = 3):
        self.name = name
        self.depth = depth
        self.nodes_visited = 0

    def choose_move(self, game: Othello) -> tuple[int, int]:
        self.nodes_visited = 0
        ai_mark = game.current_player
        best_score = -math.inf
        best_move = None

        for move in game.get_valid_moves():
            child = game.clone()
            child.make_move(*move)
            score = self._minimax(child, self.depth - 1, best_score, math.inf, False, ai_mark)

            if score > best_score:
                best_score = score
                best_move = move

        return best_move


    def evaluate(self, game: Othello, ai_mark: str) -> int:
        if game.is_terminal():
            winner = game.check_winner()
            if winner is None:
                return 0
            return 10000 if winner == ai_mark else -10000

        score = 0
        for r in range(N):
            for c in range(N):
                if game.board[r][c] == ai_mark:
                    score += WEIGHT_MATRIX[r][c]
                elif game.board[r][c] != ' ':
                    score -= WEIGHT_MATRIX[r][c]
        return score


    def _minimax(self, game, depth, alpha, beta, is_maximizing, ai_mark):
        self.nodes_visited += 1

        if depth == 0 or game.is_terminal():
            return self.evaluate(game, ai_mark)

        valid_moves = game.get_valid_moves()
        if not valid_moves: # forced pass
            child = game.clone()
            child.pass_turn()
            return self._minimax(child, depth - 1, alpha, beta, not is_maximizing, ai_mark)

        best = -math.inf if is_maximizing else math.inf
        for move in valid_moves:
            child = game.clone()
            child.make_move(*move)
            score = self._minimax(child, depth - 1, alpha, beta, not is_maximizing, ai_mark)

            if is_maximizing:
                best = max(best, score)
                alpha = max(alpha, score)
            else:
                best = min(best, score)
                beta = min(beta, score)

            if beta <= alpha: # alpha-beta pruning
                break
        return best