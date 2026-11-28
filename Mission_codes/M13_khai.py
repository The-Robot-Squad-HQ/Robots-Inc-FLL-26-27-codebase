from robot_base import fullbot

async def khai():
    robot = fullbot()
    robot.front_attach.run_target(5000, 0)
    await robot.straight.drive(500, 1000)
    await robot.straight.drive(-350, 500)
     #500 forward then 350 backward