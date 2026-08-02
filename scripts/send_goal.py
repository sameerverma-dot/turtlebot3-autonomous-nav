import rclpy
import sys
from nav2_simple_commander.robot_navigator import BasicNavigator, TaskResult
from geometry_msgs.msg import PoseStamped

def main():
    rclpy.init()
    nav = BasicNavigator()
    nav._waitForNodeToActivate('bt_navigator')

    goal = PoseStamped()
    goal.header.frame_id = 'map'
    goal.header.stamp = nav.get_clock().now().to_msg()
    goal.pose.position.x = float(sys.argv[1])
    goal.pose.position.y = float(sys.argv[2])
    goal.pose.orientation.w = 1.0

    nav.goToPose(goal)

    while not nav.isTaskComplete():
        fb = nav.getFeedback()
        if fb:
            print(f'Distance remaining: {fb.distance_remaining:.2f} m')

    result = nav.getResult()
    if result == TaskResult.SUCCEEDED:
        print('Goal reached.')
    else:
        print(f'Failed: {result}')

    rclpy.shutdown()

if __name__ == '__main__':
    main()
