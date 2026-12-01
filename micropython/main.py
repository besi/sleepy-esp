from time import sleep

from machine import Pin, UART
from machine import SoftI2C
from hid_parser import Parser
from neopixel import NeoPixel

uart = UART(2, baudrate=115200, tx=Pin(17), rx=Pin(16), timeout=5)
brightness = 0
led = NeoPixel(Pin(13),2) # GRB

max_brightness = 8

p = Parser()
debug = False

while debug:
    while uart.any():    
        line = uart.readline()
        if line: print(line.decode().strip())
    sleep(.01)

text = ''

def log(file,text):
    with open(file, 'a') as pf:
        pf.write(text)

def setBrightness(delta):
    global brightness
    brightness = min(brightness + delta,8)
    brightness = max(brightness, 0)
    v = (brightness * 255) // max_brightness
    led.fill((int(v*.6), v, int(v*.15)))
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

