---
title: 04 Assembly: print, build, wire
description: Printing, servo horn re-index and centering, wiring table, IMU mounting orientation and power-up order for SR-Support.
---

# 04 Assembly: print, build, wire

> **Finished-unit users can skip this page**: the factory has completed the printing, assembly,
> wiring and harness inspection (see the factory state in [index](./index.md)). Follow this page
> only when building from parts or replacing components.

## 4.1 Printing and inspection

1. Print the bottom plate, shoulder servo mount, elbow servo mount and top strut (1 each);
2. Check the base outline (~88 × 82 mm) and total height (68 mm) with calipers;
3. Check that the servo bays fit the **21T** horn and only drive screws once there is no
   interference; the MG90S has metal gears, but an over-tight bay still pinches the servo case and
   binds the gear train - relieve the bay first, then mount;
4. Weigh every printed part and record it (against `hardware/v1/meshes/print_mass_model.json`);
   the whole robot is about 136 g (estimate; trust the
   measured weight).

## 4.2 Servo preparation (firmware zero and horn installation)

1. **Wire and flash first**: wire both servos, the IMU, servo power and the common ground per
   the table in 4.4 (mechanical parts not mounted yet; the main firmware needs the IMU to
   boot), then flash the main firmware per [page 03, section 3.1](./03-build-flash.md);
2. **Power on to the firmware zero**: open the 115200 serial port (serial tools / serial
   assistant on [page 03, section 3.3](./03-build-flash.md)) and power up; after boot the
   firmware drives both servos to q=0 (default center pulses 1500 / 1500 µs). When
   `servo start q: 0.00 0.00 rad` and `ready; send g to run` (or `autorun on: ...`) appear,
   the servos are at the zero;
3. **Power off**: unplug the servo power (USB may stay connected) and confirm both servos are
   no longer loaded;
4. **Install the horns**: mount the shoulder horn so the upper arm is vertical, and the elbow
   horn so the forearm is in line with the upper arm; the MG90S horn is plastic - do not
   overtighten the self-tapping screws, and after tightening check the travel by hand for
   binding;
5. Direction convention (matches the simulator): `shoulder +q` moves the upper arm toward **−Y**,
   `elbow +q` moves the forearm toward **+X**; firmware defaults are
   `SERVO_SHOULDER_SIGN=-1`, `SERVO_ELBOW_SIGN=-1`.

> The firmware default centers 1500 / 1500 µs are the MG90S's nominal center; if the unit was
> calibrated before, the NVS zero overrides the defaults (read the actual values with `k`) -
> before mounting, trust the `servo start q` log line and `k`. Alternatively (equivalent,
> optional) type `e` in the serial send box and press Enter to put both servos at the fixed
> 1520 µs reference pose and mount there (see the command table on
> [page 03](./03-build-flash.md)); either way the [page 05](./05-zero-tool.md) `z` command
> does the final precise zeroing.

> The horn index is only a **coarse centering**. The precise zero must be set after the robot is
> fully assembled and the main firmware flashed ([page 03](./03-build-flash.md)), using the
> [page 05 zero calibration](./05-zero-tool.md): declare the visually vertical pose q=0 (`z` does
> not use the IMU and works in any pose); the result is stored in NVS automatically, survives
> power cycles and needs no config change or reflash. Even if the horn was not mounted straight
> during assembly, this sets the zero; only when one side lacks travel (the servo clamps at
> 600/2400 µs) do you need to pull the horn and re-index (about 1-2 teeth on the MG90S). The horn
> index determines how the travel splits between the two sides; the firmware joint limits
> (`Q_SHOULDER_MIN/MAX`, `Q_ELBOW_MIN/MAX`) must match the real travel - do not widen them.
> If the zero moves noticeably from the old value, shift all sequence waypoints as described on
> page 05, otherwise the physical get-up poses drift.

## 4.3 Base and arm assembly

1. Fix the bottom plate and the shoulder servo mount together with M3 screws to form the base
   (total height ~68 mm);
2. Install the shoulder servo in the shoulder mount, horn facing up; fix the MG90S with 2
   self-tapping screws and do not crack the plastic case;
3. Attach the elbow servo mount to the shoulder horn and tighten (it forms the upper arm);
   install the elbow servo in the elbow mount;
4. Connect the top strut (forearm) to the elbow horn;
5. After assembly, move the arm to vertical by hand (`q≈0`) and confirm it matches the servo
   center.

## 4.4 Wiring

The robot integrates the SuperMini, the LSM6DS3, the servo supply and both servo
channels on one servo carrier board (`hardware/s3mini-lsm6ds3/carrier-board/`); without the
carrier board, wire the same-named nets by hand - the connections are unchanged.

| Device | SuperMini / carrier board | Notes |
|---|---|---|
| SuperMini 5V / GND | U1 `5V` / `GND` (carrier `5V` net, J1 through F1) | Powered from J1 5 V; USB-C for data/debug |
| IMU VIN | U2 `VIN` ← `3V3` | 3.3 V logic supply |
| IMU SDA | U2 `SDA` ← GP6 | I²C 0x6A, 100 kHz |
| IMU SCL | U2 `SCL` ← GP7 | I²C 0x6A, 100 kHz |
| IMU CS / SA0 | `CS` → 3V3, `SA0` → GND | CS high selects I²C; SA0 to GND gives address 0x6A |
| Shoulder servo | J2: `SIG` ← GP4, `V+` ← `SERVO_V+`, `GND` | 50 Hz PWM; J2 = shoulder |
| Elbow servo | J3: `SIG` ← GP5, `V+` ← `SERVO_V+`, `GND` | 50 Hz PWM; J3 = elbow |
| Servo power | J1 `+5V` / `GND` | 5 V / ≥5 A; F1 resettable fuse 3 A, C1 1000 µF |
| External servo supply (optional) | J4 `+V`, JP1 to 2-3 | Only when the servo voltage is above 5 V; JP1 1-2 (default) = onboard 5 V |
| Status LED (optional) | GP2 → R1 → D1 → GND | |
| Test pads | TP_TX / TP_RX / TP_GND / TP_GP1 / TP_GP3 | For debugging |

Notes:

- `3V3` carries logic loads only (SuperMini + IMU + LED); **servo V+ must never connect to
  3V3**; U2's own `3V3` pin is the LDO output and stays unconnected;
- J1 takes 5 V only. To run the servos at a higher voltage, short JP1 2-3 and feed J4 from the
  external supply; **never feed high voltage into J1**, or the SuperMini is destroyed;
- Check the servo plug order against the real parts (SIG / V+ / GND) - reversed polarity
  destroys the servo or the board; J2 is the shoulder, J3 the elbow - do not swap them;
- Keep the I²C wires short (<10 cm) and do not run them alongside the servo power wires over a
  long distance; the module has 4.7 k pull-ups;
- On first power-up leave the servos disconnected and verify the J2/J3 V+ voltage and polarity
  with a multimeter; then connect one servo and test, and both last;
- Power while debugging: flashing, serial monitoring and `c` calibration need only USB (the
  servos may stay unpowered); `t` / `z` / `e` need J1 powered. In normal operation J1 takes the
  5 V supply and USB carries data only;
- Wiring order: common ground and signals → J1 5 V on → USB when the serial port is needed;
  reverse when powering down.

## 4.5 IMU mounting orientation

The LSM6DS3 module plugs into U2 on the carrier board (a 2×6 socket), so its position is fixed
by the carrier board. The firmware enables `IMU_YAW90` to convert the up vector from the IMU
frame into body coordinates:

```c
up_body = (up_imu.y, -up_imu.x, up_imu.z)
```

**Power-up self-check** (possible once the IMU is mounted and the firmware flashed):

1. Stand the robot upright and still; telemetry must read `up ≈ (0, 0, +1)`;
2. Lay the top toward +X, −X, −Y and +Y in turn; `up` must match the lying-pose table in
   [page 06, 6.5](./06-debug-and-calibrate.md): `(-1,0,0)`, `(+1,0,0)`, `(0,+1,0)`, `(0,-1,0)`;
3. If a horizontal component has the opposite sign, flip the IMU X / Y signs with `i` / `j` and
   re-check; if the two horizontal axes are swapped (the module is rotated 90°), the mounting
   does not match `IMU_YAW90` - remount the module, or change `IMU_YAW90` and the mapping in
   `config.h` and reflash.

Seen from below, the two servos are ordered **shoulder (lower) → elbow (upper)**; do not swap
them when mounting the horns or wiring.

After power-up, re-check the upright and four lying-pose `up` readings as described on the
[page 06 debug page](./06-debug-and-calibrate.md).

---

[← Back to the tutorial contents](./index.md)
