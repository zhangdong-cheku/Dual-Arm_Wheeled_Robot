import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "software"))
from bimanual_coordinator import (
    BimanualCommand,
    Point3D,
    build_symmetric_carry_command,
    validate_bimanual_command,
)


def test_symmetric_carry_plan():
    cmd = build_symmetric_carry_command(object_width_mm=240.0, reach_x_mm=280.0, lift_height_mm=300.0)
    ok, msg = validate_bimanual_command(cmd)
    assert ok and msg == "OK"
    assert cmd.left_target.y_mm == 120.0 and cmd.right_target.y_mm == -120.0


def test_collision_rejection():
    bad = BimanualCommand(
        lift_height_mm=200.0,
        turntable_deg=0.0,
        left_target=Point3D(250.0, 20.0, 1000.0),
        right_target=Point3D(250.0, -20.0, 1000.0),
        head_yaw_deg=0.0,
        head_pitch_deg=0.0,
    )
    ok, msg = validate_bimanual_command(bad)
    assert not ok and "collision" in msg.lower()
