#######import statements######
from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch
import sys
#defines the variables


hub = PrimeHub()
#print(hub.system.info['name']), this was used to find which robot was which
#defines the ports
left_motor = Motor(Port.C, Direction.COUNTERCLOCKWISE)
right_motor = Motor(Port.B)
back_arm = Motor(Port.A)
front_arm = Motor(Port.D)
#Defining the drive base and telling it to not use the gyro
dB = DriveBase(left_motor,right_motor, wheel_diameter=54, axle_track=80)
dB.use_gyro(False)
#resets the heading
hub.imu.reset_heading(0)
dB.settings(200,550,50,150) #maxspeed, stspeed, accel, turn rate  

def calibrate_arm_back_up():
    back_arm.run_until_stalled(700,then=Stop.COAST,duty_limit=35)
    # turn arm back up N degrees
    #back_arm.run_angle(700,360)
    return

def calibrate_arm_back_down():
    back_arm.run_until_stalled(700,then=Stop.COAST,duty_limit=35)
    back_arm.reset_angle(0)
    # turn arm back down N degrees
    #back_arm.run_angle(700,360)
    return

def calibrate_arm_front_down():
    front_arm.run_until_stalled(-700,then=Stop.COAST,duty_limit=35)
    front_arm.reset_angle()
    return

def calibrate_arm_front_up():
    front_arm.run_until_stalled(700,then=Stop.COAST,duty_limit=35)
    return

#calibrates the gyro
launch_start(10)

#mission 5 reaching root
# adjustment
x = 150
y = 795 # was 775
import math
math.sqrt
r1 = 100
r2 = math.sqrt(2*(x*x))
r3 = y - r1 - x

print (r1,r2,r3)
# angle adjustment
a = -35
calibrate_arm_back_down()#calibrate
back_arm.run_target(500,-87+a)#move arm up
dB.straight(-r1)# first straight
dB.turn(45)# turn to get into the root 
dB.straight(-r2)#drive in
dB.turn(-45)#turn back
dB.straight(-r3)#final drive to root

dB.turn(-20)#turn away from root
back_arm.run_target(500,16+a)#arm down
back_arm.run_target(500,12+a)#arm up a little
dB.turn(25)# turn into root
#dB.straight(25)
back_arm.run_target(600,-87+a)
dB.settings(straight_speed=800)
dB.straight(750)#go home5