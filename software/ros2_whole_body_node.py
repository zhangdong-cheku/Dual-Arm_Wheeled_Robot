"""Unified Whole-Body Middleware Router for Dual-Arm Wheeled Robot (v1.3.0).

Translates coordinated whole-body setpoints into native hardware frames for:
  1) VLS-AGV (`SPEEDL<l>,R<r>`, `LIFT <mm>`, `TURN <deg>`)
  2) Left & Right 6-DOF Arms (Big-endian BLE struct packet `0xAA 0x55 0x03 0x01 ...`, IDs 1..5 & 6..10)
  3) Embodied Perception Head (`S10,<pitch>;11,<yaw>\n`)
"""

from __future__ import annotations

import struct
from typing import Dict, Sequence


def pack_arm_ble_struct(joint_deg_5: Sequence[float], start_device_id: int = 1) -> bytes:
    if len(joint_deg_5) != 5:
        raise ValueError("Expected 5 arm joint angles")
    buf = bytearray([0xAA, 0x55, 0x03, 0x01, 5])
    for idx, deg in enumerate(joint_deg_5):
        dev_id = (start_device_id + idx) & 0xFF
        raw = max(-32768, min(32767, int(round(float(deg) * 10.0))))
        buf.extend(struct.pack(">Bh", dev_id, raw))
    return bytes(buf)


def compile_whole_body_dispatch(
    *,
    agv_left_pct: int,
    agv_right_pct: int,
    lift_mm: float,
    turntable_deg: float,
    left_arm_deg: Sequence[float],
    right_arm_deg: Sequence[float],
    head_yaw_deg: float = 90.0,
    head_pitch_deg: float = 90.0,
) -> Dict[str, object]:
    speed_cmd = "S\n" if (agv_left_pct == 0 and agv_right_pct == 0) else f"SPEEDL{agv_left_pct},R{agv_right_pct}\n"
    pitch_clamped = max(45, min(135, int(round(head_pitch_deg))))
    yaw_clamped = max(40, min(140, int(round(head_yaw_deg))))
    return {
        "agv_serial_ble": [
            speed_cmd,
            f"LIFT {max(0.0, min(700.0, float(lift_mm))):.1f}\n",
            f"TURN {max(0.0, min(360.0, float(turntable_deg))):.1f}\n",
        ],
        "left_arm_ble_pkt": pack_arm_ble_struct(left_arm_deg, start_device_id=1),
        "right_arm_ble_pkt": pack_arm_ble_struct(right_arm_deg, start_device_id=6),
        "head_serial": f"S10,{pitch_clamped};11,{yaw_clamped}\n",
    }
