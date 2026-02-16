import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32MultiArray
import time
from smbus2 import SMBus
from vehicle_hw_control.pca9685_driver import PCA9685

class VehicleHardwareNode(Node):

    def __init__(self):
        super().__init__('vehicle_hw')
        self.pca = PCA9685(bus_num=7, address=0x40, freq=50)
        self.subscription = self.create_subscription(
            Float32MultiArray,
            'vehicle_cmd',
            self.cmd_callback,
            10)

        self.get_logger().info("Vehicle hardware control node started")

    def cmd_callback(self, msg):
        self.pca.set_angle(0,msg.data[0])
        self.pca.set_angle(1,msg.data[1])

def main(args=None):
    rclpy.init(args=args)
    node = VehicleHardwareNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()

