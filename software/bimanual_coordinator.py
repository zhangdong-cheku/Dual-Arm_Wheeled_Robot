"""Dual-Arm Wheeled Robot — Whole-Body Dimension Baseline & Collision-Envelope SDK (v1.3.0).

Subsystem dimensions aligned with measured CAD / URDF across the MOOC2.AI suite:
  - VLS-AGV top turntable deck @ lift=0: 440.0 mm
  - 2040 aluminum torso mast height to shoulder crossbeam: 460.0 mm -> Shoulder Z0 = 900.0 mm
  - Dual shoulder flange center span: 440.0 mm (SHOULDER_HALF_SPAN_MM = 220.0 mm)
  - 6-DOF Arm V1 URDF reach (a2=219 + a3=145 + d5=68): 432.0 mm per arm
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Tuple

AGV_DECK_Z0_MM = 440.0
TORSO_MAST_MM = 460.0
SHOULDER_Z0_MM = AGV_DECK_Z0_MM + TORSO_MAST_MM  # 900.0 mm at lift = 0
SHOULDER_HALF_SPAN_MM = 220.0                     # Left y=+220 mm, Right y=-220 mm
SINGLE_ARM_MAX_REACH_MM = 432.0                   # Exact 6-DOF Arm V1 URDF reach
MIN_ARM_SEPARATION_MM = 90.0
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
    """Check lift bounds, torso clearance, single-arm reachability, and left/right wrist separation."""
    if not (0.0 <= cmd.lift_height_mm <= MAX_LIFT_MM):
        return False, f"Lift height {cmd.lift_height_mm} mm outside [0, {MAX_LIFT_MM}]"
    sep = euclidean_distance(cmd.left_target, cmd.right_target)
    if sep < MIN_ARM_SEPARATION_MM:
        return False, f"Left/right wrist collision risk: separation {sep:.1f} mm < {MIN_ARM_SEPARATION_MM} mm"
    if cmd.left_target.x_mm < 60.0 or cmd.right_target.x_mm < 60.0:
        return False, "Wrist target too close to torso plane (x < 60 mm)"

    shoulder_z = SHOULDER_Z0_MM + cmd.lift_height_mm
    left_sh = Point3D(0.0, SHOULDER_HALF_SPAN_MM, shoulder_z)
    right_sh = Point3D(0.0, -SHOULDER_HALF_SPAN_MM, shoulder_z)
    if euclidean_distance(left_sh, cmd.left_target) > SINGLE_ARM_MAX_REACH_MM:
        return False, "Left wrist target exceeds 432 mm 6-DOF arm reach"
    if euclidean_distance(right_sh, cmd.right_target) > SINGLE_ARM_MAX_REACH_MM:
        return False, "Right wrist target exceeds 432 mm 6-DOF arm reach"
    return True, "OK"


def build_symmetric_carry_command(
    object_width_mm: float,
    reach_x_mm: float = 300.0,
    lift_height_mm: float = 250.0,
) -> BimanualCommand:
    """Plan a symmetric dual-arm carrying pose centered in front of the chassis."""
    half_w = max(MIN_ARM_SEPARATION_MM / 2.0, object_width_mm / 2.0)
    clamped_lift = min(MAX_LIFT_MM, max(0.0, lift_height_mm))
    z_wrist = SHOULDER_Z0_MM + clamped_lift
    cmd = BimanualCommand(
        lift_height_mm=clamped_lift,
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
