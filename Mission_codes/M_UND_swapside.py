#___________________________________________________________________________
from robot_base import fullbot

async def swapside():
    robot = fullbot()
    robot.front_attach.run_target(5000,50)
    await robot.straight.drive(1900, 500)
    robot.mode = 2
#___________________________________________________________________________