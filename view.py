import pygame
from model import N

WIDTH, HEIGHT = 640, 640
CELL_SIZE = WIDTH // N
BG_COLOR = (34, 139, 34)
LINE_COLOR = (20, 90, 20)
B_COLOR = (0, 0, 0)
W_COLOR = (255, 255, 255)
HINT_COLOR = (20, 100, 20)
BAR = 50

class View:
    def __init__(self):
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT + BAR))
        self.font = pygame.font.SysFont(None, 28)

    def draw_board(self, game, players, message):
        self.screen.fill(BG_COLOR)
        for i in range(1, N):
            pygame.draw.line(self.screen, LINE_COLOR, (0, i * CELL_SIZE), (WIDTH, i * CELL_SIZE), 4)
            pygame.draw.line(self.screen, LINE_COLOR, (i * CELL_SIZE, 0), (i * CELL_SIZE, HEIGHT), 4)


        for r in range(N):
            for c in range(N):
                mark = game.board[r][c]
                center_x = c * CELL_SIZE + CELL_SIZE // 2
                center_y = r * CELL_SIZE + CELL_SIZE // 2

                if mark == 'B':
                    pygame.draw.circle(self.screen, B_COLOR, (center_x, center_y), CELL_SIZE // 2 - 6)
                elif mark == 'W':
                    pygame.draw.circle(self.screen, W_COLOR, (center_x, center_y), CELL_SIZE // 2 - 6)


        if players[game.current_player] is None and not game.is_terminal():
            for (r, c) in game.get_valid_moves():
                center_x = c * CELL_SIZE + CELL_SIZE // 2
                center_y = r * CELL_SIZE + CELL_SIZE // 2
                pygame.draw.circle(self.screen, HINT_COLOR, (center_x, center_y), 8)

        names = {'B': 'Black', 'W': 'White'}
        if game.is_terminal():
            winner = game.check_winner()
            status = f"{names[winner]} wins! (R = restart)" if winner else "Tie! (R = restart)"
        else:
            status = f"{names[game.current_player]}'s turn. {message}"
        text = f"Black: {game.count('B')} | White: {game.count('W')}   {status}"
        pygame.draw.rect(self.screen, (30, 30, 30), (0, HEIGHT, WIDTH, BAR))
        self.screen.blit(self.font.render(text, True, W_COLOR), (10, HEIGHT + 16))
        pygame.display.flip()