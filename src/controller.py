def speed_controller(omega_ref, omega, z,kp,ki):
    e=omega_ref-omega
    Ua=kp*e+ki*z
    return min(max(Ua,0),24)

# print(speed_controller(400, 0))
# print(speed_controller(400, 390))
# print(speed_controller(400, 400))
# print(speed_controller(400, 410))