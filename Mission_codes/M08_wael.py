from robot_base import fullbot

async def waelandremi():
    robot = fullbot()
    await robot.front_attach.run_angle(780,90)
    await robot.straight.drive(690,275)
    await robot.front_attach.run_angle(1500,-90)
    await robot.turn.Rtturn(45,250)
    await robot.front_attach.run_angle(250, 45)
    robot.straight.drive()