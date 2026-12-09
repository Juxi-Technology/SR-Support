---
title: SR-Support Self-Righting Robot Tutorial
description: Complete tutorial for the SR-Support 2-DOF self-righting device, from basics and environment setup to flashing, assembly, zeroing, calibration, self-righting usage and troubleshooting.
---

# SR-Support Self-Righting Robot Tutorial

[简体中文](../zh-hans/index.md) · [繁體中文](../zh-hant/index.md) · [English](../en/index.md) · [日本語](../ja/index.md) · [한국어](../ko/index.md) · [Deutsch](../de/index.md) · [Français](../fr/index.md) · [Español](../es/index.md) · [Italiano](../it/index.md) · [Português (BR)](../pt-br/index.md) · [Português (PT)](../pt-pt/index.md)


SR-Support is a low-cost active self-righting device based on a 2-DOF arm. After tipping in
any direction it plants its two-joint arm on the ground, rolls and levers itself back upright.
This tutorial is organized as a reading order covering the full path from scratch to a
verified build.

## Reading order

| # | Page | Content | Note |
|---|---|---|---|
| 01 | [Basics](./01-basics.md) | Working principle, specs, BOM | read first |
| 02 | [Environment setup](./02-environment.md) | Create/activate `.venv`, prebuilt firmware + flash tools (Flash Download Tool / esptool), computer-side tools and MuJoCo env, optional PlatformIO, serial port | **do this first** |
| 03 | [Flash the main firmware](./03-build-flash.md) | Prebuilt bin (recommended for customers) or a PlatformIO source build, serial commands, boot behavior | skippable for stock units |
| 04 | [Assembly: print, build, wire](./04-assembly.md) | Printed parts, horn index and centering, wiring table, IMU mounting | skippable for stock units |
| 05 | [Zero-calibration](./05-zero-tool.md) | Arrow-key jog + `z` zeroing (after re-indexing/re-assembly) | **required for DIY builds**; skippable for stock units |
| 06 | [Debug and calibration](./06-debug-and-calibrate.md) | Whole-robot check and calibration: telemetry, IMU, servos, center check, four lying poses, fall gate | |
| 07 | [Self-righting usage and monitoring](./07-self-righting.md) | Four fall directions, expected motion, monitoring and logs | |
| 08 | [WiFi status page and provisioning](./08-wifi.md) | Hotspot, status page, home-WiFi provisioning | optional |
| 09 | [MuJoCo simulation and live twin](./09-mujoco.md) | Local four-pose simulation window, WiFi live twin, telemetry logging | optional |
| 10 | [Troubleshooting](./10-troubleshooting.md) | Common symptoms and fixes | reference |
| 11 | [Reference: model, parameters, licensing](./11-reference.md) | Model files (XML/STL), parameters, reference sequences, licensing | reference |

## Factory state of a finished unit (two reading paths)

This tutorial serves two audiences - pick the path that matches yours:

| Reader | Factory state | Recommended path |
|---|---|---|
| **Finished-unit user** | Assembled and wired, firmware flashed, **calibrated** (servo zeros and IMU accel zeros calibrated and saved to NVS), **tested** (all four get-up directions verified per unit) | Go straight to [07 usage](./07-self-righting.md), [08 WiFi provisioning](./08-wifi.md) and [09 MuJoCo simulation and live twin](./09-mujoco.md) (optional); keep [10](./10-troubleshooting.md)/[11](./11-reference.md) for reference. **Pages 02/03/04/05/06 are only needed for firmware upgrades, servo/IMU replacement or horn re-mounting**; to use the twin/telemetry tools on page 09, first install the computer-side tools from page 02. |
| **Kit / DIY builder** | Starts from parts | Follow [01](./01-basics.md) → [02](./02-environment.md) → [03 flash](./03-build-flash.md) → [04 assembly](./04-assembly.md) → [05 zeroing (required)](./05-zero-tool.md) → [06 debug/calibration](./06-debug-and-calibrate.md) → [07](./07-self-righting.md) end to end. Both zeroing (05) and calibration (06) happen **after full assembly and flashing**: `z` does not use the IMU and works in any pose; `c` needs the assembled robot standing level. |

> Recommended first-use check for a finished unit: power up upright → confirm `up≈(0,0,1)` →
> tip it once in each of the four directions per [page 07](./07-self-righting.md) and
> confirm it stands up.

## Prerequisites

- SR-Support mechanical parts (bottom plate, shoulder servo mount, elbow servo mount, top strut; printing and assembly on [page 04](./04-assembly.md));
- ESP32-S3 SuperMini (4 MB Flash) + LSM6DS3 IMU + servo carrier board;
- 2× MG90S (180° PWM micro servo);
- A servo power supply (5 V / ≥5 A) and a USB-C data cable;
- A computer with the environment from [page 02](./02-environment.md).

## Verified status (2026-12-09)

The fall-and-get-up test has passed in all four directions on the real robot
(SuperMini + LSM6DS3 + MG90S): most get-ups are **direct** (about 3 s), and when the body
occasionally rolls past upright to the other side the pose-replan fallback completes the
get-up; in the 2026-12-09 re-test all 6 tips ended standing (2 on the first attempt, longest
about 28 s). Arrow-key zero calibration with NVS persistence across power cycles
([page 05](./05-zero-tool.md)), the WiFi status page and home-network provisioning
([page 08](./08-wifi.md)), and the MuJoCo live twin ([page 09](./09-mujoco.md)) have all
been verified on hardware.

## Safety

> - Hold the robot on first power-up, keep a 30 cm clear area, and send `x` or cut servo power
>   on any anomaly;
> - Never stall a servo longer than 1 s; do not let the case exceed 60 °C;
> - the servo supply **5 V / ≥5 A** (verified for all four get-up directions);
> - anything above 5 V goes to the servo rail only - **never** to the ESP32 5V/3V3;
> - Everything shares one ground; power-up order is in [page 04](./04-assembly.md).
