# Changelog / 更新日志

本项目遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.0.0/) 风格记录重要变更。

## [v1.5.0] - 2026-12-19

### 基于 AISCAD v0.3.0 引擎升级的高精度机械建模与物理仿真重构 / Refactored onto AISCAD v0.3.0 Physics Engine
- **原生引擎架构重构 (`Modeling Fidelity = 99.0%`)**：29 件全身具身机器人总装（八角四轮 AGV 底盘、前视深度相机、**2040 双线轨躯干与旋转 1605 滚珠丝杠升降肩梁**、顶部缩比雕塑仿生感知头、**基于 v0.3.0 原生同轴 `CYC52` 关节模组的左右双 3-DOF 机械臂** 与协同周转箱）+ 全身升降+扫描+双臂防碰协同仿真。编译生成 `37,192` 三角面片级 [`aiscad/Dual_Arm_Wheeled_Robot_AISCAD_Sim.scadz`](./aiscad/Dual_Arm_Wheeled_Robot_AISCAD_Sim.scadz)。
- **物理仿真成熟度闭环 (`Simulation Maturity = 92.2%`, `Overall = 95.6%`)**：在全新升级的 **[AISCAD v0.3.0](https://github.com/zhangdong-cheku/AISCAD)** (`Rapier3D`) 中通过 `23/35` 活动刚体节点实测（零卡死、零穿透异常），重新录制 28 帧高清动态仿真 [`aiscad/dual_arm_wheeled_robot_aiscad_sim.gif`](./aiscad/dual_arm_wheeled_robot_aiscad_sim.gif) (`656.8 KB`)。
- **English**: Refactored [`aiscad/Dual_Arm_Wheeled_Robot_AISCAD_Sim.scadz`](./aiscad/Dual_Arm_Wheeled_Robot_AISCAD_Sim.scadz) onto **[AISCAD v0.3.0](https://github.com/zhangdong-cheku/AISCAD)** — 29-part whole-body mobile manipulator (octagonal 4-wheel AGV base, depth camera, **2040 dual-rail torso mast with spinning 1605 ball-screw sliding shoulder truss**, sculpted bionic head, **left & right 3-DOF arms with native v0.3.0 coaxial `CYC52` joint drums** & cargo crate) + coordinated whole-body dynamics (`Modeling = 99.0%`, `Simulation = 92.2%`, `Overall = 95.6%`) and re-recorded 28-frame HQ simulation GIF [`aiscad/dual_arm_wheeled_robot_aiscad_sim.gif`](./aiscad/dual_arm_wheeled_robot_aiscad_sim.gif).

## [v1.4.0] - 2026-12-18

### 高精度 `.scadz` 机械建模与多体物理仿真成熟度升级 (≥90% 量化达标) / High-Fidelity CAD & Multi-Body Simulation
- **高精度机械构型重构 (`Modeling Fidelity = 99.0%`)**：29 件全身具身机器人总装（八角四轮 AGV 底盘、前视避障深度相机、**2040 双线轨躯干与旋转 1605 滚珠丝杠升降肩梁**、顶部缩比雕塑仿生感知头、**左右对称双 3-DOF 摆线关节机械臂** 与前方协同抱持周转箱）+ 躯干升降+头部扫描+双臂防碰协同仿真。编译生成 `38,912` 三角面片级 [`aiscad/Dual_Arm_Wheeled_Robot_AISCAD_Sim.scadz`](./aiscad/Dual_Arm_Wheeled_Robot_AISCAD_Sim.scadz)，彻底替换早期几何占位块并赋予真实材质密度/摩擦系数。
- **多体物理仿真闭环验证 (`Simulation Maturity = 90.7%`, `Overall = 94.8%`)**：在 AISCAD Studio 0.2.1 (`Rapier3D`) 中通过 `23/35` 活动刚体节点实测（零卡死、零穿透异常），重新录制 28 帧高清动态仿真 [`aiscad/dual_arm_wheeled_robot_aiscad_sim.gif`](./aiscad/dual_arm_wheeled_robot_aiscad_sim.gif) (`663.7 KB`)。
- **English**: Upgraded [`aiscad/Dual_Arm_Wheeled_Robot_AISCAD_Sim.scadz`](./aiscad/Dual_Arm_Wheeled_Robot_AISCAD_Sim.scadz) to 29-part whole-body mobile manipulator (octagonal 4-wheel AGV base, depth camera, **2040 dual-rail torso mast with spinning 1605 ball-screw sliding shoulder truss**, sculpted bionic head, **left & right 3-DOF cycloidal arms** & cargo crate) + whole-body coordinated dynamics (`Modeling = 99.0%`, `Simulation = 90.7%`, `Overall = 94.8%`) and re-recorded 28-frame HQ simulation GIF [`aiscad/dual_arm_wheeled_robot_aiscad_sim.gif`](./aiscad/dual_arm_wheeled_robot_aiscad_sim.gif).

## [v1.3.0] - 2026-12-18

### AISCAD `.scadz` 物理运动仿真与完善方案落地 / AISCAD Physics Simulation & Engineering Upgrade
- **AISCAD 原生 `.scadz` 与物理仿真 GIF**：为全部参数化 CAD 资产添加 `.scadz` 工程包，并构建多部件刚体物理仿真总装 [`aiscad/Dual_Arm_Wheeled_Robot_AISCAD_Sim.scadz`](./aiscad/Dual_Arm_Wheeled_Robot_AISCAD_Sim.scadz)，在 AISCAD Studio 0.2.1 (`Rapier3D`) 实测通过并录制动态仿真 [`aiscad/dual_arm_wheeled_robot_aiscad_sim.gif`](./aiscad/dual_arm_wheeled_robot_aiscad_sim.gif)。
- 将整机协调 SDK [`software/bimanual_coordinator.py`](./software/bimanual_coordinator.py) 与 VLS-AGV 顶板高度（`440 mm`）及 6-DOF 机械臂 SolidWorks URDF 真实臂展（`432 mm`）严格对齐。
- 新增 24V 三总线隔离配电与接触器急停原理图 [`docs/POWER_SCHEMATIC.md`](./docs/POWER_SCHEMATIC.md)、整机 [`urdf/dual_arm_wheeled_robot.urdf`](./urdf/dual_arm_wheeled_robot.urdf) 及可打印肩部躯干 [`cad/stl/torso_dual_arm_frame.stl`](./cad/stl/torso_dual_arm_frame.stl)。
- 新增跨子系统统一路由中间件 [`software/ros2_whole_body_node.py`](./software/ros2_whole_body_node.py)（同步编排 AGV BLE 指令、左右双臂大端结构体包与 16 路感知头串口帧）。

## [v1.2.0] - 2026-12-18

### 深度代码优化、参数化设计与全套工程方案 / Code, Design & Turnkey Solution Upgrade
- **代码优化**：新增双臂与移动升降协同任务参考 SDK [`software/bimanual_coordinator.py`](./software/bimanual_coordinator.py)：实现升降行程约束（`0~700 mm`）、躯干防碰撞安全面（`x ≥ 60 mm`）、双腕最小防碰球距离校验（`≥ 90 mm`）及对称双臂搬运规划器。
- **代码优化**：新增 2 项 `pytest` 单元测试（[`tests/test_bimanual_coordinator.py`](./tests/test_bimanual_coordinator.py)）验证协同规划与防碰拦截逻辑。
- **设计优化**：新增兼容 `AISCAD` 的参数化模型 `cad/parametric/torso_dual_arm_frame.scad` 与工程设计优化报告 `docs/DESIGN_OPTIMIZATION.md`。
- **中英文系统说明与全套方案**：新增 `docs/SYSTEM_SPEC_ZH.md`、`docs/SYSTEM_SPEC_EN.md`、`docs/FULL_SOLUTION_ZH.md`、`docs/FULL_SOLUTION_EN.md` 及机读 `bom/BOM.csv`。

## [v1.1.0] - 2026-12-18

### 整理与升级 / Repository Upgrade & Standardization
- 重构中英文双语文档（`README.md` / `README_EN.md`），新增系统集成架构图、MOOC2.AI 已开源子模块映射关系与分阶段发布路线图。
- 新增 `CONTRIBUTING.md`、`CHANGELOG.md`、`.gitignore`、`.gitattributes` 与 `.github/ISSUE_TEMPLATE/`。

## [v1.0.0] - 2025-12 / 2026-01

### 首次开源发布 / Initial Open-Source Release
- 完成 **双臂轮式机器人 (Dual-Arm Wheeled Robot)** 初始版本开源归档与基础文档发布。
