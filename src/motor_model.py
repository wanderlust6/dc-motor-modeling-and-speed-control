from configs.motor_parameters import R, L, J, b, K_t, K_e

def motor_dynamics(t, x, Ua, TL):
    Ia, omega = x
    dIa_dt = (Ua - R * Ia - K_e * omega) / L
    Te = K_t * Ia
    domega_dt = (Te - b * omega - TL) / J
    return [dIa_dt, domega_dt]