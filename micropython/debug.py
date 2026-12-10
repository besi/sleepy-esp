while True:
    while uart.any():    
        line = uart.readline()
        if line: print(line.decode().strip())
    sleep(.02)
