---
title: 05 Zero-calibration (arrow keys; required for DIY builds)
description: Jog the arm to the visual center with arrow keys and declare it q=0; required for every DIY build, and after re-indexing a horn or re-assembly.
---

# 05 Zero-calibration (arrow keys; required for DIY builds)

The servo zeros and the IMU accel zeros are calibrated and saved per unit at the factory
(NVS, kept across power cycles), so a stock unit needs nothing here. A **DIY build must do this
page**: a hand-assembled arm will almost never sit exactly at the center. Even if the horn was
not mounted exactly at the firmware zero, you can fix it here - jog the arm to visually vertical
with the arrow keys and press `z` to declare the **current** pose q=0. The `z` command does not
use the IMU and works at any pose or horn index.

Come back when: a horn was re-indexed, the arm was disassembled/re-assembled, a servo was
replaced, the IMU was replaced/re-mounted (recalibrate the accel), or the arm no longer rests at
the visual center after retracting.

> `z` only shifts the software zero; it does **not** change how the horn index splits the travel
> (PWM 600–2400 µs). If after zeroing one direction runs out of travel (the servo clamps at
> 600/2400 µs and the arm cannot reach a required sequence angle), pull the horn and re-index
> it (about 1-2 teeth on the MG90S), then come back and zero again.

Timing: after the robot is fully assembled and the main firmware is flashed (the DIY path
runs 03 → 04 → 05).

## 5.1 Principle

The firmware defines q=0 as the visual center: arm vertical, both links in one line. The `z`
command is an encoder-style zero: it makes the **current** joint positions q=0 and prints the
corresponding center pulse widths.

## 5.2 Procedure

1. Connect both the battery and USB (servos powered) and run this in the `SR-Support` folder
   with `.venv` activated:

   ```bash
   python tools/hw_shoulder_range.py
   ```

   Close any serial assistant/monitor first (they hold the port); the keys in the window
   below are read by this tool, no serial assistant is needed. Serial tools / the Windows
   UartAssist download are on [page 03, section 3.3](./03-build-flash.md).

   A persistent four-line display updates in place:

   ```
   Up/Dn=BigArm  L/R=SmallArm  Sh:fast
   z=SetCenter  k=Read  n=Home  q=Quit
   SmallArm: +0.000 rad (  +0 deg)
   BigArm:   +0.000 rad (  +0 deg)
   ```

2. Jog with the arrow keys: `↑`/`↓` = big arm ±0.05 rad, `←`/`→` = small arm ±0.05 rad
   (Shift = ±0.20) until the arm looks **vertical and aligned**;
3. Press `z`; the firmware prints:

   ```text
   zero set: shoulder XXXX us, elbow XXXX us (current pose is now q = 0; saved)
   ```

4. Sanity check: press `n` (home), jog a little, home again - the arm must return to the visual
   center you just defined.

## 5.3 Saving, checking, and resetting

Every change through `z`, `o`, or `p` is written to NVS and loaded again at boot, so the zero
survives a power cycle and no reflash is needed to keep it. When happy:

1. Disconnect power and power up again; the arm must return to the pose you just defined;
2. Press `k`; the two pulse values must match what `z` printed;
3. If the zero moved much from the old one (servo swap, horn re-index), shift every waypoint of
   `EXEC_REF*` and `training/b_line/getup_reference_b39.py` by the same offsets (shoulder/elbow
   each −Δ rad), reflash, and re-test all four directions ([page 07](./07-self-righting.md)).
   A trim of a few degrees can skip this;
4. To drop the stored zero and return to the firmware default, send `q` from a serial monitor.

## 5.4 Related commands

| Command | Function |
|---|---|
| `z` | Current pose becomes q=0 for both joints; prints the new center pulses and saves them to NVS |
| `k` | Read the current center pulses (shoulder/elbow, µs) |
| `o` / `p` | Shoulder center ±10 µs trim, applied and saved to NVS immediately |
| `q` | Clear the stored centers and return to the firmware defaults (serial monitor, not the tool's quit key) |

> Reflashing the `0x0` factory image clears NVS (centers and IMU bias); redo the zeroing and
> `c` afterwards. PlatformIO `-t upload` keeps the calibration
> ([page 03, 3.1](./03-build-flash.md)).

---

[← Back to the tutorial contents](./index.md)
