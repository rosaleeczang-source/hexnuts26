

def mission_5():
    #mission 5 reaching root
    # adjustment
    launch_start(20)
    x = 160
    y = 765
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
    dB.turn(20)# turn into root
    #dB.straight(25)
    back_arm.run_target(600,-87+a)