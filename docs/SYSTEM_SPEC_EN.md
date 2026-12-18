# Dual-Arm Wheeled Robot — System Technical Specification (English)

[中文系统说明](./SYSTEM_SPEC_ZH.md) | [Complete Turnkey Solution](./FULL_SOLUTION_EN.md) | [Design Optimization Guide](./DESIGN_OPTIMIZATION.md) | [Back to README](../README_EN.md)

---

## 1. System Scope & Architecture

**Dual-Arm Wheeled Robot (`Dual-Arm_Wheeled_Robot`)** is an open-source robotics module in the **MOOC2.AI · ZhangGong Garage** ecosystem (License: `MIT`).

```mermaid
flowchart TB
    MECH["Mechanical Layer<br/>SolidWorks / STEP / STL / Parametric .scad"] --> ACT["Actuation & Sensing Layer<br/>Motors / Servos / Encoders / Cameras"]
    ACT --> MCU["Embedded Firmware Layer<br/>ESP32 / ESP32-S3 / Mega2560 + Failsafes"]
    MCU <-->|"Serial / BLE / Wi-Fi UDP"| SDK["Host SDK & Testing Layer<br/>software/bimanual_coordinator.py + pytest Suite"]
    SDK --> ECO["MOOC2.AI Ecosystem<br/>AISCAD Simulation / Teleop / Full-Body Integration"]
```

## 2. Mechanical Subsystem Specification

- **Structure & Kinematics**: Full-body modular integration: `VLS-AGV` base + parametric torso (`440 mm` shoulder span) + dual `6-DOF_Articulated_Robot_ArmV1` + dexterous hand/gripper + `Embodied_Perception_Head`.
- **Parametric CAD Add-on**: [`cad/parametric/torso_dual_arm_frame.scad`](../cad/parametric/torso_dual_arm_frame.scad) (Parametric 2020 aluminum torso frame uniting VLS-AGV, dual 6-DOF arms (±220 mm shoulders), and bionic head)
- **Fabrication Profile**: `肩部转接法兰 PETG-CF / 铝合金机加工（≥ 6 mm 厚）| 走线卡扣 PETG 40% 填充`

## 3. Electrical & Power Subsystem

- **Electronics & Power Budget**: Central `24V 20Ah LiFePO4` pack → 3 isolated rails: (1) `24V` chassis/lift steppers; (2) `15V / 25A` buck for 10 dual-arm FOC joints; (3) `5V / 15A` for head, end-effectors & compute; protected by 40A breaker & E-STOP relay.
- **Grounding & Protection**: Always power high-current actuators from a dedicated DC rail sharing a single-point common GND with the microcontroller. Use a current-limited bench PSU during initial bring-up.

## 4. Communication Protocol & Software Stack

- **Protocol Specification**: Central compute (Python / ROS 2) orchestrating chassis BLE/Serial, dual-arm BLE packets, head/EE USB serial, and 100 Hz ELO UDP teleoperation.
- **Reference Python SDK**: [`software/bimanual_coordinator.py`](../software/bimanual_coordinator.py)
- **Automated Test Suite**: [`tests/test_bimanual_coordinator.py`](../tests/test_bimanual_coordinator.py) (`pytest` verified offline)

## 5. Safety Interlocks & Troubleshooting

| Symptom | Likely Cause | Corrective Action |
|---|---|---|
| MCU resets during motion | Power rail brownout or missing common GND | Use dedicated high-current PSU + bulk low-ESR capacitor on power bus |
| Mechanical binding or backlash | Printer tolerance shrinkage or missing grease | Tune clearance in `.scad` per [DESIGN_OPTIMIZATION.md](./DESIGN_OPTIMIZATION.md) and apply NLGI #0 grease |
| Serial / BLE / UDP timeout | Baud/subnet mismatch or missing 2.4GHz Wi-Fi | Verify `115200 bps` / 2.4GHz SSID; firmware & SDK include disconnect failsafes & soft limits |
