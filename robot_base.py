"""
COODE ROBOT BASE
Functionality: Holds a superclass that has all our robot movements plus color initializations/fine tunings
Anything in () in comments is a note
THIS IS WHAT GETS HANDED TO EVERY OTHER CODE SO THAT OUR BOT CAN MOVE
"""

#top level imports from pybricks
from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor
from pybricks.parameters import Port, Direction, Stop, Color
from pybricks.robotics import DriveBase
from pybricks.tools import wait

# Initialize Hub, Motors, and Sensors
hub = PrimeHub()
left_motor = Motor(Port.D, Direction.COUNTERCLOCKWISE)
right_motor = Motor(Port.C)
color_sensor = ColorSensor(Port.F)

front_attach = Motor(Port.E)
top_attach = Motor(Port.A)

# Boost max speed (deg/s) and acceleration (deg/s^2)
# Default speed limit is usually ~1000 deg/s; acceleration is ~2000 deg/s^2
front_attach.control.limits(speed=1500, acceleration=6000)
top_attach.control.limits(speed=1500, acceleration=6000)

drive_base = DriveBase(left_motor, right_motor, wheel_diameter=102, axle_track=120)
drive_base.use_gyro(True)

drive_base.distance_control.stall_tolerances(speed=20, time=100)

# 2. Allow the heading PID controller to build up power faster when pushing against resistance
drive_base.heading_control.pid(ki=2500)  # Default ki is around 1500–2000; higher = stronger push when stuck

#color fine tunings (to fix hsv misreads) any comment on them just notes what color they are reading
Color.RED = Color(h=354, s=96, v=46) #Color.MAGENTA Color(h=354, s=96, v=66)
Color.MAGENTA = Color(h=338, s=91, v=54) #Color.RED Color(h=339, s=93, v=39)
Color.ORANGE = Color(h=14, s=88, v=86)
Color.YELLOW = Color(h=42, s=78, v=74)
Color.LIGHT_BLUE = Color(h=196, s=89, v=81)
Color.WHITE = Color(h=160, s=5, v=95) #Color.WHITE Color(h=173, s=17, v=84)
Color.LIGHT_GREY = Color(h=191, s=36, v=55) # Color.LIGHT_GREY Color(h=191, s=36, v=55)
Color.DARK_GREY = Color(h=190, s=40, v=33)
Color.NONE = Color(h=0, s=0, v=0)

#tells our robot what colors it can read
color_sensor.detectable_colors([
    Color.RED,
    Color.LIGHT_BLUE,
    Color.YELLOW,
    Color.DARK_GREY,
    Color.ORANGE,
    Color.WHITE,
    Color.LIGHT_GREY,
    Color.NONE,
])

#superclass that holds all of our settingsd every movement class inheirits from it
class robot_base_class:
    mode = 1
    def __init__(self):
        self.hub = hub
        self.db = drive_base
        self.front_attach = front_attach
        self.top_attach = top_attach
        self.sensor = color_sensor
        self.trackwidth = 120

#our straight movements not a lot in here mainly just drive
class straight_base_class(robot_base_class):
    async def drive(self, dist, velo, wait=True):
        self.db.settings(straight_speed=abs(velo))
        if wait:
            await self.db.straight(dist, then=Stop.COAST)
        else:
            self.db.straight(dist, then=Stop.COAST, wait=False)

#used for pausing and stoping
class time_class(robot_base_class):
    def stop(self):
        self.db.stop()

    async def wait(self, duration):
        await wait(duration)

#our turn clas uses pybricks turn with fine tuned numbers absolute value backwards and wide turn set
class turn_base_class(robot_base_class):
    #ltt left tank turn pivot around center of our bot
    async def Ltturn(self, angle, velo, wait=True):
        self.db.settings(turn_rate=abs(velo))
        if wait:
            await self.db.turn(-angle)
        else:
            self.db.turn(-angle, wait=False)
    
    #rtt same as ltt but right
    async def Rtturn(self, angle, velo, wait=True):
        self.db.settings(turn_rate=abs(velo))
        if wait:
            await self.db.turn(angle)
        else:
            self.db.turn(angle, wait=False)
    
    #lwt left wide turn uses the curve function of pybricks plus some math we built to turn around a point
    async def Lwturn(self, radius, angle, velo):
        self.db.settings(straight_speed=abs(velo))
        await self.db.curve(abs(radius) + (self.trackwidth / 2), -angle)
    
    #rwt same as lwt but right
    async def Rwturn(self, radius, angle, velo):
        self.db.settings(straight_speed=abs(velo))
        await self.db.curve(abs(radius) + (self.trackwidth / 2), angle)

    #larct left arc turn uses a wideturn around 0 (the wheel of the bot)
    async def Larc_turn(self, angle, velo):
        await self.Lwturn(0, angle, velo)

    #rarct same as larct but right
    async def Rarc_turn(self, angle, velo):
        await self.Rwturn(0, angle, velo)

#instantiate a class inheiriting from our robot super with every movement in it has every functionality in it
class fullbot(robot_base_class):
    def __init__(self):
        super().__init__()
        self.straight = straight_base_class()
        self.turn = turn_base_class()
        self.time = time_class()
        self.mode = 1
