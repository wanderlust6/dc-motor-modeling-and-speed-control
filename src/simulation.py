from scipy.integrate import solve_ivp
from src.motor_model import motor_dynamics
from src.controller import speed_controller
from src.performance import calculate_performance
import matplotlib.pyplot as plt
import numpy as np

# 仿真输入
omega_ref = 400.0

# 初始状态：[电枢电流, 角速度, 积分状态]
x0 = [0.0, 0.0,0.0]

def closed_loop_dynamics(t, x, TL,kp,ki):
    Ia, omega,z = x
    # 1. 根据当前转速计算电枢电压
    Ua = speed_controller(omega_ref, omega,z,kp,ki)
    # 2. 将控制器输出传递给电机模型
    dIa_dt, domega_dt = motor_dynamics(t, [Ia, omega], Ua, TL)
    # 3. 获得dz_dt
    dz_dt = omega_ref - omega  
    # 4. 积分器状态更新
    return [dIa_dt, domega_dt,dz_dt]

def closed_loop_dynamics_antiwindup(t, x, TL, kp, ki):
    Ia, omega,z = x
    # 1. 根据当前转速计算电枢电压
    Ua = speed_controller(omega_ref, omega,z,kp,ki)
    # 2. 将控制器输出传递给电机模型
    dIa_dt, domega_dt = motor_dynamics(t, [Ia, omega], Ua, TL)
    # 3. 获得dz_dt
    if 1*(omega_ref - omega) + ki* z >= 24 and (omega_ref - omega) > 0:
        dz_dt = 0
    elif 1*(omega_ref - omega) + ki* z <= 0 and (omega_ref - omega) < 0:
        dz_dt = 0
    else:
        dz_dt = omega_ref - omega
    # 4. 积分器状态更新
    return [dIa_dt, domega_dt,dz_dt]
# 仿真时间范围
ki_values=[0.5,1,3]
t={}
Ia={}
omega={}
Ua_raw={}
Ua_actual={}
z={}
for i in range(len(ki_values)):
    result1=solve_ivp(
    fun=lambda t, x: closed_loop_dynamics(t, x,0.02,1.0,ki_values[i]),
    t_span=(0, 0.2),
    y0=x0)
    result2=solve_ivp(
    fun=lambda t, x: closed_loop_dynamics(t, x, 0.1,1.0,ki_values[i]),
    t_span=(0.2,15),
    y0=result1.y[:,-1]
    )
    t[i] = np.concatenate((result1.t, result2.t[1:]))
    y=np.concatenate((result1.y,result2.y[:,1:]),axis=1)
    Ia[i]=y[0]
    omega[i]=y[1]
    z[i]=y[2]
    Ua_raw[i]=1 * (omega_ref - omega[i]) + ki_values[i]* y[2]
    Ua_actual[i]=np.clip(Ua_raw[i],0,24)

# print("PI控制")
# print("最终转速：", result2.y[1, -1])
# print("最终转速误差：", omega_ref - result2.y[1, -1])
# print("最终积分状态：", result2.y[2, -1])
for i in range(len(ki_values)):
    print("对于第",i+1,"组ki")
    t_up, M_p, ts = calculate_performance(t[i], omega[i], omega_ref)
    print("上升时间：",t_up)
    print("超调量：",M_p)
    print("调节时间：",ts)
# print("P控制")
# print("最终转速：", result4.y[1, -1])
# print("最终转速误差：", omega_ref - result4.y[1, -1])
# print("最终积分状态：", result4.y[2, -1])
# t_up, M_p, ts = calculate_performance(t2, omega2, omega_ref)
# print("上升时间：",t_up)
# print("超调量：",M_p)
# print("调节时间：",ts)
# Ua1 = 1 * (omega_ref - omega1) + 0.5 * np.concatenate((result1.y[2], result2.y[2]))
# Ua1=np.clip(Ua1,0,24)
# Ua2 = 1 * (omega_ref - omega2)
# Ua2=np.clip(Ua2,0,24) 
# 创建画布和两个子图
fig, ax = plt.subplots(2, 1, figsize=(9,6))
# 电枢电流响应
# for i in range(len(ki_values)):
#     ax[0].plot(t[i], Ia[i], label=f"ki={ki_values[i]}")
# ax[0].set_ylabel("Current (A)")
# ax[0].set_title("Armature Current Response")
# ax[0].legend()
# ax[0].grid(True)
# ax[0].axvline(0.2, color="gray", linestyle="--")
# # 电机转速响应
# for i in range(len(ki_values)):
#     ax[1].plot(t[i], omega[i], label=f"ki={ki_values[i]}")
# ax[1].set_ylabel("Angular Velocity (rad/s)")
# ax[1].set_title("Motor Speed Response")
# ax[1].grid(True)
# ax[1].axvline(0.2, color="gray", linestyle="--")
# ax[1].axhline(
#     y=omega_ref,
#     color="red",
#     linestyle="--",
#     label="Target Speed"
# )
# ax[1].legend()
# for i in range(len(ki_values)):
#     ax[2].plot(t[i], Ua_raw[i], label=f"ki={ki_values[i]}")
# ax[2].set_xlabel("Time (s)")
# ax[2].set_ylabel("Armature Voltage (V)")
# ax[2].set_title("Armature Voltage Response ")
# ax[2].legend()
# ax[2].grid(True)
# ax[2].axvline(0.2, color="gray", linestyle="--")
# ax[2].axhline(24, color="red", linestyle="--", label="Voltage Limit")
# ax[2].set_ylim(0, 26)

# for i in range(len(ki_values)):
#     ax[i].plot(t[i],Ua_raw[i],label="raw")
#     ax[i].plot(t[i],Ua_actual[i],label="actual")
#     ax[i].set_xlabel("Time (s)")
#     ax[i].set_ylabel("Armature Voltage (V)")
#     ax[i].set_title(f"ki={ki_values[i]}")
#     ax[i].legend()#图例
#     ax[i].grid(True)
#     ax[i].axvline(0.2, color="gray", linestyle="--")
#     ax[i].axhline(24, color="red", linestyle="--", label="Voltage Limit")
#     ax[i].set_xlim(0, 1.5)#设置x轴坐标显示范围
    # ax[i].set_ylim(0, 26)
for i in range(len(ki_values)):
    ax[0].plot(t[i], z[i], label=f"ki={ki_values[i]}")
ax[0].set_ylabel("Integral State z")
ax[0].set_title("Integral State Response")
ax[0].legend()
ax[0].grid(True)
ax[0].axvline(0.2, color="gray", linestyle="--")
for i in range(len(ki_values)):
    ax[1].plot(t[i], ki_values[i]*z[i], label=f"ki={ki_values[i]}")
ax[1].set_ylabel("Integral State Output k[i]z")
ax[1].set_title("Integral State Output")
ax[1].legend()
ax[1].grid(True)
ax[1].axvline(0.2, color="gray", linestyle="--")

# 自动调整布局并显示
plt.tight_layout()
plt.show()