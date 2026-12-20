"""
Code MAIN
Functionality: Uses color sensor to create a 'secondary hub' that swaps code based on colors
Anything in () in comments is a note
THIS IS THE CODE WE RUN. RUNNED AFTER INSTANTIATING A BOT AND USING BOT.SECONDARY()
"""

#global level imports from pybricks
from pybricks.parameters import Color, Button, Icon
from pybricks.tools import wait, multitask, run_task
from robot_base import fullbot

#internal imports from missions (/Mission_codes)
from Mission_codes.M01_wael import wael
from Mission_codes.M02_mia import mia
from Mission_codes.M03_daphne import daphne
from Mission_codes.M06_teemo import teemo
from Mission_codes.M07_noahXremiXjiggle import noahXremiXjiggle
from Mission_codes.M08_wael import waelandremi
from Mission_codes.M09_miaxluke import miaxluke
from Mission_codes.M12_teemoXmia import teemoXmia
from Mission_codes.M13_khai import khai
from Mission_codes.M_UND_swapside import swapside


#extra import for music and sfx to work
from music import *

#class to select from all missions using color sensor
class mission_selector(fullbot):
    #class initialization with class variables 
    #   colorcode: dictionary of every color and what code and song goes with 
    #   numtolet: an array to index which letter to show based on index (slightly unnessacary, not true indexing of codes instead doing a raed through)
    def __init__(self):
        super().__init__()
        self.colorcode1 = {
            Color.RED: [daphne, haydn_104_opening],
            Color.YELLOW: [mia, haydn_104_opening],
            Color.DARK_GREY: [wael, haydn_104_opening],
            Color.WHITE: [teemoXmia, haydn_104_opening],
            Color.ORANGE: [teemo, ants_go_marching],
            Color.LIGHT_BLUE: [noahXremiXjiggle, final_countdown],
            #Color.NONE: [swapside, haydn_104_opening],
            #Color.NONE: [waelandremi, haydn_104_opening],
            Color.NONE: [miaxluke, haydn_104_opening],
            Color.LIGHT_GREY: [khai, haydn_104_opening]
        }
        self.colorcode2 = {
            Color.RED: [daphne, haydn_104_opening],
            Color.YELLOW: [mia, haydn_104_opening],
            Color.DARK_GREY: [wael, haydn_104_opening],
            Color.WHITE: [teemoXmia, haydn_104_opening],
            Color.ORANGE: [teemo, ants_go_marching],
            Color.LIGHT_BLUE: [noahXremiXjiggle, final_countdown],
            #Color.NONE: [swapside, haydn_104_opening],
            #Color.NONE: [waelandremi, haydn_104_opening],
            Color.NONE: [miaxluke, haydn_104_opening],
            Color.LIGHT_GREY: [khai, haydn_104_opening]
        }
        self.numtolet = [
            'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H',
            'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P',
            'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X',
            'Y', 'Z'
        ]

    #runs a mission mainly a helper function used inside colorrun just here for asyncronous usage
    async def _run_mission_task(self, mission_func):
        await mission_func()

    #acutall color picker, uses _run_mission_tak to run codes asyncronously. checks color -> looks up color in dictionary -> runs code
    def colorrun(self, colorread):
        print('running colorrun on color:', colorread)
        if colorread in self.colorcode1 or colorread in self.colorcode2:
            if self.mode == 1:
                mission_func = self.colorcode1[colorread][0]
                song = self.colorcode1[colorread][1]
                #this part is just a asyncronous task running both mission and song
                run_task(multitask(
                    self._run_mission_task(mission_func),
                    song.play_background(gap=50, loop=True),
                    race=True
                ))
                self.hub.speaker.beep(0,0)
            elif self.mode == 2:
                mission_func = self.colorcode2[colorread][0]
                song = self.colorcode2[colorread][1]
                #this part is just a asyncronous task running both mission and song
                run_task(multitask(
                    self._run_mission_task(mission_func),
                    song.play_background(gap=50, loop=True),
                    race=True
                ))
                self.hub.speaker.beep(0,0)

    #called secondary because secondary hub too complex for one line comment will explain through
    def secondary(self):
        print('starting second')
        #right_pressed is a flag to check is we have already pressed right (to prevent doublepress) (variable boolean to check for states and state based coding)
        right_pressed = False

        #infinite loop running our econdary hub all logic in here (right_pressed defined out so that there is less unnessasary operations)
        while True:
            #variable we use for colorpicking and checking always defined at top of the loop
            readcolor = self.sensor.color()
            
            #big block of conditionals that just pick character to display based on color
            if readcolor == Color.RED:
                self.hub.display.char(self.numtolet[0])
            elif readcolor == Color.LIGHT_BLUE:
                self.hub.display.char(self.numtolet[1])
            elif readcolor == Color.YELLOW:
                self.hub.display.char(self.numtolet[2])
            elif readcolor == Color.DARK_GREY:
                self.hub.display.char(self.numtolet[3])
            elif readcolor == Color.ORANGE:
                self.hub.display.char(self.numtolet[4])
            elif readcolor == Color.WHITE:
                self.hub.display.char(self.numtolet[5])
            elif readcolor == Color.LIGHT_GREY:
                self.hub.display.char(self.numtolet[6])
            elif readcolor == Color.NONE:
                self.hub.display.icon(Icon.ARROW_LEFT)
            else:
                #if there isnt a code associated
                self.hub.display.off()

            #variable checking state of button we check it in following conditionals .pressed returns array of buttons pressed
            pressed = self.hub.buttons.pressed()
            #if right is pressed and right isnt already pressed
            if Button.RIGHT in pressed and not right_pressed:
                #make flag true so that we can't doublepress
                right_pressed = True
                self.hub.speaker.beep(1500, 200)
                wait(125)
                #runs our code
                self.colorrun(readcolor)
            #if right button isnt being pressed set it false
            elif Button.RIGHT not in pressed:
                right_pressed = False

            readcolor = self.sensor.color()
            print(readcolor, self.sensor.hsv())
            wait(20)

#just runs code so that passing code doesnt cause accidental runs
if __name__ == "__main__":
    bot = mission_selector()
    bot.secondary()
