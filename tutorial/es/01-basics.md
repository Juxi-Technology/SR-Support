---
title: 01 Conceptos básicos
description: Principio de funcionamiento, especificaciones y lista de materiales del SR-Support.
---

# 01 Conceptos básicos

## 1.1 Principio de funcionamiento

SR-Support es un dispositivo auto-enderezante activo de 2 GDL (hombro + codo):

- **Mecanismo**: un brazo de dos articulaciones montado sobre una base cuadrada; el hombro gira
  alrededor del eje longitudinal del cuerpo y el codo pliega el antebrazo;
- **Sensado**: una IMU de 6 ejes proporciona el cuaternión de actitud; el firmware clasifica cada
  caída en una de cuatro posturas (`pitch_pos/neg`, `roll_pos/neg`, véase la
  [página 06](./06-debug-and-calibrate.md) 6.5) a partir del vector «arriba» en el marco del cuerpo;
- **Accionamiento**: un ejecutor de secuencias de referencia; cada postura tiene una secuencia de
  puntos de paso (20 ticks por punto de paso, giro de 0.08 rad/tick) que apoya y apalanca el brazo
  para hacer rodar el cuerpo y volver a enderezarlo; `roll_neg` además usa bombeos de cuña de codo
  y un recurso de último momento de latigazo;
- **Mecanismos de respaldo**: tiempo de espera de 14 s, replanificación de postura y reintento
  automático tras la condición de caída; `roll_neg` usa esperas adaptativas por etapa y sale a
  retraerse en cuanto está erguido;
- **Verificado**: las cuatro direcciones están verificadas en el robot real: la mayoría se levantan directamente (unos 3 s) y los vuelcos ocasionales se recuperan con el respaldo de replan de pose (como máximo unos 28 s en la repetición del 2026-12-09); el mismo modelo impulsa la simulación MuJoCo y el gemelo en vivo del hardware ([página 09](./09-mujoco.md)).

## 1.2 Vista general

| Elemento | Especificación |
|---|---|
| Base | ~88 × 82 mm, 68 mm de alto (placa inferior + soporte del servo de hombro, impresos en 3D) |
| Brazo | Eje del hombro a 56 mm sobre la base, codo a 40.1 mm sobre el hombro; puntal del antebrazo ~17 cm (tubo de 12 mm) |
| Masa | ~136 g (estimación a partir del modelo v1 con 2× MG90S; prevalece el pesaje real) |
| Hombro | MG90S; límites manuales y de la política ±1.45 rad (rango articular en simulación `[-1.07, +2.07]`) |
| Codo | MG90S; límites manuales y de la política ±1.45 rad |
| Controlador | ESP32-S3 SuperMini (4 MB de flash, USB-C nativo; framework Arduino / PlatformIO) |
| Actitud | IMU de 6 ejes LSM6DS3 (dirección I²C 0x6A, 100 kHz, WHO_AM_I 0x69) |
| Control de servos | LEDC del ESP32, 50 Hz, 14 bits, ancho de pulso 600–2400 µs |

## 1.3 Lista de materiales

| Categoría | Pieza | Cant. | Notas |
|---|---|---|---|
| Estructura | Impresión 3D: placa inferior, soporte del servo de hombro, soporte del servo de codo, puntal superior | 1 de cada | PETG o PLA, 15 % de relleno; el alojamiento de los servos deja 0.3–0.5 mm de holgura según la forma del MG90S; los brazos de servo son los incluidos con los servomotores |
| Accionamiento | Micro servomotor PWM de 180° MG90S | 2 | Engranajes metálicos, ~13 g; ~1.8 kg·cm a 4.8 V / 2.2 kg·cm a 6 V |
| Controlador | ESP32-S3 SuperMini | 1 | 4 MB de flash, pads de borde tipo castellated para montaje SMD, USB-C nativo |
| Sensor | Módulo IMU de 6 ejes LSM6DS3 | 1 | Alimentación de 3.3 V (VIN a través del LDO integrado en el módulo) |
| Adaptador | Placa portadora de servos (SuperMini + LSM6DS3 + dos conectores de servo) | 1 | Montaje SMD de pads castellated, zócalos de servo, puente de alimentación JP1; cableado en la [página 04, 4.4](./04-assembly.md) |
| Cableado | Cable de datos USB-C, cables Dupont, extensiones de servo | varios | — |
| Alimentación | Fuente para servos 5 V / ≥5 A | 1 | Los 5 V alimentan a la vez el pad 5V del SuperMini y el riel de servos (masa común); **verificada en las cuatro direcciones de incorporación** |

> El MG90S tiene engranajes metálicos: un bloqueo rara vez les arranca dientes, pero si se mantiene recalienta el motor. Durante la depuración
> no lo fuerces contra un tope más de 1 segundo y no lo dejes parado contra el límite mecánico
> (véase la [página 10](./10-troubleshooting.md)).

---

[← Volver al índice del tutorial](./index.md)
