# Sleepynotes for ESP

![](sleepy-esp.png)

Take sleepy notes without looking at a screen.

## Pinout of the Micropython ESP

| Function            | GPIO |
|:--------------------|-----:|
| HID UART RX         | 16   |
| HID UART TX         | 17   |
| Neopixel**          |13,26 |
| Wireless Button A   |  2   |
| Wireless Button B   | 19   |
| Wireless Button C   |  4   |
| Wireless Button D   | 18   |
| Wireless Button Any | 32   |
| I2C SDA             | 14   |
| I2C SCL             | 33   |
| SPI CS              | 21   |
| SPI CLK             | 25   |
| SPI MOSI            | 22   |
| SPI MISO            | 27   |
| LDR                 | 35   |
| Button 1            | 26   |
| Button 2            | 36   |

** Square and round respectively

## Hardware versions

The round version utilises a RGB Neopixel Shield ontop of the ESP32.

![](pcb/round.png)


The square pcb has the Neopixels mounted on the underside which is facing upwards.

![](pcb/square.png)



## Architecture

At the time of writing there does not seem to be a way of implementing a HID host via Bluetooth so the project is split up into two parts:

### A) Bluetooth HID

This part is written in the native Espressif IDF environment using IDF Version 6.1.
First a connection to a bluetooth keyboard is established. If the keyboard is named "Sleepynotes" the connection should be established automatically.

Once the pairing is done the HID messages received from the keyboard are read and sent via UART in the following format (spelling out 'Hello'):

```
HID-00-00-00-00-00-00-00-00
HID-02-00-00-00-00-00-00-00
HID-02-00-0b-00-00-00-00-00
HID-02-00-00-00-00-00-00-00
HID-00-00-00-00-00-00-00-00
HID-00-00-08-00-00-00-00-00
HID-00-00-00-00-00-00-00-00
HID-00-00-0f-00-00-00-00-00
HID-00-00-00-00-00-00-00-00
HID-00-00-0f-00-00-00-00-00
HID-00-00-00-00-00-00-00-00
HID-00-00-12-00-00-00-00-00
```

Since the ease of development is relatively low due to long compile times and old school C programming. This part is kept as simple as possible, moving more complexity to the second part of the application.

To flash the program onto an ESP32 board the following steps are required:

```bash
cd idf/
get_idf # Activate the IDF environment
idf.py build flash monitor
```

The ESP-IDF framework needs to be installed on the system (such as ~/esp-idf).

### B) Notetaking

This part is written in Micropython and the HID messages are decoded and interpreted. Any on-board peripherals such as RGB-LEDs etc. are managed by this part of the project.


## Development

Testing the code

    cd micropython
    python -m unittest discover
