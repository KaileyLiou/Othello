import asyncio
import pygame 
from controller import Controller
from agent import MinimaxBot, RandomBot

async def main():
    app = Controller(player_b=None, player_w=MinimaxBot(depth=3))

    # app = Controller(player_b=MinimaxBot(depth=3), player_w=RandomBot())

    await app.run()


asyncio.run(main())