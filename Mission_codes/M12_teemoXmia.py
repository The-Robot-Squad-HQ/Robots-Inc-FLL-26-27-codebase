#___________________________________________________________________________
from robot_base import fullbot

async def teemoXmiaXkhai():
    robot = fullbot()
    await robot.straight.drive(620, 400)
    await robot.turn.Rwturn(180, 40, 200)
    await robot.turn.Rtturn(30, 200)
    await robot.turn.Ltturn(30, 200)
    await robot.turn.Lwturn(180, 40, -200)
    await robot.straight.drive(-620, 400)   
   
#___________________________________________________________________________