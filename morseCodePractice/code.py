import board
import neopixel
import digitalio
import time

morse = {
    "A":".-","B":"-...","C":"-.-.","D":"-..","E":".","F":"..-.","G":"--.",
    "H":"....","I":"..","J":".---","K":"-.-","L":".-..","M":"--","N":"-.",
    "O":"---","P":".--.","Q":"--.-","R":".-.","S":"...","T":"-","U":"..-","V":"...-",
    "W":".--","X":"-..-","Y":"-.--","Z":"--..","1":".----","2":"..---","3":"...--","4":"....-",
    "5":".....","6":"-....","7":"--...","8":"---..","9":"----.","10":"-----",
    }

message = "sos"

power = digitalio.DigitalInOut(board.NEOPIXEL_POWER)
power.direction = digitalio.Direction.OUTPUT
power.value = True  # turn on power to


pixel = neopixel.NeoPixel(board.NEOPIXEL, 1, brightness=0.1)

t = .12
dash = 3 * t
sym = t
char = 3 * t
space = 7 * t


while True:
    upperM = message.upper()
    
    for i in upperM:
        if i == " ":
            pixel[0] == (0, 0, 0)
            time.sleep(space)
        else:
            if i in morse:
                for j in morse[i]:
                    if j == ".":
                        pixel[0] = (255, 0, 0)
                        time.sleep(t)
                        pixel[0] = (0, 0, 0)
                        time.sleep(sym)
                    elif j == "-":
                        pixel[0] = (255, 0, 0)
                        time.sleep(dash)
                        pixel[0] = (0, 0, 0)
                        time.sleep(sym)
                        
                time.sleep(char)
    
    time.sleep(2)
