import sys
from pathlib import Path
import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "software"))
from bimanual_coordinator import (
    BimanualCommand,
    Point3D,
    build_symmetric_carry_command,
    validate_bimanual_command,
)
from ros2_whole_body_node import compile_whole_body_dispatch


def test_symmetric_carry_valid():
    cmd = build_symmetric_carry_command(object_width_mm=280.0, reach_x_mm=320.0, lift_height_mm=300.0)
    ok, msg = validate_bimanual_command(cmd)
    assert ok and msg == "OK"
    assert cmd.left_target.y_mm == 140.0 and cmd.right_target.y_mm == -140.0


def test_wrist_collision_and_overreach_rejected():
    bad_collision = BimanualCommand(
        lift_height_mm=100.0,
        turntable_deg=0.0,
        left_target=Point3D(250.0, 20.0, 1000.0),
        right_target=Point3D(250.0, -20.0, 1000.0),
        head_yaw_deg=0.0,
        head_pitch_deg=0.0,
    )
    ok, reason = validate_bimanual_command(bad_collision)
    assert not ok and "collision" in reason

    bad_reach = BimanualCommand(
        lift_height_mm=100.0,
        turntable_deg=0.0,
        left_target=Point3D(600.0, 220.0, 1000.0),
        right_target=Point3D(600.0, -220.0, 1000.0),
        head_yaw_deg=0.0,
        head_pitch_deg=0.0,
    )
    ok2, reason2 = validate_bimanual_command(bad_reach)
    assert not ok2 and "432 mm" in reason2


def test_whole_body_middleware_dispatch():
    out = compile_whole_body_dispatch(
        agv_left_pct=60,
        agv_right_pct=60,
        lift_mm=240.0,
        turntable_deg=45.0,
        left_arm_deg=[10, 20, -30, 0, 15],
        right_arm_deg=[-10, 20, -30, 0, 15],
        head_yaw_deg=95,
        head_pitch_deg=80,
    )
    assert out["agv_serial_ble"][0] == "SPEEDL60,R60\n"
    assert out["left_arm_ble_pkt"][:5] == bytes([0xAA, 0x55, 0x03, 0x01, 5])
    assert out["right_arm_ble_pkt"][5] == 6  # Right arm starts at ID 6
    assert out["head_serial"] == "S10,80;11,95\n"
    assert (REPO_ROOT / "urdf" / "dual_arm_wheeled_robot.urdf").exists()
