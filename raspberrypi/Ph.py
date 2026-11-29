import time
import os
import glob
import board
import busio
from adafruit_ads1x15 import ADS1115, AnalogIn, ads1x15

i2c = busio.I2C(board.SCL, board.SDA)
ads = ADS1115(i2c)
ph_chan = AnalogIn(ads, ads1x15.Pin.A1)
ph_voltage = ph_chan.voltage
ph_raw = ph_chan.value
Voltage_ph8 = 0.38

ph = 8 + ((Voltage_ph7 - ph_voltage) / 0.186)

print(ph, ph_voltage)
