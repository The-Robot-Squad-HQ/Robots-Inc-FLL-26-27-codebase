#___________________________________________________________________________
from robot_base import fullbot

async def teemoXmia():
    robot = fullbot()
    await robot.straight.drive(700, 400)
    await robot.turn.Rwturn(210, 15, 200)
    await robot.turn.Rtturn(30, 200)
#___________________________________________________________________________