from machine import Pin, I2C

i2c = I2C(1, sda=Pin(2), scl=Pin(3), freq=100000)
devices = i2c.scan()

if devices:
    for dev in devices:
        print("Found I2C device at address:", hex(dev))
else:
    print("No I2C devices found! Check wiring and power.")
