from robot_base import fullbot

async def waelandremi():
    robot = fullbot()

    await robot.straight.drive(690,275)
    await robot.front_attach.run_angle(650,90)
    await robot.turn.Rtturn(90,250)
    await robot.front_attach.run_angle(250, 45)