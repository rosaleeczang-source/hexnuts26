#######import statements######
from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch, multitask, run_task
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

#starting display setings
hub.light.on(Color.RED * 5000)
hub.display.orientation(Side.BOTTOM)

#### Motion helpers ####
def check_abort():
    class Abort(Exception):
        pass
    
    ABORT_BUTTON = Button.CENTER

    def check_abort():
        if ABORT_BUTTON in hub.buttons.pressed():
            raise Abort()
    
    def wait_for_release():
        while hub.buttons.pressed():
            wait(10)

def wait_until_done(*things):
    """Wait until every moter / drive base base given has finised its move."""
    while not all(t.done() for t in things):
        check_abort()
        wait(10)

def sleep(ms):
    """use this insted of whait() inside missions."""
    timer = StopWatch()
    while timer.time() < ms:
        check_abort
        wait(10)

def straight(mm):
    dB.straight(mm, wait=False)
    wait_until_done(dB)

def turn(deg):
    dB.turn(deg, wait=False)
    wait_until_done(dB)

def arc(radius, angle):
    dB.arc(radius, angle, wait=False)
    wait_until_done(dB)

def arm(mtoter, speed, angle):
    motor.run_target(speed, angle, wait=False)
    wait_until_done(motor)

def straight_with_arm(mm, motor, speed, angle):
    """drive and move moter at same time"""
    moter.run_target(speed, angle, wait=False)
    dB.straight(mm, wait=False)
    wait_until_done(dB, motor)

def turn_with_arm(deg, motor, speed, angle):
    moter.run_target(speed, angle, wait=False)
    dB.turn(deg, wait=False)

def launch_start(distance,heading=0):
    dB.use_gyro(False)
    dB.straight(distance)
    dB.use_gyro(True)
    dB.reset(0)
    return

async def main_calibrate_f():
  await front_arm.run_until_stalled(-300,then=Stop.COAST,duty_limit=35)
  front_arm.reset_angle(0)

async def main_calibrate_b():
  await back_arm.run_until_stalled(200,then=Stop.COAST,duty_limit=40)
  back_arm.reset_angle(0)

async def main_calibrate():
    await multitask(
        main_calibrate_b(),
        main_calibrate_f(),
    )
    print("calibrated")

def calibrate_arm_back_up():
    back_arm.run_until_stalled(7000,then=Stop.COAST,duty_limit=40)
    #back_arm.reset_angle(0)
    # turn arm back up N degrees
    #back_arm.run_angle(700,360)
    return

def calibrate_arm_back_down():
    back_arm.run_until_stalled(-700,then=Stop.COAST,duty_limit=35)
    # turn arm back down N degrees
    #back_arm.run_angle(700,360)
    return

def calibrate_arm_front_down():
    front_arm.run_until_stalled(-700,then=Stop.COAST,duty_limit=35)
    #front_arm.reset_angle(0)
    return

def calibrate_arm_front_up():
    front_arm.run_until_stalled(700,then=Stop.COAST,duty_limit=35)
    return

#Defining the missions
#run1
def run1():
    return

def mission_2():
    # Mission 2, Alex here
    #alexes says red home, the protruding left beam lined up 6 blocks from the bottom, 8 blocks from the corner on the x axis
    dB.settings(straight_speed=900,straight_acceleration=900,turn_rate=500,turn_acceleration=400) #speed, str accel, turn , turn accel
    #dB.settings(900,900,200,250)
    launch_start(-10)
    dB.use_gyro(True)
    dB.straight(30)
    dB.turn(44) # turning to face mission
    #calibrate_arm_front_down()
    front_arm.run_target(400, 75, wait=False) # set initial arm position, was 100 
    #front_arm.run_target(400, 100,wait=False)
    #wait(0.1)
    #print('1',front_arm.angle()) 
    dB.straight(375,wait=True) # drive to mission
    
    
    #front_arm.run_angle(400, 70) # lift seed pod
    print('2',front_arm.angle()) 
    front_arm.run_target(400, 150) #was 144
    dB.straight(-80) # pull 1st seed out
    #front_arm.run_angle(400, 20)# lift seeds]
    print('3',front_arm.angle()) 
    front_arm.run_target(400, 165)
    dB.straight(50) # move under all seeds
    #front_arm.run_angle(400, 25)# lift seeds]
    print('4',front_arm.angle()) 
    front_arm.run_target(400, 188)
    dB.settings(straight_speed=400)# sets to super speed
    dB.settings(turn_rate=500)
    dB.straight(-140)# back to home + pull off seeds was -430, -375,-360
    dB.turn(-180) # get funal in home
    dB.straight(100)
    #dB.straight(-15)
    #dB.stop()
    dB.use_gyro(False)
    return

def mission_6():
    #Mission 6, Markos here
    #calibrate_arm_front()
    dB.straight(40)
    dB.straight(-10)
    dB.turn(110)
    dB.straight(152.4)
    dB.settings(50,550,50,150) #maxspeed, stspeed, accel, turn rate 
    dB.turn(17)
    dB.straight(187.2)
    dB.turn(8)
    return
#addilynns good code
def mission_11():
    dB.settings(straight_speed=300,straight_acceleration=550,turn_acceleration=70,turn_rate=350)
    dB.use_gyro(True)
    dB.straight(-95)
    dB.turn(85)
    dB.straight(8.5*25.4)
    dB.turn(-45)
    dB.straight(5*25.4)   
    dB.turn(60)
    dB.straight(22*25.4,wait=False)
    test()
    dB.use_gyro(False)
    front_arm.stop()
    #back_arm.turn()
    return

def run7():
    #line up bumper 2 thike line but 1 line towords forest elder
    dB.settings(straight_speed=900,straight_acceleration=900,turn_acceleration=100,turn_rate=100)
    dB.straight(-1700)


def test():
    wait(750)
    calibrate_arm_back_up()
    back_arm.run_angle(speed=700,rotation_angle=-170,then=Stop.HOLD)
    front_arm.run_angle(speed=800,rotation_angle=70)

#Mission 3, rosa here
#using hexnut
#Red base, grey arm bracket lines up with sixth square, back lines up with corner block
def mission_3():
#using long wings on the front arm to hit my mission :)
    front_arm.run_target(300,305)#speed , angle
    dB.settings(straight_speed=200)
    #raise arm 345
    dB.straight(130)
    #hitting
    front_arm.run_angle(-570,180) #210
    dB.straight(-30)
    front_arm.run_angle(-200,70)
    dB.straight(-90)
    #first flip
    front_arm.run_angle(600,260)
    dB.straight(140)
    front_arm.run_angle(-590,210)
    dB.straight(-80)
    front_arm.run_angle(-200,60) #40
    dB.straight(-300)
    front_arm.run_angle(600,260)

def mission_1():
# Caleb's Mission
#Booger, 
    dB.use_gyro(True)
    #calibrate_arm_front_down()
    #front_arm.run_angle(speed=1000,rotation_angle=100) #raise arm
    ##dB.settings(straight_speed=200)
    ##dB.straight(12.75*25.4)
    #front_arm.run_angle(speed=1000,rotation_angle=-40) #lower arm
    
    dB.settings(straight_speed=900)
    ##dB.straight(11*25.4)
    dB.straight(603.25)
    dB.settings(straight_speed=900)
    dB.straight(-24*25.4)
    dB.settings(straight_speed=500)
    return



async def turn_and_arm(turn,angle):
        await multitask(front_arm.run_target(500,angle),
             dB.turn(turn),
        )
        
    


def run3():#mission15 Eli here
#first black solid line in red cornor
    dB.settings(500,550,250,350) #maxspeed, stspeed, accel, turn rate #200,550,50,150 
    hub.imu.reset_heading(0)
    dB.use_gyro(True)
    launch_start(10)
    dB.settings(200,550,50,150) #maxspeed, stspeed, accel, turn rate  
    dB.straight(-30) # taco was -30
    front_arm.run_target(500,401)#speed ,angle #set arm position
    
    #dB.arc(-550,-90) #taco
    dB.arc(-550,-90) #hexnut
    dB.straight(-20)
    dB.turn(-105)
    
    back_arm.run_target(speed=200,target_angle=-44)
    #dB.settings(500,550,250,350) #maxspeed, stspeed, accel, turn rate #200,550,50,150 
    
    dB.straight(-170)
    back_arm.run_until_stalled(-500,duty_limit=100,then=Stop.BRAKE)
    back_arm.run_until_stalled(500,duty_limit=100,then=Stop.BRAKE)
    back_arm.run_until_stalled(-500,duty_limit=100,then=Stop.BRAKE)
    back_arm.run_until_stalled(500,duty_limit=100,then=Stop.BRAKE)
    back_arm.run_until_stalled(-200,duty_limit=100,then=Stop.BRAKE)
    
    back_arm.run_target(speed=200,target_angle=-50)
    #dB.turn(-15)
    #dB.turn(15)
    #wait(1000)  # Lift vine and pause
    #dB.settings(500,550,250,350) #maxspeed, stspeed, accel, turn rate #200,550,50,150 
    dB.straight(60)
    back_arm.run_target(speed=200,target_angle=-44)
    dB.straight(160)
    back_arm.run_target(speed=400,target_angle=-145)
    dB.turn(120)
    dB.use_gyro(False)
    dB.settings(500,550,250,350) #maxspeed, stspeed, accel, turn rate #200,550,50,150 
    dB.straight(-220)
    dB.use_gyro(True)
    dB.reset(angle=90) # realigned with bio station
    #return
    #dB.arc(-100,45)
    #return
    #back_arm.run_target(speed=200,target_angle=-55)
    #back_arm.stop()
    #dB.straight(100)
    #back_arm.run_target(speed=500,target_angle=0)
    #back_arm.run_target(speed=500,target_angle=-120)
    #dB.straight(-20)
    
    #dB.turn(105)
    #dB.straight(-250)
    #return
    #dB.turn(35)#turn, was 35 now 45 for vine
    #dB.straight(-700)#move forward, was -700, change for vine
    #return
    #dB.turn(73)#turn to red square
    #return
    dB.settings(350,550,50,150)
    #dB.straight(-370)#PushRedsquare
    dB.straight(-40)
    dB.settings(500,550,250,350)
    dB.reset()
    dB.straight(90)#away from red square
    dB.turn(-110)
    #turn
    ##dB.straight(-60)
    #not hit green thing
    ##dB.turn(-147)#turn


    dB.straight(300)
    dB.settings(200,550,250,150)
    front_arm.run_target(500,100)
    dB.turn(-130)
    #turn_and_arm(-127,100)
    front_arm.run_target(150,160)
    wait(700)
    front_arm.run_target(200,120)
    #wait(3)
    
    dB.settings(500,550,250,350)
    

    dB.turn(5)
    front_arm.run_target(100,100)
    dB.straight(15)
    front_arm.run_target(100,42)
    #wait(1)
    
    #dB.straight(-25)
    dB.turn(20)
    front_arm.run_target(500,401)
    dB.straight(220)#180
    dB.turn(-30)
    dB.straight(375)
    dB.turn(20)
    dB.settings(100,250,50,150)
    dB.straight(160)
    print(hub.imu.heading())
    dB.straight(-55) # was -40, missed
    dB.turn(-90)
    dB.settings(500,550,250,350)
    dB.straight(-300)
    dB.turn(-45)
    dB.turn(45)
    dB.straight(-530)
    #dB.straight(-800)
    return
    front_arm.run_target(500,401,wait=False)
    
    
    return
    dB.turn(-10)
    dB.straight(250)
    return
    dB.settings(500,550,250,350)
    dB.straight(-100)
    dB.turn(90)
    dB.straight(400)
    return###
    dB.turn(-40)
    dB.straight(300)
    
    
    
    ##dB.settings(straight_acceleration=300, turn_acceleration=300)
    dB.straight(280)
    return
    front_arm.run_angle(speed=1000,rotation_angle=-225)#put arm down
    dB.straight(6*25.4)
    front_arm.run_angle(speed=30,rotation_angle=57)#reseting arm
    wait(500)
    #gently down
    front_arm.run_angle(speed=30,rotation_angle=-57)
    dB.straight(30)
    front_arm.run_angle(speed=1000,rotation_angle=-50)
    #composthatch
    dB.turn(42)
    #raisearm slightly
    front_arm.run_angle(speed=1000,rotation_angle=200,wait=False)
    dB.straight(8.5*25.4) 
    dB.turn(-60)
    dB.straight(15*25.4)
    dB.turn(30) # line up with leaf cutter
    dB.straight(4.25*25.4)
    dB.settings(straight_speed=100)
    dB.straight(5*25.4)
    dB.use_gyro(False)
    dB.use_gyro(True)
    return   


def mission_13():
    #mission 13 Harvey
    #Taco
    #Left side of the bumper lined up with the second to last big black line farthest away from the edge of board.
    launch_start(10)
    back_arm.run_target(100,-165,wait=False)
    back_arm.run_target(50,-185)
    dB.straight(-655)# drive out of the home base
    dB.turn(40)#Turn to right to face the mission
    dB.straight(-146)#drive to the mission
    back_arm.run_target(300,-40)#drop the arm to hit the mission
    dB.straight(104.3)#drive away from the mission


    ###Calvins code###(M12(cane ONLY))
    dB.turn(40)
    back_arm.run_until_stalled(700)
    dB.straight(-90)
    back_arm.run_angle(rotation_angle=-20,speed=80)
    dB.turn(35)
    dB.turn(-45)
    dB.settings(straight_acceleration=700,straight_speed=800)
    dB.straight(165)
    dB.turn(80)
    back_arm.run_target(500,30,wait=False)
    dB.straight(-620)
    return



def mission_5():
    #mission 5 reaching root
    # adjustment
    launch_start(20)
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
    dB.straight(750)#go home
    return

def run6():
    hub.imu.reset_heading(0)
    calibrate_arm_back_up() # calibrate arm
    back_arm.run_angle(rotation_angle=-19,speed=200) #position arm
    dB.turn(-4)# point at fungus
    dB.straight(-640) #drive to mission 7
    back_arm.run_angle(speed=600,rotation_angle=-55)#flip the fungus
    dB.turn(-20)#aim for home
    dB.settings(straight_speed=900,straight_acceleration=400) # go fast
    dB.straight(26*25.4)# go home
    back_arm.run_angle(speed=600, rotation_angle=-80) # return arm
    return

###Button Functions###
def pause(message=''):
    # Wait for any button to be pressed, and save the result.
    hub.system.set_stop_button(None)
    hub.system.set_stop_button(Button.BLUETOOTH)
    hub.speaker.beep()
    print(message)
    pressed = []
    while not any(pressed):
        pressed = hub.buttons.pressed()
        wait(10)

    hub.system.set_stop_button(Button.CENTER)
    hub.speaker.beep()
    wait(500)

def select_number(active, options):
    """
    Interactive number selector using the Spike Prime hub buttons.
    - Left / Right buttons scroll through 'options'.
    - Center button confirms selection.
    - Selected number is shown on the hub display.
    - Returns the newly selected number.
    """

    # Disable the default stop behavior for the center button
    #hub.system.set_stop_button(None)
    hub.system.set_stop_button(Button.BLUETOOTH)
    
    index = options.index(active) if active in options else 0
    total = len(options)

    def show():
        hub.display.number(options[index])
        #displays the number of the code that it is running 

    show()
    hub.speaker.beep()

    while True:
        pressed = hub.buttons.pressed()
        
        if Button.LEFT in pressed:# makes the left button make the number the code is running lower
            index = (index - 1) % total
            hub.display.orientation(Side.BOTTOM)
            if index == 5:
                hub.light.on(Color.BLUE * 5000)
                hub.display.orientation(Side.TOP)
            if index == 4:
                hub.light.on(Color.RED * 5000)
                hub.display.orientation(Side.BOTTOM)
            if index == 6:
                hub.light.on(Color.ORANGE * 5000)
            show()
            hub.speaker.beep()
            wait(300)  # debounce

        elif Button.RIGHT in pressed: #makes the right button increase the number the code is running
            index = (index + 1) % total
            hub.light.on(Color.RED * 5000)
            hub.display.orientation(Side.BOTTOM)
            if index == 5:
                hub.light.on(Color.BLUE * 5000)
                hub.display.orientation(Side.TOP)
            if index == 6:
                hub.light.on(Color.ORANGE * 5000)
            show()
            hub.speaker.beep()
            wait(300)  # debounce

        elif Button.CENTER in pressed: #runs the code number, each code number is a different code function
            # confirm selection
            hub.speaker.beep()
            wait(300)
            hub.display.number(options[index])
            # Re-enable stop button before returning
            hub.system.set_stop_button(Button.CENTER)
            return options[index]

        wait(50)

run_task(main_calibrate())
back_arm.run_target(300,-160)
front_arm.run_target(300,405)
dB.stop()
hub.speaker.beep()
active = 1
options = [ 1, 2, 3, 4, 5, 6, 7, 8 ] # different code functions
#run2()
while True:
  front_arm.stop()
  back_arm.stop()
  wait(100)
  hub.imu.reset_heading(0)
  active = select_number(active, options)
  print (active)
#runs the functions based on the number ran from 
  if active == 1:
      # M03 Flip the Rock
      hub.light.on(Color.GREEN * 5000)
      mission_3()
      dB.stop()

  elif active == 2:
      # M05 Reaching Roots
      hub.light.on(Color.GREEN * 5000)
      mission_5()
      dB.stop()

  elif active == 3:
      # M01 Drone Survey
      hub.light.on(Color.GREEN * 5000)
      mission_1()
      dB.stop()

  elif active == 4:
      # M02 Exploding Seeds
      hub.light.on(Color.GREEN * 5000)
      mission_2()
      dB.stop()

  elif active == 5:
      # M08 Tangled, Biostation, M06 Leafcutter Frenzy, M11 Window to the Past
      hub.light.on(Color.GREEN * 5000)
      # Eli and Markos
      run3()
      # Addlynn
      #mission_11()
      dB.stop()

  elif active == 6:
      # M13 Keystone Species + M12 Forest Elder (cane)
      # Harvey and Calvin
      hub.light.on(Color.GREEN * 5000)
      mission_13()
      dB.stop()

  elif active == 7:
      # M07 Humongous Fungus
      hub.light.on(Color.GREEN * 5000)
      run6()
      dB.stop()

  elif active == 8:
      # Send the robot across the field
      hub.light.on(Color.GREEN * 5000)
      run7()
      dB.stop()


  active += 1


  if active == 7:
      hub.light.on(Color.ORANGE * 5000)
      hub.display.orientation(Side.TOP)
      dB.stop()
  if active == 6:
      hub.light.on(Color.BLUE * 5000)
      hub.display.orientation(Side.TOP)
      dB.stop()
  if active == 5:
      hub.light.on(Color.RED * 5000)
      hub.display.orientation(Side.BOTTOM)
      dB.stop()
  if active == 4:
      hub.light.on(Color.RED * 5000)
      hub.display.orientation(Side.BOTTOM)
      dB.stop()
  if active == 3:
      hub.light.on(Color.RED * 5000)
      hub.display.orientation(Side.BOTTOM)
      dB.stop()
  if active == 2:
      hub.light.on(Color.RED * 5000)
      hub.display.orientation(Side.BOTTOM)
      dB.stop()
  if active == 1:
      hub.light.on(Color.RED * 5000)
      hub.display.orientation(Side.BOTTOM)
      dB.stop()
  dB.settings(straight_speed=300,straight_acceleration=550,turn_acceleration=70,turn_rate=350)
  #dB.settings(200,550,50,150) #maxspeed, stspeed, accel, turn rate  
  dB.use_gyro(False)
  #test if Nadya can commit to github
  #banana.  Eli
  #Rosa's test push