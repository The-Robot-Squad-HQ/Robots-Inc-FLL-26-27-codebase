#___________________________________________________________________________
from robot_base import fullbot

async def miaxluke():
  robot = fullbot()
    #code here
  await robot.straight.drive(960, 250)
  await robot.turn.ltturn(90, 250)
  await robot.straight.drive(10, 250)
  await robot.front_attach.run_angle(500, 200)
  await robot.front_attach.run_angle(-500, 200)
  await robot.straight.drive(-10, 250)
  await robot.turn.ltturn(-25, 250)
  await robot.straight.drive(-960, 250)
#___________________________________________________________________________