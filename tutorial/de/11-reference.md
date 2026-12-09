---
title: 11 Referenz: Modell, Parameter und Lizenzierung
description: Referenzmodelldateien (MuJoCo XML / STL), Firmware-Parameter, die vier Referenzsequenzen, verifizierter Stand und Lizenzierung.
---

# 11 Referenz: Modell, Parameter und Lizenzierung

## 11.1 Referenzmodelldateien

Die Simulation verwendet MuJoCo MJCF (`.xml` + `.stl`-Meshes) und teilt das Design der Hardware:

| Datei | Beschreibung |
|---|---|
| `hardware/v1/robot_v1.xml` | Hauptmodell (Geometrie/Masse an die Hardware angepasst) |
| `hardware/v1/meshes/*.stl` | 6 STL-Meshes, die sich zu 4 gedruckten Gruppen zusammensetzen (Grundplatte/Gehäuse, Schulterhalterung, Oberarmhalterung/Ellenbogenhalterung, Unterarm) |
| `hardware/v1/meshes/print_mass_model.json` | Gedruckte Massentabelle pro Teil (15 % Infill) |

Es ist keine URDF enthalten; für die ROS-Nutzung exportieren Sie eine aus dem CAD/den Meshes oben.

## 11.2 Firmware-Parameter (`firmware/sr_support_b_s3mini_lsm6ds3/include/config.h`, `servo_profile.h`)

| Parameter | Wert | Bedeutung |
|---|---|---|
| `POLICY_DT` / `CTRL_PERIOD_US` | 0.02 s / 20000 µs | 50-Hz-Regelperiode |
| `MAX_CMD_RATE` | 0.08 rad/tick | Stellratenbegrenzung des Ausgangs (4 rad/s) |
| `FALL_UP_Z` | 0.30 | Up_z-Schwelle des Fall-Gates |
| `FALL_W_QUIET` | 0.9 rad/s | Winkelgeschwindigkeits-Schwelle des Fall-Gates |
| `FALL_CONFIRM_TICKS` | 25 | Bestätigung des Fall-Gates (0,5 s) |
| `EXEC_STEPS_PER_WP` | 20 | Ticks pro Referenzwegpunkt |
| `EXEC_RETRACT_RATE` | 0.033 rad/tick | Einfahrrate |
| `EXEC_DONE_TICKS` | 50 | Aufeinanderfolgende Steh-Ticks bis zum Abschluss |
| `EXEC_TIMEOUT_MS` | 14000 | Timeout pro Referenz |
| `EXEC_COOLDOWN_TICKS` | 75 | Abklingzeit nach done/Timeout (1,5 s) |
| `EXEC_SWITCH_TICKS` | 15 | Bestätigungs-Ticks für Posenumschaltung |
| `EXEC_SWITCH_UP` | 0.60 | Maximales up_z für eine Umschaltung |
| `EXEC_SWITCH_W` | 0.8 rad/s | Maximale Winkelgeschwindigkeit für eine Umschaltung |
| `EXEC_MIN_SWITCH_AGE` | 25 | Frühester Tick für eine Umschaltung |
| `EXEC_MAX_SWITCHES` | 5 | Maximale Umschaltungen pro Lauf |
| `EXEC_NEUTRAL_MAX` | 120 | Maximale Neutral-Einfahr-Ticks |
| `SERVO_SHOULDER_CENTER_US` | 1500 | Nullpunkt-Puls der Schulter (Firmware-Standard; nach der Kalibrierung hat der NVS-Wert Vorrang, maßgeblich ist das Nullen per [Seite 05](./05-zero-tool.md)) |
| `SERVO_CENTER_US` | 1500 | Nullpunkt-Puls des Ellenbogens (dito) |
| `SERVO_US_PER_RAD` | 572.96 | 1800 µs / π (180°-Verfahrweg des MG90S) |
| `SERVO_MIN_US` / `SERVO_MAX_US` | 600 / 2400 µs | PWM-Ausgangsbegrenzung (50 Hz, 14-Bit-LEDC) |
| `Q_HALF_RANGE` | 1.45 rad | Gelenkgrenze für die Policy-Ausgabe und manuelle `m`-Befehle (Schulter/Ellenbogen gleich) |
| `SERVO_SHOULDER_SIGN/ELBOW_SIGN` | −1 / −1 | Servorichtung |
| `IMU_I2C_ADDR` | 0x6A | LSM6DS3 (WHO_AM_I 0x69), 104 Hz, ±4 g, ±500 dps |
| `IMU_YAW90` | 1 | IMU um 90° gedreht montiert (Koordinatenumrechnung) |
| `MAHONY_KP` / `ACCEL_TRUST_BAND` | 6.0 / 2.5 m/s² | Lagefilter: Beschleunigungs-Korrekturverstärkung / Vertrauensband |
| `WIFI_AP_SSID` / `WIFI_AP_PASS` | SR-Support / srsupport | Hotspot (`w` schaltet ihn um; beim Booten an) |

## 11.3 Referenzsequenzen (Schulter, Ellenbogen; rad; wertgleich mit `training/b_line/getup_reference_b39.py`)

| Pose | Sequenz |
|---|---|
| `roll_pos` | `[1.75,-0.90] → [-0.25,-0.90] → retract` |
| `roll_neg` | `[-1.80,0.70]` direkter Druck mit voller Geschwindigkeit (Halten ≤40 Ticks) → Keilpumpen `[-1.80,0.35] → [-1.80,0.05]` ×2 (je Halten ≤30) → Fallback: `[0.35,0.70] → [0.35,1.10] → [-1.80,0.05]` (Whip-Slam, Halten ≤40) → finales Halten ≤90 → einfahren |
| `pitch_pos` | `[-1.32,1.45] → [-0.25,1.45] → retract` |
| `pitch_neg` | `[-1.32,-1.65] → [-0.25,-1.65] → retract` |

> Wegpunkt-Gelenkwinkel jenseits von `±1.45 rad` gibt der Ausführer direkt aus; begrenzt wird
> letztlich durch die PWM-Grenzen 600–2400 µs. Die Sequenzwerte sind wertgleich mit
> `training/b_line/getup_reference_b39.py`.

## 11.4 Verifizierter Stand und Werksprüfung (2026-12-09, Nachtest)

- **Werksprüfung**: Jedes fertige Gerät erhält vor der Auslieferung – pro Gerät definierte und in
  NVS gespeicherte Servo-Nullpunkte ([Seite 05](./05-zero-tool.md)), Gyro- +
  Beschleunigungs-Nullpunkt-Kalibrierung (NVS) und einen Aufrichtest in vier Richtungen;
- Alle vier Aufrichtrichtungen wurden am realen Roboter bestanden (ESP32-S3 SuperMini + LSM6DS3 + 2× MG90S):
  meistens **direktes Aufstehen** (etwa 3 s); rollt der Körper gelegentlich über die Senkrechte auf
  die andere Seite, schließt der Pose-Replan-Fallback den Vorgang ab (Nachtest 2026-12-09: alle
  6 Kippversuche endeten im Stand, 2 beim ersten Versuch, längster etwa 28 s);
- Endgültiges `roll_neg`-Rezept: direkter Druck über den vollen Verfahrweg + Ellenbogen-Keilpumpen
  ×2, Whip-Slam-Wiederholung als Fallback (das frühere Überroll- + Neuplanungs-Schema ist außer
  Betrieb);
- Die Zustandsmaschine wurde zusätzlich mit der Beschleunigungs-Bias-Kalibrierung korrigiert
  (siehe [Seite 06, 6.2](./06-debug-and-calibrate.md)); die Liegeposen stimmen jetzt mit dem
  realen Roboter überein;
- Im Simulationsmodell mit 1×-Masse lässt sich `roll_neg` weiterhin nicht reproduzieren
  (Armmasse/Reibung weichen ab); das ist eine bekannte Modelllücke – die Hardware-Firmware wird
  auf der Hardware validiert.

## 11.5 Lizenzierung

- B-Line-Firmware/Trainingscode: MIT / Apache-2.0;
- B-Line-CAD/STL: CERN-OHL-S-2.0 (starke Reziprozität – prüfen Sie die Pflichten vor kommerzieller
  Nutzung);
- SelfRisingRobot: keine Lizenz; dieses Tutorial enthält keinen Code, keine Wegpunkte und keine
  Modelle davon;
- Patent CN109693729A/B: Führen Sie vor kommerzieller Nutzung eine FTO-Prüfung durch.

---

[← Zurück zum Tutorial-Inhalt](./index.md)
