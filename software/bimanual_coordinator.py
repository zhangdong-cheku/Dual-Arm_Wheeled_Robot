"""Dual-Arm Wheeled Robot — Coordinated Task & Collision-Envelope Reference SDK.

Unifies MOOC2.AI hardware subsystems:
  - Mobile lift base: VLS-AGV (0..700 mm lift, yaw turntable)
  - Dual arms: 2x 6-DOF_Articulated_Robot_ArmV1 (left & right shoulder offsets)
  - Head: Embodied_Perception_Head (pan/tilt gaze target)
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Dict, Tuple

SHOULDER_HALF_SPAN_MM = 220.0   # Left shoulder y=+220 mm, Right shoulder y=-220 mm
MIN_ARM_SEPARATION_MM = 90.0    # Safety keep-out sphere between left & right wrists
MAX_LIFT_MM = 700.0


@dataclass(frozen=True)
class Point3D:
    x_mm: float
    y_mm: float
    z_mm: float


@dataclass(frozen=True)
class BimanualCommand:
    lift_height_mm: float
    turntable_deg: float
    left_target: Point3D
    right_target: Point3D
    head_yaw_deg: float
    head_pitch_deg: float


def euclidean_distance(a: Point3D, b: Point3D) -> float:
    return math.sqrt((a.x_mm - b.x_mm) ** 2 + (a.y_mm - b.y_mm) ** 2 + (a.z_mm - b.z_mm) ** 2)


def validate_bimanual_command(cmd: BimanualCommand) -> Tuple[bool, str]:
    """Check lift bounds, torso clearance, and left/right wrist separation."""
    if not (0.0 <= cmd.lift_height_mm <= MAX_LIFT_MM):
        return False, f"Lift height {cmd.lift_height_mm} mm outside [0, {MAX_LIFT_MM}]"
    sep = euclidean_distance(cmd.left_target, cmd.right_target)
    if sep < MIN_ARM_SEPARATION_MM:
        return False, f"Left/right wrist collision risk: separation {sep:.1f} mm < {MIN_ARM_SEPARATION_MM} mm"
    if cmd.left_target.x_mm < 60.0 or cmd.right_target.x_mm < 60.0:
        return False, "Wrist target too close to torso plane (x < 60 mm)"
    return True, "OK"


def build_symmetric_carry_command(
    object_width_mm: float,
    reach_x_mm: float = 300.0,
    lift_height_mm: float = 250.0,
) -> BimanualCommand:
    """Plan a symmetric dual-arm carrying pose centered in front of the chassis."""
    half_w = max(MIN_ARM_SEPARATION_MM / 2.0, object_width_mm / 2.0)
    z_wrist = 900.0 + min(MAX_LIFT_MM, max(0.0, lift_height_mm))
    cmd = BimanualCommand(
        lift_height_mm=min(MAX_LIFT_MM, max(0.0, lift_height_mm)),
        turntable_deg=0.0,
        left_target=Point3D(reach_x_mm, half_w, z_wrist),
        right_target=Point3D(reach_x_mm, -half_w, z_wrist),
        head_yaw_deg=0.0,
        head_pitch_deg=-15.0,
    )
    ok, msg = validate_bimanual_command(cmd)
    if not ok:
        raise ValueError(msg)
    return cmd
