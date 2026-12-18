# 双臂轮式具身机器人 — 系统技术规格说明书（中文）

[English System Specification](./SYSTEM_SPEC_EN.md) | [完整项目全套方案](./FULL_SOLUTION_ZH.md) | [设计优化指南](./DESIGN_OPTIMIZATION.md) | [返回主页](../README.md)

---

## 1. 系统定位与总体架构

**双臂轮式具身机器人 (`Dual-Arm_Wheeled_Robot`)** 是 **MOOC2.AI · 墨刻具身工场 · 张工的车库** 开源具身机器人硬件与软件生态的核心组成模块（开源协议：`MIT`）。

```mermaid
flowchart TB
    MECH["机械与结构层<br/>SolidWorks / STEP / STL / 参数化 .scad"] --> ACT["执行与传感层<br/>电机 / 舵机 / 编码器 / 视觉模组"]
    ACT --> MCU["嵌入式控制层<br/>ESP32 / ESP32-S3 / Mega2560 闭环与安全保护"]
    MCU <-->|"串口 / BLE / Wi-Fi UDP"| SDK["上位机与 SDK 层<br/>software/bimanual_coordinator.py + pytest 测试套件"]
    SDK --> ECO["MOOC2.AI 具身生态<br/>AISCAD 仿真 / 遥操作 / 整机集成"]
```

## 2. 机械子系统规范

- **结构与运动学参数**：模块化整机集成：底盘 [`VLS-AGV`](https://github.com/zhangdong-cheku/VLS-AGV) + 参数化躯干 [`torso_dual_arm_frame.scad`](../cad/parametric/torso_dual_arm_frame.scad)（肩距 `440 mm`）+ 左右双 [`6-DOF_Articulated_Robot_ArmV1`](https://github.com/zhangdong-cheku/6-DOF_Articulated_Robot_ArmV1) + 末端灵巧手/夹爪 + 顶部 [`Embodied_Perception_Head`](https://github.com/zhangdong-cheku/Embodied_Perception_Head)。
- **参数化设计优化件**：[`cad/parametric/torso_dual_arm_frame.scad`](../cad/parametric/torso_dual_arm_frame.scad)（参数化 2020 铝型材双臂躯干与肩部法兰总装框架（下接 VLS-AGV、左右接双 6-DOF 臂、顶接仿生感知头））
- **制造与切片工艺**：肩部转接法兰 PETG-CF / 铝合金机加工（≥ 6 mm 厚）| 走线卡扣 PETG 40% 填充

## 3. 电气与供电系统规范

- **核心电控与配电**：集中式 `24V LiFePO4 (20Ah)` 主电池 → 三路隔离降压配电：(1) `24V` 直供底盘与升降步进；(2) `15V / 25A` 降压供双臂 10 路 2-FOC 关节；(3) `5V / 15A` 供感知头、末端舵机与上位机（Jetson/Mini-PC）；总线串接 40A 空气开关与急停继电器。
- **共地与保护规范**：所有执行器动力电源（5V/12V/15V/24V）均须独立供电并与主控逻辑地单点共地；调试阶段优先使用带过流限流保护的直流稳压电源。

## 4. 通信协议与软件栈规范

- **通信协议**：上位机（Python / ROS 2）统一调度：底盘 BLE/串口 + 双臂 BLE 多机协议 + 头部/末端 USB 串口 + 主手 ELO `100 Hz` UDP 遥操作输入。
- **核心 Python SDK**：[`software/bimanual_coordinator.py`](../software/bimanual_coordinator.py)
- **自动化验证套件**：[`tests/test_bimanual_coordinator.py`](../tests/test_bimanual_coordinator.py)（通过 `pytest` 离线验证核心算法、协议编解码与安全限幅逻辑）

## 5. 安全联锁与故障排查

| 故障现象 | 常见原因 | 排查与解决措施 |
|---|---|---|
| 上电无响应或频繁复位 | 动力电源压降过大或未共地 | 检查独立供电电流裕量并在电源入口并联大容量低 ESR 滤波电容 |
| 机构卡滞、异响或背隙偏大 | 3D 打印孔径收缩、未涂润滑脂或偏心组装 | 按 [设计优化指南](./DESIGN_OPTIMIZATION.md) 调整 `.scad` 间隙并涂抹虎头 0# 润滑脂 |
| 无线/串口断连或误动作 | 波特率不匹配、Wi-Fi 非 2.4GHz 或未设安全限位 | 核对 115200 bps / 2.4GHz 网络；固件与 SDK 均已内置断连保护与软限位 |
