from time import sleep

from machine import Pin, UART
from machine import SoftI2C
from hid_parser import Parser
from neopixel import NeoPixel

import ssd1306

uart = UART(1, baudrate=115200, tx=Pin(6), rx=Pin(5), timeout=3)
brightness = 0
i2c = SoftI2C(scl=Pin(10), sda=Pin(8))
led = NeoPixel(Pin(7),1) # GRB

oled_width = 128
oled_height = 64
oled = None
try:
    oled = ssd1306.SSD1306_I2C(oled_width, oled_height, i2c, addr=61)
except Exception:
    pass
brightness = 0
max_brightness = 8

p = Parser()
debug = False

while debug:
    while uart.any():    
        line = uart.readline()
        if line: print(line.decode().strip())
    sleep(.01)

text = ''
row = 0
row_height = 9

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

def display(text='', row=0, clear = False):
    global oled
    if oled:
        if clear:
            oled.fill(0)
            
        oled.text(text, 0, row)
        oled.show()

setBrightness(0)

display('Welcome',0)
sleep(0.5)
display(clear=True)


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
                    row = 0
                    display(clear=True)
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
                    row += row_height

                text += s
                display(text,row)
                print(s, end='')
        sleep(.2)

    except Exception as e:
        print(f"ERROR {e}")
        log("error.log",f"\nERROR {e} --- text: {text}")
        log('notes.txt', "\n" + text)

