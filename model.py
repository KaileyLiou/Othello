N = 8

DIRECTIONS = [(-1, -1), (-1, 0), (-1, 1),
              (0, -1),           (0, 1),
              (1, -1),  (1, 0),  (1, 1)]

class Othello:
    def __init__(self):
        self.board = [[' ' for _ in range(N)] for _ in range(N)]
        self.board[3][3] = self.board[4][4] = 'W'
        self.board[3][4] = self.board[4][3] = 'B'
        self.current_player = 'B'

    def opponent(self, player: str) -> str:
        return 'W' if player == 'B' else 'B'

    def _in_bounds(self, r: int, c: int) -> bool:
        return 0 <= r < N and 0 <= c < N

    def _get_flips_in_direction(self, r, c, dr, dc, player):
        flips = []
        curr_r, curr_c = r + dr, c + dc

        while self._in_bounds(curr_r, curr_c):
            cell = self.board[curr_r][curr_c]
            if cell == ' ':
                return []
            elif cell == self.opponent(player):
                flips.append((curr_r, curr_c))
                curr_r += dr
                curr_c += dc
            else:
                return flips
        return []

    def get_flips(self, r: int, c: int, player: str) -> list[tuple[int, int]]:
        if self.board[r][c] != ' ':
            return []
        flips = []
        for dr, dc in DIRECTIONS:
            flips += self._get_flips_in_direction(r, c, dr, dc, player)
        return flips

    def get_valid_moves(self, player: str | None = None) -> list[tuple[int, int]]:
        player = player or self.current_player
        return [
            (r, c)
            for r in range(N)
            for c in range(N)
            if self.get_flips(r, c, player)
        ]

    def make_move(self, row: int, col: int) -> None:
        flips = self.get_flips(row, col, self.current_player)
        if not flips:
            raise ValueError(f"Illegal move at ({row}, {col})")
        self.board[row][col] = self.current_player
        for fr, fc in flips:
            self.board[fr][fc] = self.current_player
        self.current_player = self.opponent(self.current_player)

    def pass_turn(self) -> None:
        self.current_player = self.opponent(self.current_player)

    def clone(self) -> "Othello":
        g = Othello()
        g.board = [row[:] for row in self.board]
        g.current_player = self.current_player
        return g

    def count(self, player: str) -> int:
        return sum(row.count(player) for row in self.board)

    def check_winner(self) -> str | None:
        black = self.count('B')
        white = self.count('W')
        if black > white:
            return 'B'
        if white > black:
            return 'W'
        return None

    def is_terminal(self) -> bool:
        return len(self.get_valid_moves('B')) == 0 and len(self.get_valid_moves('W')) == 0