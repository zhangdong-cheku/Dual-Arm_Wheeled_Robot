# 双臂轮式具身机器人 — 完整项目全套实施方案（从零复刻到联调验收）

[English Full Solution](./FULL_SOLUTION_EN.md) | [中文系统说明](./SYSTEM_SPEC_ZH.md) | [设计优化指南](./DESIGN_OPTIMIZATION.md) | [机读 BOM.csv](../bom/BOM.csv)

---

## 阶段一：物料采购与预算清单

- **整套预估预算**：整机硬件总预算约 ¥8,600 ~ ¥9,500（按模块可分期复刻）
- **可导入采购软件的机读清单**：[`../bom/BOM.csv`](../bom/BOM.csv)

| 类别 | 器件名称 | 规格型号 | 数量 | 参考单价 | 备注 |
|---|---|---|---:|---:|---|
| 移动底盘 | VLS-AGV 垂直升降小车 | 完整子系统 | 1套 | ¥2400 | 见 VLS-AGV 仓库 |
| 双臂本体 | 6-DOF_Articulated_Robot_ArmV1 | 左右各 1 条 | 2套 | ¥1250 | 共 10 路 FOC 关节 |
| 末端执行器 | 灵巧手 + 旋转夹爪 | 左右末端组合 | 1套 | ¥420 | 见对应末端仓库 |
| 感知头部 | Embodied_Perception_Head | 16路仿生头 | 1套 | ¥390 | 见感知头仓库 |
| 躯干框架 | 2020/4040 铝型材 + 法兰 + 紧固件 | 按 torso_dual_arm_frame.scad | 1套 | ¥320 | 含 45° 加强角码 |
| 能源配电 | 24V 20Ah 磷酸铁锂 + 15V/5V DC-DC + 急停 | 含 40A 断路器 | 1套 | ¥780 | 三路独立配电 |
| 主控算力 | Mini-PC / Jetson Orin Nano | Ubuntu / Windows | 1台 | ¥1800 | 双臂规划与视觉推理 |

---

## 阶段二：3D 打印、机加工与参数化定制

1. **原始 CAD 加工**：使用仓库现有 SolidWorks / `.STEP` / `.STL` / `.3MF` 文件切片或委托机加工。
2. **参数化增强件**：在 **[AISCAD](https://github.com/zhangdong-cheku/AISCAD)** 或 OpenSCAD 中打开 [`../cad/parametric/torso_dual_arm_frame.scad`](../cad/parametric/torso_dual_arm_frame.scad)，按实测打印机公差微调并导出 `.STL` 打印。
3. **推荐打印工艺**：`肩部转接法兰 PETG-CF / 铝合金机加工（≥ 6 mm 厚）| 走线卡扣 PETG 40% 填充`

---

## 阶段三：机械装配与润滑动调

1. 核对全部轴承、热熔铜螺母、销轴与紧固件数量，先用烙铁（`240°C~260°C`）垂直压入所有热熔螺母并冷却定型。
2. 涉及舵机类关节，**严禁在未上电归中前紧固摇臂**；涉及摆线/齿轮类关节，合盖前务必在齿面和滚子处均匀涂抹低黏度润滑脂（虎头 0#）。
3. 机械总装完成后先手动盘动各自由度，确认全程顺滑无干涉后再接入电机动力。

---

## 阶段四：电气接线与分级上电检查

- **电控方案**：集中式 `24V LiFePO4 (20Ah)` 主电池 → 三路隔离降压配电：(1) `24V` 直供底盘与升降步进；(2) `15V / 25A` 降压供双臂 10 路 2-FOC 关节；(3) `5V / 15A` 供感知头、末端舵机与上位机（Jetson/Mini-PC）；总线串接 40A 空气开关与急停继电器。
- **分级上电准则**：
  1. 断电状态下使用万用表蜂鸣档确认主电源正负极无短路。
  2. 先仅给主控板 USB 供电，烧录固件并确认串口/传感器读数正常。
  3. 再接入经限流设置的动力电源，空载低速验证每个执行器旋转方向与软限位。

---

## 阶段五：固件烧录、Python SDK 部署与自动化测试

1. 按仓库主 [README.md](../README.md) 及子目录固件说明烧录对应下位机程序（所有 Wi-Fi 凭据与设备 ID 已脱敏为占位符，请按实际环境填写）。
2. 安装 Python 依赖并执行离线回归单元测试：
   ```bash
   python -m pytest -v tests/test_bimanual_coordinator.py
   ```
3. 核心 SDK 入口：[`../software/bimanual_coordinator.py`](../software/bimanual_coordinator.py)

---

## 阶段六：整机联调验收清单（Acceptance Checklist）

- [ ] 按电源时序（先 5V 逻辑 → 再 15V 双臂 → 最后 24V 底盘）上电，急停按钮可瞬间切断动力母线。
- [ ] 运行 `pytest tests/test_bimanual_coordinator.py` 验证对称搬运规划与碰撞拦截通过（2/2）。
- [ ] 在 `AISCAD` 打开 `cad/parametric/torso_dual_arm_frame.scad` 校核肩距 `440 mm` 与底盘孔位。

---

## 阶段七：开源平台维护与同步发布

完成二次开发或硬件改版后，可参考工作区根目录的 `OPEN_SOURCE_PUBLISH_GUIDE.md` 或使用标准 Git 工作流同步至 GitHub / Gitee / GitCode（务必确保不提交 `~$*` 锁文件、`__pycache__` 及个人 Wi-Fi 密码）。
