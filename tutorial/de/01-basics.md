---
title: 01 Grundlagen
description: Funktionsprinzip, Spezifikationen und Stückliste des SR-Support.
---

# 01 Grundlagen

## 1.1 Funktionsprinzip

SR-Support ist ein aktives Selbstaufrichtungsgerät mit 2 DOF (Schulter + Ellenbogen):

- **Mechanik**: ein zweigelenkiger Arm auf einer quadratischen Basis; die Schulter schwenkt um die
  Längsachse des Körpers und der Ellenbogen klappt den Unterarm ein;
- **Sensorik**: eine 6-Achsen-IMU liefert das Lage-Quaternion; die Firmware ordnet jeden Sturz
  anhand des Hochvektors im Körperkoordinatensystem einer von vier Posen zu (`pitch_pos/neg`,
  `roll_pos/neg`, siehe [Seite 06](./06-debug-and-calibrate.md) 6.5);
- **Aktorik**: ein Referenzsequenz-Ausführer – jede Pose hat einen Wegpunktplan
  (20 Ticks pro Wegpunkt, 0,08 rad/Tick Stellrate), der den Arm aufsetzt/abhebelt, um den Körper
  wieder aufzurichten; `roll_neg` nutzt zusätzlich Keil-Pumpbewegungen mit dem Ellenbogen und
  einen Whip-Slam-Fallback;
- **Fallbacks**: 14-s-Timeout, Neuplanung der Pose und automatischer Wiederholungsversuch nach dem
  Fall-Gate; `roll_neg` verwendet stufenweise adaptive Haltezeiten und geht zum Einfahren über,
  sobald es aufrecht steht;
- **Verifiziert**: alle vier Aufrichtrichtungen sind am realen Roboter verifiziert: meist direktes Aufstehen (etwa 3 s); gelegentliches Überrollen fängt der Pose-Replan-Fallback auf (beim Nachtest am 2026-12-09 höchstens etwa 28 s); dasselbe Modell treibt die MuJoCo-Simulation und den Live-Zwilling der Hardware an ([Seite 09](./09-mujoco.md)).

## 1.2 Übersicht

| Element | Spezifikation |
|---|---|
| Basis | ~88 × 82 mm, 68 mm hoch (Grundplatte + Schulter-Servohalterung, 3D-gedruckt) |
| Arm | Schulterachse 56 mm über der Basis, Ellenbogen 40,1 mm über der Schulter; Unterarmstrebe ~17 cm (12-mm-Rohr) |
| Masse | ~136 g (Schätzung anhand des v1-Modells mit 2× MG90S; maßgeblich ist die tatsächliche Wägung) |
| Schulter | MG90S; Grenzen für manuelle Befehle und die Policy-Ausgabe ±1,45 rad (Gelenkbereich der Simulation `[-1.07, +2.07]`) |
| Ellenbogen | MG90S; Grenzen für manuelle Befehle und die Policy-Ausgabe ±1,45 rad |
| Controller | ESP32-S3 SuperMini (4 MB Flash, natives USB-C; Arduino-Framework / PlatformIO) |
| Lageerfassung | LSM6DS3 6-Achsen-IMU (I²C-Adresse 0x6A, 100 kHz, WHO_AM_I 0x69) |
| Servoansteuerung | ESP32 LEDC, 50 Hz, 14 Bit, Pulsweite 600–2400 µs |

## 1.3 Stückliste

| Kategorie | Teil | Menge | Hinweise |
|---|---|---|---|
| Struktur | 3D-gedruckt: Grundplatte, Schulter-Servohalterung, Ellenbogen-Servohalterung, obere Strebe | je 1 | PETG oder PLA, 15 % Infill; die Servoaufnahmen mit 0,3–0,5 mm Spiel auf die MG90S-Kontur; die Servohörner sind die mit den Servos mitgelieferten |
| Aktorik | MG90S 180°-PWM-Mikroservo | 2 | Metallgetriebe, ~13 g; ~1,8 kg·cm bei 4,8 V / 2,2 kg·cm bei 6 V |
| Controller | ESP32-S3 SuperMini | 1 | 4 MB Flash, Castellated-Randpads (halbierte Randlötpads), natives USB-C |
| Sensor | LSM6DS3 6-Achsen-IMU-Modul | 1 | 3,3-V-Versorgung (VIN über den LDO auf dem Modulboard) |
| Adapter | Servo-Carrier-Platine (SuperMini + LSM6DS3 + zwei Servoanschlüsse) | 1 | Castellated-Montage, Servobuchsen, Strom-Jumper JP1; Verdrahtung siehe [Seite 04, 4.4](./04-assembly.md) |
| Verkabelung | USB-C-Datenkabel, Dupont-Kabel, Servoverlängerungen | mehrere | — |
| Stromversorgung | Servo-Netzteil 5 V / ≥5 A | 1 | 5 V versorgt zugleich das 5V-Pad des SuperMini und die Servoschiene (gemeinsame Masse); **für alle vier Aufrichtrichtungen am realen Gerät verifiziert** |

> Der MG90S hat ein Metallgetriebe und verliert bei Blockade nur selten Zähne, aber ein anhaltender Stall überhitzt den Motor. Lassen Sie ihn beim
> Debuggen nie länger als 1 s gegen einen Anschlag laufen und halten Sie ihn nicht auf einem
> mechanischen Endanschlag (siehe [Seite 10](./10-troubleshooting.md)).

---

[← Zurück zum Tutorial-Inhalt](./index.md)
