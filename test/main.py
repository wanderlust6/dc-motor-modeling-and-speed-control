# main.py

import motor
Kt=0.1
Ia=2.0
result = motor.calculate_Te(Kt,Ia)

print(result)