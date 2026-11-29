import time
import board
import busio
from adafruit_ads1x15 import ADS1115, AnalogIn, ads1x15 

i2c = board.I2C()

#i2c = busio.I2C(board.SCL, board.SDA)

ads = ADS1115(i2c)


