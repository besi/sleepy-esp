from time import sleep
from math import ceil
from machine import Pin, UART
from machine import SoftI2C
from hid_parser import Parser
from neopixel import NeoPixel
from random import random
from config import config

uart = UART(2, baudrate=115200, tx=Pin(17), rx=Pin(16), timeout=5)
brightness = 0
led = NeoPixel(Pin(config.neopixel_pin),config.neopixel_count)

max_brightness = 8 # Brightness can go up to 2^8-1 = 255

p = Parser()

text = ''

def log(file,text):
    with open(file, 'a') as pf:
        pf.write(text)

def setBrightness(delta = 0):
    global brightness
    brightness = min(brightness + delta,8)
    brightness = max(brightness, 0)
    v = 2 ** brightness -1
    r = ceil(v*config.red_correction)
    g = ceil(v*config.green_correction)
    b = ceil(v*config.blue_correction)
    led.fill((r,g,b))
    led.write()


setBrightness(0)


while True:
    try:
        while uart.any():
            line = uart.readline()
            if line:
                line = line.decode('utf-8').strip()
                p.put(line)
                s = p.read()
                s = s.replace('{SPACE}', ' ')
                if s=='{ESC}':
                    log('notes.txt', "\n" + text)
                    text = ''
                    brightness = 0
                    setBrightness()
                    s = ''
                elif s == '{F5}':
                    v = round(random())
                    brightness = max(1, brightness)
                    yes = v * (2 ** brightness-1)
                    no = (1-v) * (2 ** brightness-1)
                    led.fill((no,yes,0))
                    led.write()
                    s = ''
                elif s == '{BACKSPACE}':
                    s = ''
                    text = text[:-1]
                elif s == '{BRIGHTNESS_UP}':
                    setBrightness(+1)
                    s = ''
                elif s == '{BRIGHTNESS_DOWN}':
                    setBrightness(-1)
                    s = ''
                elif s == '{ENTER}':
                    log('notes.txt', "\n" + text)
                    print("")
                    s = ''
                    text = ''

                text += s
                print(s, end='')
        sleep(.2)

    except Exception as e:
        print(f"ERROR {e}")
        log("error.log",f"\nERROR {e} --- text: {text}")
        log('notes.txt', "\n" + text)

