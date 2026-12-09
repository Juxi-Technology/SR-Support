---
title: 11 Reference: model, parameters and licensing
description: Reference model files (MuJoCo XML / STL), firmware parameters, the four reference sequences, verified status and licensing.
---

# 11 Reference: model, parameters and licensing

## 11.1 Reference model files

The simulation uses MuJoCo MJCF (`.xml` + `.stl` meshes), sharing a common source with the
hardware (the in-house v1 design):

| File | Description |
|---|---|
| `hardware/v1/robot_v1.xml` | Main model (geometry/mass matched to the hardware) |
| `hardware/v1/meshes/*.stl` | 6 STL meshes that assemble into 4 printed groups (base plate/shell, shoulder mount, upper-arm bracket/elbow mount, forearm) |
| `hardware/v1/meshes/print_mass_model.json` | Per-part printed mass table (15% infill) |

No URDF is bundled; for ROS use, export one from the CAD/meshes above.

## 11.2 Firmware parameters (`firmware/sr_support_b_s3mini_lsm6ds3/include/config.h`, `servo_profile.h`)

| Parameter | Value | Meaning |
|---|---|---|
| `POLICY_DT` / `CTRL_PERIOD_US` | 0.02 s / 20000 µs | 50 Hz control period |
| `MAX_CMD_RATE` | 0.08 rad/tick | Output slew limit (4 rad/s) |
| `FALL_UP_Z` | 0.30 | Fall-gate up_z threshold |
| `FALL_W_QUIET` | 0.9 rad/s | Fall-gate angular-rate threshold |
| `FALL_CONFIRM_TICKS` | 25 | Fall-gate confirmation (0.5 s) |
| `EXEC_STEPS_PER_WP` | 20 | Ticks per reference waypoint |
| `EXEC_RETRACT_RATE` | 0.033 rad/tick | Retract rate |
| `EXEC_DONE_TICKS` | 50 | Consecutive standing ticks to finish |
| `EXEC_TIMEOUT_MS` | 14000 | Per-reference timeout |
| `EXEC_COOLDOWN_TICKS` | 75 | Cooldown after done/timeout (1.5 s) |
| `EXEC_SWITCH_TICKS` | 15 | Pose-switch confirmation ticks |
| `EXEC_SWITCH_UP` | 0.60 | Max up_z for a switch |
| `EXEC_SWITCH_W` | 0.8 rad/s | Max angular rate for a switch |
| `EXEC_MIN_SWITCH_AGE` | 25 | Earliest tick for a switch |
| `EXEC_MAX_SWITCHES` | 5 | Max switches per run |
| `EXEC_NEUTRAL_MAX` | 120 | Max neutral-retract ticks |
| `SERVO_SHOULDER_CENTER_US` | 1500 | Shoulder zero pulse (firmware default; after calibration the NVS value takes precedence - zero per [page 05](./05-zero-tool.md)) |
| `SERVO_CENTER_US` | 1500 | Elbow zero pulse (same) |
| `SERVO_US_PER_RAD` | 572.96 | 1800 µs / π (MG90S 180° travel) |
| `SERVO_MIN_US` / `SERVO_MAX_US` | 600 / 2400 µs | PWM output clamp (50 Hz, 14-bit LEDC) |
| `Q_HALF_RANGE` | 1.45 rad | Joint limit for the policy output and `m` manual commands (shoulder/elbow alike) |
| `SERVO_SHOULDER_SIGN/ELBOW_SIGN` | −1 / −1 | Servo direction |
| `IMU_I2C_ADDR` | 0x6A | LSM6DS3 (WHO_AM_I 0x69), 104 Hz, ±4 g, ±500 dps |
| `IMU_YAW90` | 1 | IMU mounted 90° rotated |
| `MAHONY_KP` / `ACCEL_TRUST_BAND` | 6.0 / 2.5 m/s² | Attitude filter: accel-correction gain / trust band |
| `WIFI_AP_SSID` / `WIFI_AP_PASS` | SR-Support / srsupport | Hotspot (`w` toggles it; on at boot) |

## 11.3 Reference sequences (shoulder, elbow; rad; value-for-value with `training/b_line/getup_reference_b39.py`)

| Pose | Sequence |
|---|---|
| `roll_pos` | `[1.75,-0.90] → [-0.25,-0.90] → retract` |
| `roll_neg` | `[-1.80,0.70]` full-speed direct press (hold ≤40 ticks) → wedge pumps `[-1.80,0.35] → [-1.80,0.05]` ×2 (each hold ≤30) → fallback: `[0.35,0.70] → [0.35,1.10] → [-1.80,0.05]` (whip-slam, hold ≤40) → final hold ≤90 → retract |
| `pitch_pos` | `[-1.32,1.45] → [-0.25,1.45] → retract` |
| `pitch_neg` | `[-1.32,-1.65] → [-0.25,-1.65] → retract` |

> Waypoints beyond `±1.45 rad` are issued by the executor as they are and finally cut off by
> the PWM 600–2400 µs clamp; the sequence values are value-for-value synced with
> `training/b_line/getup_reference_b39.py`.

## 11.4 Verified status and factory inspection (2026-12-09 re-test)

- **Factory inspection**: every finished unit, before shipping - servo zeros defined per unit
  and saved to NVS ([page 05](./05-zero-tool.md)), IMU gyro and accelerometer zero calibration
  (NVS), and a get-up test in all four directions;
- All four get-up directions passed on the real robot (ESP32-S3 SuperMini + LSM6DS3 + 2× MG90S):
  most get-ups are **direct** (about 3 s); when the body occasionally rolls past upright to the
  other side, the pose-replan fallback completes it (2026-12-09 re-test: all 6 tips ended
  standing, 2 first-try, longest about 28 s);
- `roll_neg` final recipe: full-travel direct press + elbow-wedge pumps ×2, whip-slam retry as
  fallback (the earlier roll-over + re-plan scheme is retired);
- The attitude pipeline was additionally corrected with IMU accel-zero calibration (see
  [page 06, 6.2](./06-debug-and-calibrate.md)); lying poses now match the real robot;
- `roll_neg` still does not reproduce in the 1× mass simulation model (arm mass/friction
  differ); that is a known model gap - the hardware firmware is validated on hardware.

## 11.5 Licensing

- B-line firmware/training code: MIT / Apache-2.0;
- B-line CAD/STL: CERN-OHL-S-2.0 (strong reciprocity — check obligations before commercial use);
- SelfRisingRobot: no license; this tutorial contains none of its code, waypoints or models;
- Patent CN109693729A/B: perform an FTO review before commercial use.

---

[← Back to the tutorial contents](./index.md)
