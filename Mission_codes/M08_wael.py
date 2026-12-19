from robot_base import fullbot

async def waelandremi():
    robot = fullbot()
    await robot.straight.drive(780,275)
    robot.front_attach.dc(-100)
    await robot.time.wait(300)
    robot.front_attach.stop()
'''    await robot.turn.Rtturn(45,250)
    await robot.front_attach.run_angle(250, 45)
    robot.straight.drive()'''