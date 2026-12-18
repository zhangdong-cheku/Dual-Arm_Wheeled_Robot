<div align="center">

# Dual-Arm Wheeled Robot

**Open-Source Dual-Arm Wheeled Embodied Humanoid Integration Platform**  
Mobile Lift Chassis · Dual 6-DOF Articulated Arms · Dexterous Hand / Rotary Gripper · Bionic Head · Teleoperation & Imitation Learning

[![License: MIT](https://img.shields.io/badge/License-MIT-f59f00.svg)](./LICENSE)
[![Status](https://img.shields.io/badge/Status-In%20Active%20Development-2563eb.svg)](#open-source-subsystems--integration-map)
[![Ecosystem](https://img.shields.io/badge/MOOC2.AI-ZhangGong%20Garage-7c3aed.svg)](https://mooc2.ai)

[简体中文](./README.md) | **English**

</div>

---

## Overview

**Dual-Arm_Wheeled_Robot** is the flagship full-body embodied robotics integration platform by **MOOC2.AI · ZhangGong Garage** under the **[MIT License](./LICENSE)**.

Combining a wheeled mobile lift chassis, dual 6-DOF articulated manipulators, interchangeable end-effectors, a bionic perception head, and low-cost leader-arm teleoperation, it serves as the umbrella system uniting our independently open-sourced robotics modules into a complete mobile-manipulation platform.

> [!NOTE]
> **Active Development Status**: Full-body torso CAD, wiring harnesses, and bimanual coordination software are under active development and will be uploaded incrementally. All major hardware & control subsystems listed below are already open-sourced and ready to build today.

---

## System Integration Architecture

```mermaid
flowchart TB
    HEAD["Bionic Perception Head<br/>Embodied_Perception_Head"] --> TORSO["Torso & Bimanual Controller<br/>Dual-Arm_Wheeled_Robot"]
    TELEOP["Leader-Arm Teleoperation<br/>Embodied_Learning_Operator"] --> TORSO
    VISION["Hand Vision Perception<br/>Hand-Vision-Perception-System"] --> TORSO
    TORSO --> ARML["Left 6-DOF Arm<br/>6-DOF_Articulated_Robot_ArmV1"]
    TORSO --> ARMR["Right 6-DOF Arm<br/>6-DOF_Articulated_Robot_ArmV1"]
    ARML --> EEL["Dexterous Hand<br/>Multi-Finger-Dexterous-Manipulator"]
    ARMR --> EER["Rotary Wrist Gripper<br/>Rotary_Gripper_EE"]
    TORSO --> BASE["Mobile Lift Base<br/>VLS-AGV"]
```

---

## Open-Source Subsystems & Integration Map

| Subsystem | Repository | Status | Highlights |
|---|---|---|---|
| **Mobile Lift Chassis** | [`VLS-AGV`](https://github.com/zhangdong-cheku/VLS-AGV) | Released | 680×412×1121 mm drive chassis + 360° turntable + 700 mm vertical ball-screw lift |
| **Joint Actuators** | [`3D-Printed-Cycloidal-Drive-V2`](https://github.com/zhangdong-cheku/3D-Printed-Cycloidal-Drive-V2) | Released | 225:1 double-cycloidal 3D-printed actuator + ESP32 SimpleFOC + BLE host |
| **Dual Manipulator Arms** | [`6-DOF_Articulated_Robot_ArmV1`](https://github.com/zhangdong-cheku/6-DOF_Articulated_Robot_ArmV1) | Released | Low-cost 3D-printed 6-DOF arm with full SolidWorks/STEP CAD, BOM & FOC firmware |
| **End-Effectors** | [`Multi-Finger-Dexterous-Manipulator`](https://github.com/zhangdong-cheku/Multi-Finger-Dexterous-Manipulator) / [`Rotary_Gripper_EE`](https://github.com/zhangdong-cheku/Rotary_Gripper_EE) | Released | 10-servo dexterous hand (w/ Isaac Sim) & 4-servo BLE rotary gripper |
| **Perception Head** | [`Embodied_Perception_Head`](https://github.com/zhangdong-cheku/Embodied_Perception_Head) | Released | 16-servo animatronic head with 8-plate 3MF & Python GUI |
| **Teleoperation Leader** | [`Embodied_Learning_Operator`](https://github.com/zhangdong-cheku/Embodied_Learning_Operator) | Released | 4-ch AS5600 leader arm + 100 Hz UDP + PyBullet URDF sim |
| **Full-Body Integration** | **`Dual-Arm_Wheeled_Robot`** (this repo) | In Progress | Torso CAD assembly, power distribution & bimanual control stack |

---

## Target Application Domains

- **Hospitality & Retail Service**: Autonomous greeting, room/table delivery, bimanual tray clearing, and shelf restocking.
- **Healthcare & Lab Automation**: Closed-loop hospital logistics, elderly daily-living assistance, and 24/7 laboratory sample handling.
- **Flexible Manufacturing & Hazardous Inspection**: Dual-arm light assembly, multi-angle optical inspection, bin picking, and remote substation/radiation-zone operation.

---

## Roadmap

- [x] Open-source core hardware/firmware subsystems (chassis, actuators, arms, end-effectors, perception head, teleoperation)
- [ ] Publish full-body torso assembly CAD (SolidWorks / STEP / [`AISCAD`](https://github.com/zhangdong-cheku/AISCAD) parametric models)
- [ ] Publish full-body power distribution schematics and consolidated BOM
- [ ] Release bimanual teleoperation & simulation bundle (URDF / MuJoCo / Isaac Sim)

---

## Complete Engineering Suite & Turnkey Solution

This repository ships with **optimized firmware/code, AISCAD-compatible parametric CAD, bilingual system specs, a turnkey reproduction guide, machine-readable BOM, and automated `pytest` tests**:

| Deliverable | Path | Highlights |
|---|---|---|
| **English System Spec** | [`docs/SYSTEM_SPEC_EN.md`](./docs/SYSTEM_SPEC_EN.md) | Architecture, mechanical/electrical budgets, protocol & troubleshooting |
| **中文系统技术说明** | [`docs/SYSTEM_SPEC_ZH.md`](./docs/SYSTEM_SPEC_ZH.md) | Full Chinese technical specification |
| **Turnkey Full Solution** | [`docs/FULL_SOLUTION_EN.md`](./docs/FULL_SOLUTION_EN.md) / [中文](./docs/FULL_SOLUTION_ZH.md) | Sourcing, slicing profile, assembly, staged power-up & acceptance checks |
| **Design & Code Optimization** | [`docs/DESIGN_OPTIMIZATION.md`](./docs/DESIGN_OPTIMIZATION.md) | Tolerances, DFM, power/EMI design & firmware/SDK upgrades |
| **Parametric CAD (`.scad`)** | [`cad/parametric/torso_dual_arm_frame.scad`](./cad/parametric/torso_dual_arm_frame.scad) | Opens directly in [AISCAD](https://github.com/zhangdong-cheku/AISCAD) for tuning & simulation |
| **Machine-Readable BOM** | [`bom/BOM.csv`](./bom/BOM.csv) | Clean UTF-8 CSV ready for spreadsheets & sourcing |
| **Python SDK & Unit Tests** | [`software/bimanual_coordinator.py`](./software/bimanual_coordinator.py) · [`tests/test_bimanual_coordinator.py`](./tests/test_bimanual_coordinator.py) | Run `pytest -v tests/test_bimanual_coordinator.py` |

---

## Community & License

<p align="center">
  <img src="./QQ群/QQ群.png" alt="Community QQ Group QR Code" width="320"/>
</p>

Released under the **[MIT License](./LICENSE)**. See [CONTRIBUTING.md](./CONTRIBUTING.md) and [CHANGELOG.md](./CHANGELOG.md).

<!-- AISCAD_SECTION_START -->
## ⚡ AISCAD High-Precision Parametric CAD (`.scadz`) & Multi-Body Simulation (v1.5.0 · AISCAD v0.3.0+)

> **Required CAD & Simulation Tool**: All parametric CAD assets and multi-body mechanism assemblies in this repository have been refactored to **v1.5.0 high-precision native `.scadz` packages** powered by **[AISCAD (v0.3.0+)](https://github.com/zhangdong-cheku/AISCAD)**. Quantitatively verified at **Modeling Fidelity `99.0%` & Simulation Maturity `92.2%` (Overall `95.6%` ≥ 90%)**.

<p align="center">
  <img src="./aiscad/dual_arm_wheeled_robot_aiscad_sim.gif" alt="Dual-Arm_Wheeled_Robot AISCAD v0.3.0 High-Precision Physics Simulation GIF" width="700"/>
</p>

| Evaluation Metric | v1.5.0 (AISCAD v0.3.0) Verified Score | Architecture & Physics Details |
|---|---|---|
| **Modeling Fidelity** | **`99.0%`** (`29` parts / `37,192` triangles) | 29-part whole-body mobile manipulator (octagonal 4-wheel AGV base, depth camera, **2040 dual-rail torso mast with spinning 1605 ball-screw sliding shoulder truss**, sculpted bionic head, **left & right 3-DOF arms with native v0.3.0 coaxial `CYC52` joint drums** & cargo crate) + coordinated whole-body dynamics |
| **Simulation Maturity** | **`92.2%`** (`Rapier3D`, `23/35` active nodes) | Overall Maturity **`95.6%`** (zero solver stall, 28-frame live-recorded HQ GIF `656.8 KB`) |

| `.scadz` Archive | Type | How to Open & Simulate |
|---|---|---|
| **[`aiscad/Dual_Arm_Wheeled_Robot_AISCAD_Sim.scadz`](./aiscad/Dual_Arm_Wheeled_Robot_AISCAD_Sim.scadz)** | **⚡ v1.5.0 High-Fidelity Multi-Body Simulation Assembly** (`AISCAD v0.3.0+`) | Open in **[AISCAD v0.3.0+](https://github.com/zhangdong-cheku/AISCAD)** and click **"▶ Start Physics Simulation"** to reproduce the live dynamics above (see [`aiscad/README.md`](./aiscad/README.md)) |
| [`aiscad/torso_dual_arm_frame.scadz`](./aiscad/torso_dual_arm_frame.scadz) | Parametric Part/Kit `.scadz` (with `preview.stl`) | Open in AISCAD Customizer & export printable STL |
| [`cad/parametric/torso_dual_arm_frame.scadz`](./cad/parametric/torso_dual_arm_frame.scadz) | Parametric Part/Kit `.scadz` (with `preview.stl`) | Open in AISCAD Customizer & export printable STL |

---
<!-- AISCAD_SECTION_END -->
