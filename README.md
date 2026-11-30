# 直流电机建模与闭环速度控制

## 项目简介

本项目以永磁有刷直流电机（PMDC）为对象，建立电气—机械耦合数学模型，使用 Python 进行动态仿真，并实现 P、PI 速度反馈控制。通过理论稳态计算、负载转矩扰动和积分抗饱和对比实验，分析系统的动态响应与控制性能。

项目以软件仿真为主，重点是理解从物理建模到程序实现、实验验证和结果分析的完整过程。

## 主要内容

- 直流电机电气与机械动态模型
- 状态空间表达及数值积分
- 开环电流、转速响应仿真
- 理论稳态值与数值仿真结果核对
- P / PI 闭环速度控制
- 控制电压限幅与负载转矩扰动
- 上升时间、超调量、调节时间等性能指标
- 条件积分 Anti-windup 抗积分饱和实验

## 技术栈

- Python
- NumPy
- SciPy（`scipy.integrate.solve_ivp`）
- Matplotlib
- Git

依赖版本见 [requirements.txt](requirements.txt)。

## 项目结构

```text
直流电机建模与闭环速度控制/
├─ README.md
├─ 项目规划.md
├─ requirements.txt
├─ configs/
│  └─ motor_parameters.py
├─ src/
│  ├─ motor_model.py
│  ├─ controller.py
│  ├─ performance.py
│  └─ simulation.py
├─ output/                  # 仿真图表
├─ docs/
│  ├─ model.md              # 数学模型与建模假设
│  ├─ experiment_report.md  # 实验设计、结果与分析
│  └─ learning_summary.md   # 项目学习与能力总结
├─ test/
└─ test_model.py
```

## 环境配置

建议在项目根目录创建并激活独立虚拟环境。

Windows PowerShell：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

如果虚拟环境已经存在，直接激活即可。

## 运行

在项目根目录执行：

```powershell
python -m src.simulation
```

当前仿真入口为 `src/simulation.py`。脚本包含实验条件、分段仿真、结果处理和绘图。运行前请确认已安装 requirements.txt 中的依赖。

## 文档导航

- [项目规划](项目规划.md)
- [电机数学模型](docs/model.md)
- [实验报告与结果分析](docs/experiment_report.md)
- [项目学习与能力总结](docs/learning_summary.md)

## 模型范围与局限

本项目采用简化永磁有刷直流电机模型，假设磁场和参数恒定，忽略电刷压降与磁饱和，并以黏性摩擦描述机械损耗。当前参数为仿真使用的假设参数，不代表某一具体真实电机。

项目结果来自数学模型和软件仿真，尚未通过真实电机、驱动器和传感器进行硬件实验验证。因此，仿真结论应在上述模型假设范围内理解。
