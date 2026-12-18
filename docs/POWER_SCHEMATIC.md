# 24V 三总线隔离配电与硬件急停原理图 / 24V Triple-Bus Power & E-STOP Schematic

```mermaid
flowchart TD
    BAT["24V 20Ah LiFePO4 磷酸铁锂电池组 (BMS 50A)"] --> FUSE0["主熔断器 40A ANL"]
    FUSE0 --> BMS_SW["主船型电源开关"]
    BMS_SW --> ESTOP_COIL["22mm 双触点常闭急停开关 (控制 24V/60A 直流接触器线圈)"]
    ESTOP_COIL --> RELAY["主动力直流接触器 (按下急停 <20ms 切断全部运动母线)"]

    RELAY --> B1["总线 A (24V 直供 / 15A 保险): VLS-AGV 双轮步进 + GX80 升降驱动器"]
    RELAY --> DCDC15["同步降压 DC-DC 24V→15V 30A (450W)"]
    DCDC15 --> B2["总线 B (15V 星型汇流排 / 每臂 15A 保险): 左右 2×6-DOF 机械臂 (10块 DengFOC)"]

    BMS_SW --> DCDC5["隔离逻辑 DC-DC 24V→5V 12A (急停不断主控与图传)"]
    DCDC5 --> B3["总线 C (5V 逻辑与感知): 上位机 NUC/Jetson 逻辑 + 16路仿生感知头 PCA9685 + 雙末端夹爪"]
```

## 关键电气保护参数 / Protection Ratings
1. **急停不断感知与通信**：按下 22 mm 急停按钮瞬间断开接触器，切断 **24V 底盘/升降** 与 **15V 双臂 FOC 动力母线**，但保留 **5V 主控、Wi-Fi 图传与编码器读数**，便于故障排查与安全恢复。
2. **再生制动吸收**：15V 双臂汇流排并联 `2× 4700 μF / 35V` 低 ESR 电解电容 + `18V TVS` 阵列，吸收双臂同步急停下放时的反电动势尖峰。
