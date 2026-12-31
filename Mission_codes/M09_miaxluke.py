#___________________________________________________________________________
from robot_base import fullbot

#updating speeds on this code (all turns preserve original speeds for accuracy)
async def miaxluke():
  robot = fullbot()
  await robot.straight.drive(810, 500) #250->500 for all drives
  await robot.turn.Ltturn(25, 250)
  await robot.straight.drive(70, 500)
  await robot.front_attach.run_angle(350, -60) #250->350 for all runangles
  await robot.front_attach.run_angle(350, 60)
  await robot.straight.drive(-10, 500)
  await robot.turn.Ltturn(-25, 250)
  await robot.straight.drive(-810, 500)
#___________________________________________________________________________