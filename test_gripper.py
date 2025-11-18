from fairino import Robot

robot = Robot.RPC('192.168.58.2')

error = robot.ActGripper(index = 1,action = 1);
if error: print("error");
else: print("OK");

# 夹紧（pos=0 表示闭合）
# robot.MoveGripper(
#     index=1,  # 夹爪编号
#     pos=0,  # 位置百分比 [100=全开, 0=全闭]
#     vel=10,  # 速度百分比
#     force=10,  # 力矩百分比
#     maxtime=10000,  # 最大等待时间（ms），建议 ≥2000 防超时
#     block=0,  # 0=阻塞（等待完成）
#     type=0  # 0=平行夹爪
#     rotNum = 0,
#     rotVel = 0,
#     rotTorque = 0  # 旋转参数（平行夹爪无需）
# )