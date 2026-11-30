
#run4
def run4():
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
