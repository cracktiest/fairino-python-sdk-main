from fairino import Robot
import time
# Establish a connection with the robot controller and return a robot object if the connection is successful
robot = Robot.RPC('192.168.58.2')
robot.StartJOG(0,1,0,20.0,20.0,30.0)


# Robot enters or exits drag-and-drop instructional mode
ret = robot.Mode(1) #Robot cut to manual mode
print("Robot cut to manual mode", ret)
time.sleep(1)
ret = robot.DragTeachSwitch(1) #Robot cuts to drag teach mode, must be in manual mode to cut to drag teach mode
print("Robot cut to drag-and-drop instructional mode", ret)
time.sleep(1)
ret,state = robot.IsInDragTeach() #query if in drag teach mode, 1-drag teach mode, 0-non-drag teach mode
if ret == 0:
    print("Current drag mode state:", state)
else:
    print("Query failed with error code:",ret)
time.sleep(3)
ret = robot.DragTeachSwitch(0) # robot cuts to non-drag teach mode, must be in manual mode to cut to non-drag teach mode
print("Robot cut to non-drag instructional mode", ret)
time.sleep(1)
ret,state = robot.IsInDragTeach() #query if in drag teach mode, 1-drag teach mode, 0-non-drag teach mode
if ret == 0:
    print("Current drag mode state:", state)
else:
    print("Query failed with error code:",ret)