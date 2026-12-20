#___________________________________________________________________________
from robot_base import fullbot

async def miaxluke():
  robot = fullbot()
    #code here
  await robot.straight.drive(810, 250)
  await robot.turn.Ltturn(20, 250)
  await robot.straight.drive(30, 250)
  await robot.front_attach.run_angle(-500, 200)
  await robot.front_attach.run_angle(500, 200)
  await robot.straight.drive(-10, 250)
  await robot.turn.Ltturn(-25, 250)
  await robot.straight.drive(-810, 250)
#___________________________________________________________________________