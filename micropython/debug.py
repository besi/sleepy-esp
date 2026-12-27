from machine import Pin, UART
from time import sleep

uart = UART(2, baudrate=115200, tx=Pin(17), rx=Pin(16), timeout=5)

while True:
    while uart.any():    
        line = uart.readline()
        if line: print(line.decode().strip())
    sleep(.02)
