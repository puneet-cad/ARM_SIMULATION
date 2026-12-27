import math
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState
from visualization_msgs.msg import Marker   #drawing message
from geometry_msgs.msg import Point       #for psition (x,y,z)



L1=1.0 # upper arm length
L2=1.0 #forearm length
Corners=[(0.5,0.5), (1.2,0.5), (1.2,1.2), (0.5,1.2)]
Steps=80 #small steps per side(4 seconds)


class Mover(Node):
    def __init__(self):
        super().__init__('mover')
        self.step=0  #step counter
        self.pub=self.create_publisher(JointState, 'joint_states',8)
        self.line_pub=self.create_publisher(Marker,'drawing',8)

        self.line=Marker()
        self.line.header.frame_id = 'base_link'   #measured from teh base
        self.line.type=Marker.LINE_STRIP  #JOINTS POINTS IN ORDER
        self.line.scale.x=0.03          #thichness
        self.line.color.g=0.67  #green
        self.line.color.a = 1.0   # opacity: 1 is solid, 0 is invisible
        self.line.pose.orientation.w = 1.0  #no rotation
 
        self.create_timer(0.05,self.update)    #run update 20 times a second


    def update(self):
       side=(self.step//Steps)%4  #for side numer 0,1,2,3
       s=(self.step%Steps) / Steps  # remainderr= progress ,its between 0 t0 1,if we dont keep it will look miving smoothly
       x1,y1=Corners[side]     #start corner
       x2,y2=Corners[(side+1)%4]  #nest corner; after 3 comes 0


       x=x1+(x2-x1)*s
       y=y1+(y2-y1)*s    #start+ distance *progress
       # angles elbow and shoulder from their respective joints

       c2=(x*x +y*y -L1*L1-L2*L2)/(2*L1*L2)  #using cosine rule
       elbow=math.acos(c2)
       shoulder = math.atan2(y, x) - math.atan2(L2 * math.sin(elbow), L1 + L2 * math.cos(elbow)) 
       msg=JointState()
       msg.header.stamp=self.get_clock().now().to_msg()  #time
       msg.name=['shoulder','elbow']
       msg.position=[shoulder,elbow]   #this gives angles in radians
       self.pub.publish(msg)   #move the teh arm

       if self.step<=4*Steps:
        self.line.points.append(Point(x=x,y=y,z=0.1))  # adding a point
       self.line_pub.publish(self.line)   # show the line
       self.step+=1
 


def main():
    rclpy.init()         # start ROS 2
    rclpy.spin(Mover())         # keep the node running
    
