import sys
import time
import pygame
from model import Othello
from view import View, CELL_SIZE

class Controller:
    def __init__(self, player_b=None, player_w=None):
        pygame.init()
        pygame.display.set_caption("Othello")
        self.view = View()
        self.clock = pygame.time.Clock()
        self.players = {'B': player_b, 'W': player_w}
        self.reset()

    def reset(self):
        self.game = Othello()
        self.message = ""

    def draw(self):
        self.view.draw_board(self.game, self.players, self.message)

    def run(self):
        while True:
            if not self.game.is_terminal() and not self.game.get_valid_moves():
                skipped = 'Black' if self.game.current_player == 'B' else 'White'
                self.message = f"No moves! {skipped} skipped"
                self.game.pass_turn()

            active_agent = self.players[self.game.current_player]

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                    self.reset()
                    active_agent = self.players[self.game.current_player]

                if (event.type == pygame.MOUSEBUTTONDOWN
                        and active_agent is None
                        and not self.game.is_terminal()):
                    x, y = event.pos
                    row, col = y // CELL_SIZE, x // CELL_SIZE
                    if (row, col) in self.game.get_valid_moves():
                        self.game.make_move(row, col)
                        self.message = ""
                        active_agent = self.players[self.game.current_player]

            self.draw()
            
            if (active_agent is not None and not self.game.is_terminal()
                    and self.game.get_valid_moves()):
                pygame.time.wait(1500 if self.message else 500)
                start_time = time.perf_counter()
                move = active_agent.choose_move(self.game)
                elapsed_ms = (time.perf_counter() - start_time) * 1000
                self.game.make_move(*move)
                self.message = ""
                pygame.display.set_caption(
                    f"Nodes: {active_agent.nodes_visited} | Time: {elapsed_ms:.1f} ms")

            self.clock.tick(60)