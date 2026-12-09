---
title: 04 Montage: Drucken, Bauen, Verkabeln
description: Drucken, Neuindexierung und Zentrierung der Servohörner, Verkabelungstabelle, Einbaulage der IMU und Einschaltreihenfolge für SR-Support.
---

# 04 Montage: Drucken, Bauen, Verkabeln

> **Nutzer eines fertigen Geräts können diese Seite überspringen**: Das Werk hat Druck, Montage,
> Verkabelung und die Prüfung der Leitungsführung abgeschlossen (siehe
> [index, Werkszustand](./index.md)). Befolgen Sie diese Seite nur beim Bau aus Einzelteilen oder
> beim Austausch von Komponenten.

## 4.1 Drucken und Prüfen

1. Drucken Sie Grundplatte, Schulter-Servohalterung, Ellenbogen-Servohalterung und obere Strebe
   (je 1);
2. Prüfen Sie mit dem Messschieber den Umriss der Basis (~88 × 82 mm) und die Gesamthöhe (68 mm);
3. Prüfen Sie die Passung der Servoaufnahmen mit dem **21T**-Servohorn; verschrauben Sie erst,
   wenn nichts klemmt. Der MG90S hat ein Metallgetriebe, aber eine zu enge Aufnahme klemmt das
   Servogehäuse ein und blockiert das Getriebe – arbeiten Sie die Aufnahme zuerst nach, bevor Sie
   den Servo einsetzen;
4. Wiegen Sie jedes gedruckte Teil und notieren Sie das Gewicht (Abgleich mit
   `hardware/v1/meshes/print_mass_model.json`); die Gesamtmasse
   liegt bei etwa 136 g (Schätzung, maßgeblich ist die tatsächliche Wägung).

## 4.2 Servovorbereitung (Firmware-Nullpunkt und Montage der Servohörner)

1. **Zuerst verkabeln und flashen**: Verkabeln Sie die beiden Servos, die IMU, die
   Servostromversorgung und die gemeinsame Masse gemäß der Tabelle in 4.4 (die mechanischen Teile
   noch nicht montiert; die Hauptfirmware benötigt die IMU zum Booten), und flashen Sie die
   Hauptfirmware gemäß [Seite 03, Abschnitt 3.1](./03-build-flash.md);
2. **Zum Firmware-Nullpunkt einschalten**: Öffnen Sie die serielle Schnittstelle mit 115200
   (serielle Tools / der UartAssist-Download stehen auf [Seite 03, Abschnitt 3.3](./03-build-flash.md))
   und schalten Sie ein; nach dem Booten fährt die Firmware beide Servos auf q=0 (Standard-
   Mittenpulse 1500 / 1500 µs). Wenn im Protokoll `servo start q: 0.00 0.00 rad` und
   `ready; send g to run` (oder `autorun on: ...`) erscheinen, ist die Position erreicht;
3. **Ausschalten**: Unterbrechen Sie die Servostromversorgung (USB darf angeschlossen bleiben) und
   stellen Sie sicher, dass beide Servos entlastet sind;
4. **Servohörner montieren**: Montieren Sie das Schulterhorn so auf dem Servo, dass der Oberarm
   senkrecht steht; das Ellenbogenhorn so, dass Unterarm und Oberarm eine Linie bilden. Die
   MG90S-Hörner sind aus Kunststoff – drehen Sie die selbstschneidenden Schrauben nicht über;
   prüfen Sie nach dem Anziehen den gesamten Verfahrweg von Hand auf Freigängigkeit;
5. Richtungskonvention (entspricht der Simulation): `shoulder +q` bewegt den großen Arm in
   Richtung **−Y**, `elbow +q` bewegt den Unterarm in Richtung **+X**; die Firmware-Vorgaben sind
   `SERVO_SHOULDER_SIGN=-1`, `SERVO_ELBOW_SIGN=-1`.

> Die Firmware-Mitten 1500 / 1500 µs sind die nominelle Mitte des MG90S; falls zuvor
> kalibriert wurde, überschreibt der Nullpunkt in NVS die Standardwerte (`k` liest den
> tatsächlichen Wert). Maßgeblich vor der Hornmontage sind die seriell ausgegebenen
> `servo start q`-Werte und `k`. Alternativ (gleichwertig, optional) tippen Sie `e` in das
> serielle Sendefeld und drücken Sie die Eingabetaste, um beide Servos auf die feste
> Referenzpose von 1520 µs zu bringen und dort zu montieren (siehe Befehlstabelle auf
> [Seite 03](./03-build-flash.md)); in beiden Fällen erledigt der Befehl `z` von
> [Seite 05](./05-zero-tool.md) den abschließenden präzisen Nullpunkt.

> Die Hornstellung ist nur eine **grobe Zentrierung**. Der präzise Nullpunkt wird nach
> vollständiger Montage und dem Flashen der Hauptfirmware ([Seite 03](./03-build-flash.md)) mit der
> [Nullpunkt-Kalibrierung auf Seite 05](./05-zero-tool.md) gesetzt: die visuell senkrechte Pose als
> q=0 erklären (`z` verwendet die IMU nicht und funktioniert in jeder Pose); das Ergebnis wird
> automatisch in NVS gespeichert, übersteht einen Stromzyklus und erfordert weder eine
> Konfigurationsänderung noch ein erneutes Flashen. Selbst wenn das Servohorn bei der Montage
> nicht exakt sitzt, lässt sich so nullen; nur wenn der Verfahrweg auf einer Seite nicht ausreicht
> (der Servo bei 600/2400 µs anschlägt), müssen Sie das Horn abziehen und neu indexieren (beim
> MG90S etwa 1–2 Zähne versetzt). Die Hornstellung bestimmt die Aufteilung des Verfahrwegs auf
> beide Seiten; die Firmware-Gelenkgrenzen (`Q_SHOULDER_MIN/MAX`, `Q_ELBOW_MIN/MAX`) müssen zum
> realen Verfahrweg passen – erweitern Sie sie nicht leichtfertig. Wenn sich der Nullpunkt nach dem
> Nullen deutlich gegenüber dem alten Wert verschoben hat, verschieben Sie die Sequenz-Wegpunkte
> wie auf Seite 05 beschrieben mit, sonst driften die physischen Posen der Aufrichtbewegung.

## 4.3 Montage von Basis und Arm

1. Verbinden Sie die Grundplatte und die Schulter-Servohalterung mit M3-Schrauben zur Basis
   (Gesamthöhe ~68 mm);
2. Setzen Sie den Schulter-Servo in die Schulterhalterung ein, das Servohorn nach oben; der MG90S
   wird mit 2 selbstschneidenden Schrauben befestigt – quetschen Sie das Kunststoffgehäuse nicht;
3. Montieren Sie die Ellenbogen-Servohalterung auf dem Schulterhorn und ziehen Sie sie fest (sie
   bildet den Oberarm); setzen Sie den Ellenbogen-Servo in die Ellenbogenhalterung ein;
4. Verbinden Sie die obere Strebe (Unterarm) mit dem Ellenbogenhorn;
5. Bringen Sie den Arm nach der Montage von Hand in die Senkrechte (`q≈0`) und bestätigen Sie, dass
   dies der Servomitte entspricht.

## 4.4 Verkabelung

Der Roboter bündelt mit einer Servo-Carrier-Platine
(`hardware/s3mini-lsm6ds3/carrier-board/`) den SuperMini, den LSM6DS3, die Servostromversorgung
und die beiden Servoanschlüsse; ohne Carrier-Platine verdrahten Sie dieselben Verbindungen frei
nach den gleichnamigen Spalten – an den Verbindungen ändert sich nichts.

| Gerät | SuperMini / Carrier-Platine | Hinweise |
|---|---|---|
| SuperMini 5V / GND | U1 `5V` / `GND` (Carrier-Netz `5V`, J1 über F1) | Versorgung über J1 5 V; USB-C für Daten/Debug |
| IMU VIN | U2 `VIN` ← `3V3` | 3,3-V-Logikversorgung |
| IMU SDA | U2 `SDA` ← GP6 | I²C 0x6A, 100 kHz |
| IMU SCL | U2 `SCL` ← GP7 | I²C 0x6A, 100 kHz |
| IMU CS / SA0 | `CS` → 3V3, `SA0` → GND | CS auf High wählt I²C; SA0 auf GND ergibt Adresse 0x6A |
| Schulter-Servo | J2: `SIG` ← GP4, `V+` ← `SERVO_V+`, `GND` | 50-Hz-PWM; J2 = Schulter |
| Ellenbogen-Servo | J3: `SIG` ← GP5, `V+` ← `SERVO_V+`, `GND` | 50-Hz-PWM; J3 = Ellenbogen |
| Servostromversorgung | J1 `+5V` / `GND` | 5 V / ≥5 A; F1 selbstrückstellende Sicherung 3 A, C1 1000 µF |
| Externe Servostromversorgung (optional) | J4 `+V`, JP1 auf 2-3 (1-2 = 5 V von der Platine) | Nur wenn die Servospannung über 5 V liegt |
| Status-LED (optional) | GP2 → R1 → D1 → GND | |
| Testpads | TP_TX / TP_RX / TP_GND / TP_GP1 / TP_GP3 | zum Debuggen |

Hinweise:

- `3V3` trägt nur Logiklasten (SuperMini + IMU + LED); **Servo-V+ niemals an 3V3**; der
  `3V3`-Pin des U2-Moduls ist der Ausgang seines LDO und bleibt unbeschaltet;
- An J1 gehört ausschließlich 5 V. Für höhere Servospannungen JP1 auf 2-3 brücken und die externe
  Versorgung an J4 anschließen; **niemals hohe Spannung in J1 einspeisen**, sonst brennt der
  SuperMini durch;
- Prüfen Sie die Belegung der Servostecker am realen Teil (SIG / V+ / GND); falsches Stecken
  zerstört den Servo oder die Platine; J2 ist die Schulter, J3 der Ellenbogen – nicht vertauschen;
- Halten Sie die I²C-Leitungen kurz (<10 cm) und führen Sie sie nicht über längere Strecken
  parallel zu den Servostromleitungen; das Modul bringt 4,7-k-Pull-ups mit;
- Schließen Sie bei der ersten Inbetriebnahme noch keine Servos an, prüfen Sie Spannung und
  Polarität von V+ an J2/J3 mit einem Multimeter; testen Sie dann einen Servo, schließlich beide;
- Stromversorgung beim Debuggen: Flashen, serielle Überwachung und `c`-Kalibrierung laufen mit USB
  allein (die Servos dürfen unversorgt bleiben); `t` / `z` / `e` benötigen Spannung an J1. Im
  normalen Betrieb liegt die 5-V-Versorgung an J1, USB dient nur den Daten;
- Reihenfolge der Verkabelung: gemeinsame Masse und Signale → J1 5 V einschalten → USB erst bei
  Bedarf für die serielle Schnittstelle; beim Ausschalten umgekehrt.

## 4.5 Einbaulage der IMU

Das LSM6DS3-Modul steckt im U2-Sockel (2×6) der Carrier-Platine; seine Lage ist durch die
Platine fest vorgegeben. Die Firmware aktiviert `IMU_YAW90` und rechnet den Hochvektor vom
IMU-Koordinatensystem in Körperkoordinaten um:

```c
up_body = (up_imu.y, -up_imu.x, up_imu.z)
```

**Selbsttest beim Einschalten** (möglich, sobald die IMU montiert und die Firmware geflasht ist):

1. Der Roboter steht aufrecht und still; die Telemetrie muss `up ≈ (0, 0, +1)` zeigen;
2. Legen Sie die Oberseite jeweils nach +X, −X, −Y und +Y ab; `up` muss mit der
   Liegeposen-Tabelle in 6.5 auf [Seite 06](./06-debug-and-calibrate.md) übereinstimmen:
   `(-1,0,0)`, `(+1,0,0)`, `(0,+1,0)`, `(0,-1,0)`;
3. Sind die Vorzeichen der horizontalen Komponenten vertauscht, kehren Sie mit `i` / `j` die
   Vorzeichen von IMU X / Y um und prüfen Sie erneut; sind die beiden horizontalen Achsen
   vertauscht (Modul um 90° gedreht), passt die Einbaulage nicht zu `IMU_YAW90` – setzen Sie das
   Modul neu oder ändern Sie `IMU_YAW90` und das Mapping in `config.h` und flashen Sie neu.

Von unten nach oben sind die beiden Servos **Schulter (unten) → Ellenbogen (oben)**; vertauschen
Sie sie beim Montieren der Servohörner und beim Verkabeln nicht.

Prüfen Sie nach dem Einschalten auf der [Debug-Seite 06](./06-debug-and-calibrate.md) die
up-Werte für die Aufrechtpose und die vier Liegeposen erneut.

---

[← Zurück zum Tutorial-Inhalt](./index.md)
