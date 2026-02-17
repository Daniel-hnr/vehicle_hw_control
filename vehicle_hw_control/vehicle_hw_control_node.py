import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32MultiArray
import time
from smbus2 import SMBus
from vehicle_hw_control.pca9685_driver import PCA9685

class VehicleHardwareNode(Node):

    def __init__(self):
        super().__init__('vehicle_hw')
        
        self.wheel_pin = 0
        self.camera_pin = 1
        self.ena_pin = 6
        self.in1_pin = 5
        self.in2_pin = 4
        self.pca = PCA9685(bus_num=7, address=0x40, freq=50)
        self.subscription = self.create_subscription(
            Float32MultiArray,
            'vehicle_cmd',
            self.cmd_callback,
            10)

        self.get_logger().info("Vehicle hardware control node started")
       
    def motor_control(self,throttle):
        self.pca.set_pwm(self.ena_pin,round((abs(throttle) / 100) * 4095))
        if throttle > 0:
            self.pca.set_pwm(self.in1_pin, 4095) 
            self.pca.set_pwm(self.in2_pin, 0)
        elif throttle < 0:
            self.pca.set_pwm(self.in1_pin, 0) 
            self.pca.set_pwm(self.in2_pin, 4095)
        else:
            self.pca.set_pwm(self.in1_pin, 0)
            self.pca.set_pwm(self.in2_pin, 0)

         
    def cmd_callback(self, msg):
        self.pca.set_angle(self.wheel_pin,msg.data[0]) 
        self.pca.set_angle(self.camera_pin,msg.data[1])
        self.motor_control(msg.data[2])
        

def main(args=None):
    rclpy.init(args=args)
    node = VehicleHardwareNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()

