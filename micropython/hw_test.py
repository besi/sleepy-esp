### BME280
# import mip
# mip.install("github:robert-hh/BME280")

from machine import I2C, Pin
import bme280_float as bme280
from time import sleep

i2c = I2C(0, sda=Pin(14), scl=Pin(33))
bme = bme280.BME280(i2c=i2c)

while True:
    print(bme.values)


### Neopixel
from machine import Pin
from neopixel import NeoPixel
from time import sleep, ticks_ms, ticks_us
np = NeoPixel(Pin(13, Pin.OUT),1)

while False:
    b = 11
    np.fill((ticks_us()%b,ticks_ms()%b,(ticks_ms()+ticks_us())%b))
    np.write()
    print('np')
    sleep(.05)


### LDR

from machine import ADC, Pin
from time import sleep
adc = ADC(Pin(35))

while False:
    print(adc.read())
    sleep(.2)


### Wireless button rx480
from machine import Pin
from time import sleep

p1 = Pin(2, Pin.IN)
p2 = Pin(0, Pin.IN)
p3 = Pin(4, Pin.IN)
p4 = Pin(12, Pin.IN)
p5 = Pin(32, Pin.IN)

while False:
    print(f"A={p1()}, B={p2()}, C={p3()}, D={p4()}, ANY={p5()}")
    sleep(.2)

### SD CARD

from machine import SoftSPI, Pin, SDCard
import os

sd = SDCard(slot=2, sck=25, miso=27, mosi=22, cs=21)

os.mount(sd, "/sd")  # mount
print(os.listdir('/sd'))
os.umount('/sd')
sd.deinit()
