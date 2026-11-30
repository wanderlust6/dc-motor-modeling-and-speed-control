from src.motor_model import motor_dynamics

# 设置初始状态
x0 = [0.0, 0.0]

# 设置输入
Ua = 24.0
TL = 0.02

# 调用电机模型
result = motor_dynamics(0, x0, Ua, TL)

# 输出结果
print("电流变化率：", result[0], "A/s")
print("角加速度：", result[1], "rad/s²")