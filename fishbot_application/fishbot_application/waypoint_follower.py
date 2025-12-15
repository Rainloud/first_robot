from geometry_msgs.msg import PoseStamped
from nav2_simple_commander.robot_navigator import BasicNavigator, TaskResult
import rclpy
from rclpy.duration import Duration


def main():
    rclpy.init()
    navigator = BasicNavigator()
    # 等待导航启动完成
    navigator.waitUntilNav2Active()
    # 设置目标点坐标
    goal_poses = []
    goal_pose = PoseStamped()
    goal_pose.header.frame_id = 'map'
    goal_pose.header.stamp = navigator.get_clock().now().to_msg()
    goal_pose.pose.position.x = 2.0
    goal_pose.pose.position.y = 1.0
    goal_pose.pose.orientation.w = 1.0
    goal_poses.append(goal_pose)

    goal_pose1 = PoseStamped()
    goal_pose1.header.frame_id = 'map'
    goal_pose1.header.stamp = navigator.get_clock().now().to_msg()
    goal_pose1.pose.position.x = 0.0
    goal_pose1.pose.position.y = 1.0
    goal_pose1.pose.orientation.w = 1.0
    goal_poses.append(goal_pose1)

    goal_pose2 = PoseStamped()
    goal_pose2.header.frame_id = 'map'
    goal_pose2.header.stamp = navigator.get_clock().now().to_msg()
    goal_pose2.pose.position.x = 0.0
    goal_pose2.pose.position.y = 0.0
    goal_pose2.pose.orientation.w = 1.0
    goal_poses.append(goal_pose2)   

    # 发送目标接收反馈结果
    navigator.followWaypoints(goal_poses)
    while not navigator.isTaskComplete():
        feedback = navigator.getFeedback()
        navigator.get_logger().info(f'路点编号: {feedback.current_waypoint}')

#         # 超时自动取消
#         if Duration.from_msg(feedback.navigation_time) > Duration(seconds=600.0):
#             navigator.cancelTask()
#     # 最终结果判断
#     result = navigator.getResult()
#     if result == TaskResult.SUCCEEDED:
#         navigator.get_logger().info('导航结果：成功')
#     elif result == TaskResult.CANCELED:
#         navigator.get_logger().warn('导航结果：被取消')
#     elif result == TaskResult.FAILED:
#         navigator.get_logger().error('导航结果：失败')
#     else:
#         navigator.get_logger().error('导航结果：返回状态无效')

# if __name__ == '__main__':
#     main()