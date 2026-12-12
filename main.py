from controller import Controller
from agent import MinimaxBot, RandomBot

app = Controller(player_b=None, player_w=MinimaxBot(depth=4))

# app = Controller(player_b=MinimaxBot(depth=4), player_w=RandomBot())

app.run()