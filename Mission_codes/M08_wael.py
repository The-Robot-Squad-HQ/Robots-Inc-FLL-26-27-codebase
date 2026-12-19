from robot_base import fullbot

async def waelandremi():
    robot = fullbot()
    await robot.straight.drive(780,275)
    await robot.front_attach.run_angle(1500,-130)
'''    await robot.turn.Rtturn(45,250)
    await robot.front_attach.run_angle(250, 45)
    robot.straight.drive()'''