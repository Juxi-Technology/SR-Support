---
title: 01 Basics
description: SR-Support working principle, specifications and BOM.
---

# 01 Basics

## 1.1 Working principle

SR-Support is a 2-DOF (shoulder + elbow) active self-righting device:

- **Mechanism**: a two-joint arm mounted on a square base; the shoulder swings about the body's
  long axis and the elbow folds the forearm;
- **Sensing**: a 6-axis IMU provides the attitude quaternion; the firmware classifies each fall
  into one of four poses (`pitch_pos/neg`, `roll_pos/neg`, see
  [page 06](./06-debug-and-calibrate.md) 6.5) from the body-frame up vector;
- **Actuation**: a reference-sequence executor - each pose has a waypoint schedule
  (20 ticks per waypoint, 0.08 rad/tick slew) that plants/levers the arm to roll the body back
  upright; `roll_neg` additionally uses elbow-wedge pumps and a whip-slam fallback;
- **Fallbacks**: 14 s timeout, pose re-planning and automatic retry after the fall gate;
  `roll_neg` uses per-stage adaptive holds and exits to retract as soon as it is upright;
- **Verified**: all four get-up directions are verified on the real robot: most get-ups are direct (about 3 s), and occasional over-rolls are caught by the pose-replan fallback (at most about 28 s in the 2026-12-09 re-test); the same model drives the MuJoCo simulation and the live hardware twin ([page 09](./09-mujoco.md)).

## 1.2 Overview

| Item | Specification |
|---|---|
| Base | ~88 × 82 mm, 68 mm tall (bottom plate + shoulder servo mount, 3D printed) |
| Arm | Shoulder axis 56 mm above the base, elbow 40.1 mm above the shoulder; forearm strut ~17 cm (12 mm tube) |
| Mass | ~136 g (estimate from the v1 model with 2× MG90S; weigh the real unit) |
| Shoulder | MG90S; manual and policy limits ±1.45 rad (sim joint range `[-1.07, +2.07]`) |
| Elbow | MG90S; manual and policy limits ±1.45 rad |
| Controller | ESP32-S3 SuperMini (4 MB Flash, native USB-C; Arduino framework / PlatformIO) |
| Attitude | LSM6DS3 6-axis IMU (I²C address 0x6A, 100 kHz, WHO_AM_I 0x69) |
| Servo drive | ESP32 LEDC, 50 Hz, 14 bit, 600–2400 µs pulse width |

## 1.3 BOM

| Category | Part | Qty | Notes |
|---|---|---|---|
| Structure | 3D printed: bottom plate, shoulder servo mount, elbow servo mount, top strut | 1 each | PETG or PLA, 15% infill; leave 0.3–0.5 mm clearance in the servo bays for the MG90S outline; servo horns are the ones bundled with the servos |
| Actuation | MG90S 180° PWM micro servo | 2 | Metal gears, ~13 g; ~1.8 kg·cm at 4.8 V / 2.2 kg·cm at 6 V |
| Controller | ESP32-S3 SuperMini | 1 | 4 MB Flash, castellated edge pads, native USB-C |
| Sensor | LSM6DS3 6-axis IMU module | 1 | 3.3 V supply (VIN through the module's onboard LDO) |
| Adapter | Servo carrier board (SuperMini + LSM6DS3 + two servo connectors) | 1 | Castellated SMD pads, servo headers, power jumper JP1; wiring on [page 04, section 4.4](./04-assembly.md) |
| Wiring | USB-C data cable, Dupont wires, servo extensions | several | — |
| Power | Servo supply 5 V / ≥5 A | 1 | One 5 V supply feeds both the SuperMini 5V pad and the servo rail (common ground); **verified for all four get-up directions** |

> The MG90S has metal gears - a stall rarely strips them, but a held stall overheats the motor and draws high current. While debugging, never hold a stall for
> more than 1 s and do not park the arm against a mechanical stop (see
> [page 10](./10-troubleshooting.md)).

---

[← Back to the tutorial contents](./index.md)
