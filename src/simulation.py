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

ki=3
result1=solve_ivp(
    fun=lambda t, x: closed_loop_dynamics(t, x,0.02,1.0,ki),
    t_span=(0, 0.2),
    y0=x0)
result2=solve_ivp(
    fun=lambda t, x: closed_loop_dynamics(t, x, 0.1,1.0,ki),
    t_span=(0.2,15),
    y0=result1.y[:,-1]
    )
t1 = np.concatenate((result1.t, result2.t[1:]))
y1=np.concatenate((result1.y,result2.y[:,1:]),axis=1)
Ia1=y1[0]
omega1=y1[1]
z1=y1[2]
Ua_raw1=1 * (omega_ref - omega1) + ki* z1
Ua_actual1=np.clip(Ua_raw1,0,24)
result1=solve_ivp(
    fun=lambda t, x: closed_loop_dynamics_antiwindup(t, x,0.02,1.0,ki),
    t_span=(0, 0.2),
    y0=x0)
result2=solve_ivp(
    fun=lambda t, x: closed_loop_dynamics_antiwindup(t, x, 0.1,1.0,ki),
    t_span=(0.2,15),
    y0=result1.y[:,-1]
    )
t2 = np.concatenate((result1.t, result2.t[1:]))
y2=np.concatenate((result1.y,result2.y[:,1:]),axis=1)
Ia2=y2[0]
omega2=y2[1]
z2=y2[2]
Ua_raw2=1 * (omega_ref - omega2) + ki* z2
Ua_actual2=np.clip(Ua_raw2,0,24)
# print("PI控制")
# print("最终转速：", result2.y[1, -1])
# print("最终转速误差：", omega_ref - result2.y[1, -1])
# print("最终积分状态：", result2.y[2, -1])
print("普通PI控制")
t_up, M_p, ts = calculate_performance(t1, omega1, omega_ref)
print(f"上升时间：{t_up}s")
print(f"超调量：{M_p*100}%")
print(f"调节时间：{ts}s")
print(f"最终稳态转速：{omega1[-1]}rad/s")
print("带反风up的PI控制")
t_up, M_p, ts = calculate_performance(t2, omega2, omega_ref)
print(f"上升时间：{t_up}s")
print(f"超调量：{M_p*100}%")
print(f"调节时间：{ts}s")
print(f"最终稳态转速：{omega2[-1]}rad/s")

fig, ax = plt.subplots(3, 1, figsize=(9,6))
#电枢电流响应
# ax[0].plot(t1, Ia1, label=f"PI control without anti-windup")
# ax[0].plot(t2, Ia2, label=f"PI control with anti-windup")
# ax[0].set_ylabel("Current (A)")
# ax[0].set_title("Armature Current Response")
# ax[0].legend()
# ax[0].grid(True)
# ax[0].axvline(0.2, color="gray", linestyle="--")
# 电机转速响应
ax[0].plot(t1, omega1, label=f"PI control without anti-windup")
ax[0].plot(t2, omega2, label=f"PI control with anti-windup")
ax[0].set_ylabel("Angular Velocity (rad/s)")
ax[0].set_title("Motor Speed Response")
ax[0].grid(True)
ax[0].axvline(0.2, color="gray", linestyle="--")
ax[0].axhline(
    y=omega_ref,
    color="red",
    linestyle="--",
    label="Target Speed"
)
ax[0].set_xlim(0, 3)
ax[0].legend()
# 电枢电压响应
ax[1].plot(t1, Ua_actual1, label=f"PI control without anti-windup")
ax[1].plot(t2, Ua_actual2, label=f"PI control with anti-windup")
ax[1].set_ylabel("Armature Voltage (V)")
ax[1].set_title("Armature Voltage Response ")
ax[1].grid(True)
ax[1].axvline(0.2, color="gray", linestyle="--")
ax[1].axhline(24, color="red", linestyle="--", label="Voltage Limit")
ax[1].set_ylim(15, 26)
ax[1].set_xlim(0, 3)
ax[1].legend()


#积分项输出对比
ax[2].plot(t1, ki* z1, label=f"PI control without anti-windup")
ax[2].plot(t2, ki* z2, label=f"PI control with anti-windup")
ax[2].set_xlabel("Time (s)")
ax[2].set_ylabel("Integral State Output k[i]z")
ax[2].set_title("Integral State Output")
ax[2].grid(True)
ax[2].axvline(0.2, color="gray", linestyle="--")
ax[2].set_xlim(0, 3)
ax[2].legend()

# 自动调整布局并显示
plt.tight_layout()
plt.show()