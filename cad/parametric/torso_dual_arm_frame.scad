// ============================================================================
// Dual-Arm_Wheeled_Robot — Parametric Dual-Arm Torso & Shoulder Mount Assembly
// Integrates VLS-AGV (bottom), 2x 6-DOF Arms (left/right), and Bionic Head (top)
// Open in AISCAD for multi-part disassembly & rigid-body simulation
// ============================================================================

$fn = 48;

torso_w         = 440.0;   // Shoulder-to-shoulder span (y = +/-220 mm)
torso_d         = 140.0;
torso_h         = 360.0;
extrusion_size  = 20.0;
plate_t         = 8.0;
shoulder_flange = 86.0;

module alu_beam(len) {
    color([0.78, 0.80, 0.84]) cube([extrusion_size, extrusion_size, len]);
}

// 4 vertical 2020 torso uprights
for (x = [0, torso_d - extrusion_size], y = [-torso_w / 4, torso_w / 4 - extrusion_size]) {
    translate([x, y, 0]) alu_beam(torso_h);
}

// Bottom VLS-AGV 2020 adapter plate
color([0.25, 0.30, 0.38])
    translate([-10, -torso_w / 4 - 10, -plate_t])
        cube([torso_d + 20, torso_w / 2 + 20, plate_t]);

// Upper shoulder crossbar
color([0.20, 0.45, 0.72])
    translate([0, -torso_w / 2, torso_h - 40])
        cube([torso_d, torso_w, 40]);

// Left & Right 6-DOF Arm shoulder mounting flanges
for (side = [-1, 1]) {
    color([0.92, 0.62, 0.12])
        translate([torso_d / 2, side * (torso_w / 2), torso_h - 20])
            rotate([90, 0, 0])
                cylinder(h = 10, d = shoulder_flange, center = true);
}

// Top neck pedestal for Embodied_Perception_Head
color([0.15, 0.62, 0.55])
    translate([torso_d / 2, 0, torso_h])
        cylinder(h = 45, d = 76);
