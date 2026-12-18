# 设计优化与代码升级报告 / Design & Code Optimization Guide

> 适用项目：**双臂轮式具身机器人 (`Dual-Arm_Wheeled_Robot`)** · 开源协议：`MIT` · 参数化 CAD 兼容 **[AISCAD](https://github.com/zhangdong-cheku/AISCAD)**

---

## 一、参数化 CAD 设计优化（AISCAD / OpenSCAD 原生兼容）

- **新增参数化模型**：[`../cad/parametric/torso_dual_arm_frame.scad`](../cad/parametric/torso_dual_arm_frame.scad)
- **解决的工程痛点**：参数化 2020 铝型材双臂躯干与肩部法兰总装框架（下接 VLS-AGV、左右接双 6-DOF 臂、顶接仿生感知头）
- **English Summary**: Parametric 2020 aluminum torso frame uniting VLS-AGV, dual 6-DOF arms (±220 mm shoulders), and bionic head

> [!TIP]
> 直接在 **[AISCAD](https://github.com/zhangdong-cheku/AISCAD)** 中打开 `.scad` 文件，即可实时拖动右侧参数滑块调节公差与尺寸、执行多零件 `.scadz` 拆解与体素 FEM 校核，并一键导出 `.STL` / `.STEP` / `.3MF` 用于 3D 打印。

---

## 二、机械结构、3D 打印 DFM 与电控设计优化（中文）

1. **三层重心与刚度平衡**：躯干立柱选用 2020/4040 欧标铝型材配 45° 斜撑角码，避免双臂各承载 1 kg 前伸时躯干产生低频晃动。
2. **双臂防自碰安全包络**：在软件层强制维护双腕 `90 mm` 安全隔离球与躯干 `x ≥ 60 mm` 禁区，杜绝遥操作误动作撞击躯干或相互碰撞。
3. **三级隔离配电与软启动**：双臂 10 路 FOC、底盘 24V 步进与 5V 逻辑/舵机采用独立 DC-DC 与共地点（单点接地），消除大电流切换时的通信丢包。
4. **一键整机联仿**：可将 [`torso_dual_arm_frame.scad`](../cad/parametric/torso_dual_arm_frame.scad) 直接导入 [`AISCAD`](https://github.com/zhangdong-cheku/AISCAD) 执行多零件拆解与重心/受力预估。

### 推荐 3D 打印与加工工艺参数
- `肩部转接法兰 PETG-CF / 铝合金机加工（≥ 6 mm 厚）| 走线卡扣 PETG 40% 填充`

---

## 三、Mechanical, DFM & Electrical Optimizations (English)

1. **Torso Stiffness**: Use 2020/4040 aluminum extrusions with 45° gussets to prevent low-frequency sway under dual-arm payloads.
2. **Bimanual Collision Envelope**: Enforce the `90 mm` inter-wrist sphere and `x ≥ 60 mm` torso keep-out zone in `bimanual_coordinator.py`.
3. **Isolated 3-Rail Power**: Separate 24V motors, 15V FOC arms, and 5V compute/servos with single-point ground star bonding.
4. **AISCAD Pre-Validation**: Open [`torso_dual_arm_frame.scad`](../cad/parametric/torso_dual_arm_frame.scad) in `AISCAD` for exploded assembly checks.

---

## 四、代码架构与安全优化摘要 / Code Optimization Summary

### 中文
- 新增双臂与移动升降协同任务参考 SDK [`software/bimanual_coordinator.py`](../software/bimanual_coordinator.py)：实现升降行程约束（`0~700 mm`）、躯干防碰撞安全面（`x ≥ 60 mm`）、双腕最小防碰球距离校验（`≥ 90 mm`）及对称双臂搬运规划器。
- 新增 2 项 `pytest` 单元测试（[`tests/test_bimanual_coordinator.py`](../tests/test_bimanual_coordinator.py)）验证协同规划与防碰拦截逻辑。

### English
- Added bimanual + mobile-lift coordinator SDK [`software/bimanual_coordinator.py`](../software/bimanual_coordinator.py) enforcing vertical stroke limits (`0–700 mm`), torso clearance (`x ≥ 60 mm`), inter-wrist anti-collision sphere (`≥ 90 mm`), and symmetric carry planning.
- Added 2 `pytest` unit tests in [`tests/test_bimanual_coordinator.py`](../tests/test_bimanual_coordinator.py).

### 本地自动化测试命令 / Verification Command
```bash
pytest -v tests/test_bimanual_coordinator.py
```
