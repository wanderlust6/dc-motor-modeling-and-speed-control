# 直流电机数学模型

## 1. 建模对象与假设

建模对象为永磁有刷直流电机（PMDC）。电枢电压驱动电机旋转，电枢电流产生电磁转矩，转子转速又通过反电动势影响电枢电流，因此电气侧和机械侧相互耦合。

采用以下简化假设：

- 永磁体磁场恒定；
- 电机参数不随温度和运行状态变化；
- 忽略电刷压降；
- 忽略磁饱和；
- 机械损耗用黏性摩擦模型表示；
- 暂不考虑齿轮、弹性轴等额外机械环节。

## 2. 变量与参数

| 符号 | 含义 | 单位 |
|---|---|---|
| $U_a$ | 电枢端电压 | V |
| $i_a$ | 电枢电流 | A |
| $\omega$ | 角速度 | rad/s |
| $T_L$ | 负载转矩 | N·m |
| $R$ | 电枢电阻 | Ω |
| $L$ | 电枢电感 | H |
| $J$ | 转动惯量 | kg·m² |
| $b$ | 黏性摩擦系数 | N·m·s/rad |
| $K_t$ | 转矩常数 | N·m/A |
| $K_e$ | 反电动势常数 | V·s/rad |

参数配置位于 `configs/motor_parameters.py`：

| 参数 | 数值 | 单位 |
|---|---:|---|
| $U_N$ | 24.0 | V |
| $R$ | 1.0 | Ω |
| $L$ | 0.002 | H |
| $J$ | 0.0001 | kg·m² |
| $b$ | 0.00001 | N·m·s/rad |
| $K_t$ | 0.05 | N·m/A |
| $K_e$ | 0.05 | V·s/rad |

以上是用于仿真的假设参数，不应解释为某一真实电机的铭牌或辨识参数。

## 3. 电气侧方程

根据电枢回路的基尔霍夫电压定律：


$$
U_a=Ri_a+L\frac{di_a}{dt}+E
$$


永磁直流电机的反电动势与角速度成正比：


$$
E=K_e\omega
$$


代入得到：


$$
U_a=Ri_a+L\frac{di_a}{dt}+K_e\omega
$$


整理：


$$
\boxed{\frac{di_a}{dt}=\frac{U_a-Ri_a-K_e\omega}{L}}
$$


其中，电枢电阻压降、电感压降和反电动势共同决定电流变化率。

## 4. 机械侧方程

电磁转矩与电枢电流成正比：


$$
T_e=K_ti_a
$$


黏性摩擦转矩表示为：


$$
T_f=b\omega
$$


根据转动定律：


$$
J\frac{d\omega}{dt}=T_e-T_f-T_L
$$


代入并整理：


$$
\boxed{\frac{d\omega}{dt}=\frac{K_ti_a-b\omega-T_L}{J}}
$$


## 5. 状态空间表达

选取状态变量：


$$
x=\begin{bmatrix}i_a\\\omega\end{bmatrix}
$$


输入变量：


$$
u=\begin{bmatrix}U_a\\T_L\end{bmatrix}
$$


则：


$$
\dot{x}=Ax+Bu
$$


其中：


$$
A=
\begin{bmatrix}
-\frac{R}{L}&-\frac{K_e}{L}\\
\frac{K_t}{J}&-\frac{b}{J}
\end{bmatrix},
\qquad
B=
\begin{bmatrix}
\frac{1}{L}&0\\
0&-\frac{1}{J}
\end{bmatrix}
$$


若以转速作为输出：


$$
y=Cx,qquad C=\begin{bmatrix}0&1\end{bmatrix}
$$


## 6. 理论稳态关系

在恒定输入下，稳态时：


$$
\frac{di_a}{dt}=0,\qquad \frac{d\omega}{dt}=0
$$


因此：


$$
U_a=Ri_a+K_e\omega
$$



$$
K_ti_a=b\omega+T_L
$$


联立可得：


$$
\boxed{\omega_{ss}=\frac{K_tU_a-RT_L}{K_tK_e+Rb}}
$$



$$
\boxed{i_{ss}=\frac{b\omega_{ss}+T_L}{K_t}}
$$


这两式用于检查数值仿真的稳态结果是否与模型理论一致。

## 7. 模型局限

当前模型适合用于理解电气—机械耦合、动态响应和基础速度控制。由于采用了恒定参数和简化摩擦假设，模型不能完整描述真实电机中的温升、电刷特性、磁饱和、复杂摩擦、驱动器动态及传感器噪声。若要用于真实设备设计，需要进一步获得电机参数并通过实验验证模型。
