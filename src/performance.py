import numpy as np
def calculate_performance(t, omega, omega_ref):
    t_up = crossing_time_up(t, omega, 0.9*omega_ref) - crossing_time_up(t, omega, 0.1*omega_ref)
    M_p = max(0, np.max(omega) - omega_ref) / omega_ref
    outside= np.where((omega < 0.98*omega_ref) | (omega > 1.02*omega_ref))[0]
    if len(outside) == 0:
        ts = 0
    elif outside[-1] == len(t) - 1:
        ts = "未稳定"
    else:
        last = outside[-1]
        boundary = 0.98*omega_ref if omega[last] < 0.98*omega_ref else 1.02*omega_ref
        t0, t1 = t[last], t[last+1]
        w0, w1 = omega[last], omega[last+1]
        ts = t0 + (boundary-w0)*(t1-t0)/(w1-w0)
    return t_up, M_p, ts


def crossing_time_up(t, omega, target):  # 上升阶段插值
    idx = np.where(omega >= target)[0][0]
    return t[idx - 1] + (t[idx] - t[idx - 1]) * (target - omega[idx - 1]) / (omega[idx] - omega[idx - 1])

def crossing_time_down(t, omega, target):  # 下降阶段插值
    idx = np.where(omega <= target)[0][0]
    return t[idx - 1] + (t[idx] - t[idx - 1]) * (target - omega[idx - 1]) / (omega[idx] - omega[idx - 1])