#___________________________________________________________________________
from robot_base import fullbot

async def swapside():
    robot = fullbot()
    robot.front_attach.run_target(5000,50)
    await robot.straight.drive(1900, 500)
    robot_base_class.mode = 2 if robot_base_class.mode == 1 else 1
#___________________________________________________________________________