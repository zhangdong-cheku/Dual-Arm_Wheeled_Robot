<div align="center">

# Dual-Arm Wheeled Robot

**开源双臂轮式具身机器人整机集成平台**  
全向/升降移动底盘 · 双六自由度仿人机械臂 · 灵巧手/夹爪末端 · 仿生感知头 · 遥操作与模仿学习闭环

[![License: MIT](https://img.shields.io/badge/License-MIT-f59f00.svg)](./LICENSE)
[![Status](https://img.shields.io/badge/Status-In%20Active%20Development-2563eb.svg)](#子系统开源进度与模块映射)
[![Ecosystem](https://img.shields.io/badge/MOOC2.AI-张工的车库-7c3aed.svg)](https://mooc2.ai)

**简体中文** | [English](./README_EN.md)

</div>

---

## 项目简介

**Dual-Arm_Wheeled_Robot（双臂轮式机器人）** 是 **墨刻具身工场 · 张工的车库 · [MOOC2.AI](https://mooc2.ai)** 规划打造的开源轮式双臂具身智能整机平台（基于 **MIT 协议** 开源）。

本项目以 **“轮式移动 + 垂直升降 + 双臂协同操作 + 多模态感知 + 主从遥操作”** 为整体架构，将我们已陆续开源的移动底盘、关节减速机、六自由度机械臂、末端执行器、仿生感知头与遥操作操控器统一集成为一套可复刻、低成本的通用型具身机器人整机方案。

> [!NOTE]
> **当前研发状态**：本仓库为整机系统集成与总装文档入口，整机总装 CAD 与双臂协同控制软件正在研发完善并将分阶段上传。下方列出的核心硬件与软件子模块均已率先独立开源，欢迎提前复刻并参与共建！

---

## 系统集成架构

```mermaid
flowchart TB
    HEAD["感知与交互头部<br/>Embodied_Perception_Head"] --> TORSO["躯干与双臂协同主控<br/>Dual-Arm_Wheeled_Robot"]
    TELEOP["主从遥操作与示范采集<br/>Embodied_Learning_Operator"] --> TORSO
    VISION["手部视觉感知<br/>Hand-Vision-Perception-System"] --> TORSO
    TORSO --> ARML["左臂 6-DOF 机械臂<br/>6-DOF_Articulated_Robot_ArmV1"]
    TORSO --> ARMR["右臂 6-DOF 机械臂<br/>6-DOF_Articulated_Robot_ArmV1"]
    ARML --> EEL["多指灵巧手<br/>Multi-Finger-Dexterous-Manipulator"]
    ARMR --> EER["旋转腕部夹爪<br/>Rotary_Gripper_EE"]
    TORSO --> BASE["旋转垂直升降移动底盘<br/>VLS-AGV"]
```

---

## 子系统开源进度与模块映射

| 整机子系统 | 对应开源仓库 | 当前状态 | 核心能力 |
|---|---|---|---|
| **旋转升降移动底盘** | [`VLS-AGV`](https://github.com/zhangdong-cheku/VLS-AGV) | 已开源 | 680×412×1121 mm 差速底盘 + 360° 转盘 + 700 mm 升降滑台 + 视觉巡线 BLE 控制 |
| **核心关节执行器** | [`3D-Printed-Cycloidal-Drive-V2`](https://github.com/zhangdong-cheku/3D-Printed-Cycloidal-Drive-V2) | 已开源 | 225:1 3D 打印双摆线关节 + ESP32 SimpleFOC 三环控制 + Python BLE 上位机 |
| **双臂本体** | [`6-DOF_Articulated_Robot_ArmV1`](https://github.com/zhangdong-cheku/6-DOF_Articulated_Robot_ArmV1) | 已开源 | 低成本 3D 打印六自由度关节式机械臂全套 CAD、BOM 与 FOC 固件 |
| **灵巧手 / 夹爪末端** | [`Multi-Finger-Dexterous-Manipulator`](https://github.com/zhangdong-cheku/Multi-Finger-Dexterous-Manipulator) / [`Rotary_Gripper_EE`](https://github.com/zhangdong-cheku/Rotary_Gripper_EE) | 已开源 | 10 舵机五指灵巧手（含 Isaac Sim）与 4 舵机 BLE 旋转腕部夹爪 |
| **头部多模态感知** | [`Embodied_Perception_Head`](https://github.com/zhangdong-cheku/Embodied_Perception_Head) | 已开源 | 16 路表情仿生头部与 Python 交互上位机 |
| **主从遥操作采集** | [`Embodied_Learning_Operator`](https://github.com/zhangdong-cheku/Embodied_Learning_Operator) | 已开源 | 4 路 AS5600 主手 + 100 Hz UDP + PyBullet URDF 遥操作 |
| **整机总装与双臂协同** | **`Dual-Arm_Wheeled_Robot`**（本仓库） | 研发中 | 整机躯干机械总装、双臂同步规划与端到端具身策略部署 |

---

## 目标应用场景

- **服务与商超接待**：迎宾引导、酒店物品递送、餐厅双臂平稳收餐与零售货架巡检补货。
- **医疗康护与实验室自动化**：院内药品/样本闭环配送、老年生活辅助、高通量实验室移液/试管搬运与 7×24 小时无人值守测试。
- **柔性工业与特种巡检**：3C 轻型双臂协同装配、多角度视觉质检、仓储无序“货到人”拣选以及电力/高危环境远程巡检作业。

---

## 开源路线图

- [x] 各核心独立子模块（底盘、关节、机械臂、灵巧手/夹爪、感知头、遥操作主手）完成开源
- [ ] 发布双臂轮式机器人整机躯干总装 CAD（SolidWorks / STEP / [`AISCAD`](https://github.com/zhangdong-cheku/AISCAD) 参数化模型）
- [ ] 发布整机电气接线图、配电方案与完整整机 BOM
- [ ] 发布双臂协同遥操作与仿真（URDF / MuJoCo / Isaac Sim）联合演示包

---

## 完整项目全套方案与工程文档

本项目已配备 **代码优化、参数化设计优化（兼容 AISCAD）、中英文系统规格说明书、全套复刻方案与自动化单元测试**：

| 交付模块 | 路径 | 说明 |
|---|---|---|
| **中文系统技术说明** | [`docs/SYSTEM_SPEC_ZH.md`](./docs/SYSTEM_SPEC_ZH.md) | 总体架构、机械/电气供电规范、通信协议帧格式与故障排查 |
| **English System Spec** | [`docs/SYSTEM_SPEC_EN.md`](./docs/SYSTEM_SPEC_EN.md) | Full English architecture, power budget, protocol & safety spec |
| **完整项目全套方案** | [`docs/FULL_SOLUTION_ZH.md`](./docs/FULL_SOLUTION_ZH.md) / [English](./docs/FULL_SOLUTION_EN.md) | 采购预算、打印工艺、分步装配、分级上电与整机验收清单 |
| **设计与代码优化报告** | [`docs/DESIGN_OPTIMIZATION.md`](./docs/DESIGN_OPTIMIZATION.md) | 公差补偿、DFM、散热配电与固件/软件优化详解 |
| **参数化 CAD 模型** | [`cad/parametric/torso_dual_arm_frame.scad`](./cad/parametric/torso_dual_arm_frame.scad) | 可在 [AISCAD](https://github.com/zhangdong-cheku/AISCAD) 中直接调参仿真与导出 STL |
| **机读物料清单** | [`bom/BOM.csv`](./bom/BOM.csv) | UTF-8 BOM 格式，Excel 直接打开无乱码 |
| **Python SDK 与单测** | [`software/bimanual_coordinator.py`](./software/bimanual_coordinator.py) · [`tests/test_bimanual_coordinator.py`](./tests/test_bimanual_coordinator.py) | 运行 `pytest -v tests/test_bimanual_coordinator.py` 一键验收 |

---

## 加入社区与开源协议

欢迎扫码加入 **张工的车库 / MOOC2.AI** 技术交流群，关注整机开源进展或参与子模块联合开发：

<p align="center">
  <img src="./QQ群/QQ群.png" alt="开源社区交流 QQ 群二维码" width="320"/>
</p>

本项目基于 **[MIT License](./LICENSE)** 开源。详情请参阅 [CONTRIBUTING.md](./CONTRIBUTING.md) 与 [CHANGELOG.md](./CHANGELOG.md)。

<!-- AISCAD_SECTION_START -->
## ⚡ AISCAD 参数化 CAD (`.scadz`) 与物理运动仿真 (v1.3.0)

> **专用打开与物理仿真软件**：本仓库所有参数化 CAD 资产及整机多体运动机构均已提供原生 **`.scadz`** 工程包，需使用 **[AISCAD (v0.2.1+)](https://github.com/zhangdong-cheku/AISCAD)** 打开、调参拆解并运行刚体物理仿真（已通过 Manifold 几何编译与 `Rapier3D` `22` 刚体节点动态仿真测试）。

<p align="center">
  <img src="./aiscad/dual_arm_wheeled_robot_aiscad_sim.gif" alt="Dual-Arm_Wheeled_Robot AISCAD 物理运动仿真动画" width="680"/>
</p>

| `.scadz` 资产路径 | 类型 | 打开与测试说明 |
|---|---|---|
| **[`aiscad/Dual_Arm_Wheeled_Robot_AISCAD_Sim.scadz`](./aiscad/Dual_Arm_Wheeled_Robot_AISCAD_Sim.scadz)** | **⚡ 多部件物理运动仿真总装包** (`assembly` + `sim.rigid`) | 用 **[AISCAD](https://github.com/zhangdong-cheku/AISCAD)** 打开后点击右侧 **「▶ 启动物理仿真」** 即可复现上方 GIF 运动（详细说明见 [`aiscad/README.md`](./aiscad/README.md)） |
| [`aiscad/torso_dual_arm_frame.scadz`](./aiscad/torso_dual_arm_frame.scadz) | 参数化零件/套件 `.scadz`（内置 `preview.stl`） | AISCAD 打开调参并一键导出 STL 3D 打印 |
| [`cad/parametric/torso_dual_arm_frame.scadz`](./cad/parametric/torso_dual_arm_frame.scadz) | 参数化零件/套件 `.scadz`（内置 `preview.stl`） | AISCAD 打开调参并一键导出 STL 3D 打印 |

### v1.3.0 工程升级要点
- 将整机协调 SDK [`software/bimanual_coordinator.py`](./software/bimanual_coordinator.py) 与 VLS-AGV 顶板高度（`440 mm`）及 6-DOF 机械臂 SolidWorks URDF 真实臂展（`432 mm`）严格对齐。
- 新增 24V 三总线隔离配电与接触器急停原理图 [`docs/POWER_SCHEMATIC.md`](./docs/POWER_SCHEMATIC.md)、整机 [`urdf/dual_arm_wheeled_robot.urdf`](./urdf/dual_arm_wheeled_robot.urdf) 及可打印肩部躯干 [`cad/stl/torso_dual_arm_frame.stl`](./cad/stl/torso_dual_arm_frame.stl)。
- 新增跨子系统统一路由中间件 [`software/ros2_whole_body_node.py`](./software/ros2_whole_body_node.py)（同步编排 AGV BLE 指令、左右双臂大端结构体包与 16 路感知头串口帧）。

---
<!-- AISCAD_SECTION_END -->
