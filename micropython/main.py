from time import sleep
from math import ceil
from machine import Pin, UART, ADC
from machine import SoftI2C
from machine import reset
from hid_parser import Parser
from neopixel import NeoPixel
from random import random
from config import config
import gc

uart = UART(2, baudrate=115200, tx=Pin(17), rx=Pin(16), timeout=5)
led = NeoPixel(Pin(config.neopixel_pin),config.neopixel_count)
ldr = ADC(config.ldr_pin)

brightness = 0

max_brightness = 8 # Brightness can go up to 2^8-1 = 255

p = Parser()

text = ''


def reset_esp():
    print("FORCE RESET")
    led.fill((128,0,0))
    led.write()
    reset()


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

def ambientBrightness():
    return max(2,4 - int(min(500/((ldr.read()+1)),4)))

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
                if len(text) > 100:
                    log('notes.txt', text)
                    text = ''
                    gc.collect()
                    print("Saving to disk...")
                if s=='{ESC}' :
                    log('notes.txt', "\n" + text)
                    text = ''
                    brightness = 0
                    setBrightness()
                    s = ''
                elif '{EJECT}' in s:
                    v = round(random())
                    brightness = max(ambientBrightness(), brightness)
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
                    s = ''
                    text = ''
                    gc.collect()

                text += s
        sleep(.2)
    except MemoryError as e:
        gc.collect()
        log('notes.txt', "\n" + text)
        log("error.log",f"\nERROR {e} --- text: {text[0:20]}...")

        template = "An exception of type {0} occurred. Arguments:\n{1!r}"
        message = template.format(type(e).__name__, e.args)
        print(message)
        reset_esp() # can't recover from the excption so reset the device

    except Exception as e:
        print(f"ERROR {e}")
        log("error.log",f"\nERROR {e} --- text: {text[0:20]}...")
        log('notes.txt', "\n" + text)
