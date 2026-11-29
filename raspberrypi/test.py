import time
import board
import busio
import logging
import adafruit_ads1x15.ads1115 as ADS
from adafruit_ads1x15.analog_in import AnalogIn
import glob
from datetime import datetime
import csv
import os

# --- 1. Initialize I2C and ADS1115 ADC ---
i2c = busio.I2C(board.SCL, board.SDA)
ads = ADS.ADS1115(i2c)

# Analog Input Channels on ADS1115 (Using integers 0, 1, 2)
chan_do = AnalogIn(ads, 0) # A0: Dissolved Oxygen
chan_ph = AnalogIn(ads, 1) # A1: pH Sensor
chan_turbidity = AnalogIn(ads, 2) # A2: Turbidity Sensor

# pH Calibration Offset (Adjust this number up or down if neutral water shifts)
PH_OFFSET = 5

#file setup
csv_filename = "water_quality_log.csv"

#check if file aredy exists
file_exists = os.path.isfile(csv_filename)
with open(csv_filename, mode='a', newline='') as f:
	writer = csv.writer(f)
	if not file_exists:
		writer.writerow(["Timestamp", "Temp_C", "Temp_F", "Dissolved_O2_mg_L", "pH_Level", "Turbidity_Percent",])

# --- 2. DS18B20 Temperature Sensor Setup ---
base_dir = '/sys/bus/w1/devices/'
device_folder = glob.glob(base_dir + '28*')

def read_temp_raw():
	if not device_folder:
		return None
	device_file = device_folder[0] + '/w1_slave'
	with open(device_file, 'r') as f:
		return f.readlines()

def read_temp():
	lines = read_temp_raw()
	if not lines or lines[0].strip()[-3:] != 'YES':
		return None, None

	equals_pos = lines[1].find('t=')
	if equals_pos != -1:
		temp_string = lines[1][equals_pos+2:]
		temp_c = float(temp_string) / 1000.0
		temp_f = (temp_c * 9.0 / 5.0) + 32.0
		return temp_c, temp_f
	return None, None

# --- 3. Main Sensor Loop ---
print(f"Starting Data Logging to '{csv_filename}' (Press Ctrl+C to stop)...")
print("-" * 55)


try:
	while True:
# Generate the current date and time stamp
		timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# Read Temperature (Celsius & Fahrenheit)
		temp_c, temp_f = read_temp()

# Read Voltages from ADS1115
		volts_do = chan_do.voltage
		volts_ph = chan_ph.voltage
		volts_turb = chan_turbidity.voltage

# Clean Calculations & Scaled Values
# Turbidity: Inverted scale so 0% = clear, 100% = cloudy
		turbidity_percent = max(0.0, min(100.0, ((4.5 - volts_turb) / 4.5) * 100.0))

# pH calculation with calibration offset and 0-14 boundary clamping
		raw_ph = (3.5 * volts_ph) + PH_OFFSET
		ph_value = max(0.0, min(14.0, raw_ph))

# Dissolved Oxygen estimated scaling (approximate mg/L based on voltage)
		do_mg_l = max(0.0, volts_do * 4.0)

#format vals for savinf
		c_val = f"{temp_c:.2f}" if temp_c is not None else "N/A"
		f_val = f"{temp_f:.2f}" if temp_f is not None else "N/A"
		do_val = f"{do_mg_l:.2f}"
		ph_val = f"{ph_value:.2f}"
		turb_val = f"{turbidity_percent:.1f}"

#formats saving nacly
		log_line = f"Time: {timestamp} | Temp: {c_val} / {f_val} | DO: {do_val} | pH: {ph_val} | Turbidity: {turb_val}\n"

#write data on sd card
		with open(csv_filename, mode='a') as f:
			f.write(log_line)
			

# Print Streamlined Output with Timestamp
		print(f"Time 		: {timestamp}")
		if temp_c is not None:
			print(f"Temperature : {temp_c:.2f}°C / {temp_f:.2f}°F")
		else:
			print("Temperature : Sensor error")

		print(f"Dissolved O2: {do_mg_l:.2f} mg/L")
		print(f"pH Level	: {ph_value:.2f}")
		print(f"Turbidity 	: {turbidity_percent:.1f}%")
		print(f"[Saved to {csv_filename}]")
		print("-" * 55)

		time.sleep(2)
		
		

except KeyboardInterrupt:
	
	print("\nProgram stopped by user.")
