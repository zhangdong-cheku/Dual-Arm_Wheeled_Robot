# Dual-Arm Wheeled Robot — Complete End-to-End Turnkey Project Solution

[中文全套方案](./FULL_SOLUTION_ZH.md) | [English System Spec](./SYSTEM_SPEC_EN.md) | [Design Optimization Guide](./DESIGN_OPTIMIZATION.md) | [Machine-Readable BOM.csv](../bom/BOM.csv)

---

## Phase 1: BOM Sourcing & Budget

- **Estimated Hardware Budget**: 整机硬件总预算约 ¥8,600 ~ ¥9,500（按模块可分期复刻）
- **Machine-Readable BOM**: [`../bom/BOM.csv`](../bom/BOM.csv)

| Category | Component | Specification | Qty | Ref Unit Price (CNY) | Notes |
|---|---|---|---:|---:|---|
| 移动底盘 | VLS-AGV 垂直升降小车 | 完整子系统 | 1套 | ¥2400 | 见 VLS-AGV 仓库 |
| 双臂本体 | 6-DOF_Articulated_Robot_ArmV1 | 左右各 1 条 | 2套 | ¥1250 | 共 10 路 FOC 关节 |
| 末端执行器 | 灵巧手 + 旋转夹爪 | 左右末端组合 | 1套 | ¥420 | 见对应末端仓库 |
| 感知头部 | Embodied_Perception_Head | 16路仿生头 | 1套 | ¥390 | 见感知头仓库 |
| 躯干框架 | 2020/4040 铝型材 + 法兰 + 紧固件 | 按 torso_dual_arm_frame.scad | 1套 | ¥320 | 含 45° 加强角码 |
| 能源配电 | 24V 20Ah 磷酸铁锂 + 15V/5V DC-DC + 急停 | 含 40A 断路器 | 1套 | ¥780 | 三路独立配电 |
| 主控算力 | Mini-PC / Jetson Orin Nano | Ubuntu / Windows | 1台 | ¥1800 | 双臂规划与视觉推理 |

---

## Phase 2: 3D Printing, Fabrication & Parametric Tuning

1. Fabricate baseline mechanical parts from the repository's `.SLDPRT` / `.STEP` / `.STL` / `.3MF` files.
2. Open [`../cad/parametric/torso_dual_arm_frame.scad`](../cad/parametric/torso_dual_arm_frame.scad) in **[AISCAD](https://github.com/zhangdong-cheku/AISCAD)** or OpenSCAD to customize clearances/dimensions for your printer and export `.STL`.
3. **Recommended Print Profile**: `肩部转接法兰 PETG-CF / 铝合金机加工（≥ 6 mm 厚）| 走线卡扣 PETG 40% 填充`

---

## Phase 3: Mechanical Assembly & Lubrication

1. Press-fit brass heat-set inserts vertically at `240–260 °C` and allow full cooling before assembly.
2. Center every servo to `90°` under power **before** fastening horns; lubricate all cycloidal/gear meshes with NLGI #0 grease prior to closing housings.
3. Hand-verify full smooth range of motion with zero binding before energizing motors.

---

## Phase 4: Electrical Wiring & Staged Power-Up

- **Electrical Architecture**: Central `24V 20Ah LiFePO4` pack → 3 isolated rails: (1) `24V` chassis/lift steppers; (2) `15V / 25A` buck for 10 dual-arm FOC joints; (3) `5V / 15A` for head, end-effectors & compute; protected by 40A breaker & E-STOP relay.
- **Safe Bring-Up Sequence**:
  1. Continuity-check main power rails for shorts with power off.
  2. Power MCU over USB alone; flash firmware and verify sensor/serial telemetry.
  3. Enable a current-limited DC bench supply on the actuator bus and test each axis at low speed.

---

## Phase 5: Firmware Flashing, SDK & Automated Tests

1. Flash firmware per the main [README_EN.md](../README_EN.md), substituting your local Wi-Fi SSID/password or joint IDs.
2. Run offline automated verification tests:
   ```bash
   python -m pytest -v tests/test_bimanual_coordinator.py
   ```
3. Reference SDK module: [`../software/bimanual_coordinator.py`](../software/bimanual_coordinator.py)

---

## Phase 6: Commissioning & Acceptance Checklist

- [ ] 按电源时序（先 5V 逻辑 → 再 15V 双臂 → 最后 24V 底盘）上电，急停按钮可瞬间切断动力母线。
- [ ] 运行 `pytest tests/test_bimanual_coordinator.py` 验证对称搬运规划与碰撞拦截通过（2/2）。
- [ ] 在 `AISCAD` 打开 `cad/parametric/torso_dual_arm_frame.scad` 校核肩距 `440 mm` 与底盘孔位。
