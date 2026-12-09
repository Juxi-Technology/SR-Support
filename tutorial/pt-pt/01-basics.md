---
title: 01 Fundamentos
description: Princípio de funcionamento, especificações e lista de materiais do SR-Support.
---

# 01 Fundamentos

## 1.1 Princípio de funcionamento

O SR-Support é um dispositivo ativo de auto-endireitamento de 2 GDL (ombro + cotovelo):

- **Mecanismo**: um braço de duas articulações montado numa base quadrada; o ombro oscila em
  torno do eixo longitudinal do corpo e o cotovelo dobra o antebraço;
- **Sensorização**: uma IMU de 6 eixos fornece o quaternião de atitude; o firmware classifica
  cada queda numa de quatro posturas (`pitch_pos/neg`, `roll_pos/neg`, ver
  [página 06](./06-debug-and-calibrate.md) 6.5) a partir do vetor up no referencial do corpo;
- **Atuação**: um executor de sequências de referência — cada postura tem um esquema de
  waypoints (20 ticks por waypoint, 0.08 rad/tick de slew) que apoia/alavanca o braço para rolar
  o corpo de volta à vertical; o `roll_neg` usa ainda bombeamentos de cunha com o cotovelo e um
  mecanismo de recurso *whip-slam*;
- **Mecanismos de reserva**: tempo limite de 14 s, replaneamento da postura e nova tentativa
  automática após a condição de queda; o `roll_neg` usa esperas adaptativas por etapa e sai para
  retrair assim que está na vertical;
- **Verificado**: as quatro direções foram verificadas no robô real: na maioria das vezes o levantamento é direto (cerca de 3 s) e rolamentos ocasionais são recuperados pelo recurso de replaneamento de pose (no máximo cerca de 28 s no reteste de 2026-12-09); o mesmo modelo alimenta a simulação MuJoCo e o gémeo do hardware ao vivo ([página 09](./09-mujoco.md)).

## 1.2 Visão geral

| Item | Especificação |
|---|---|
| Base | ~88 × 82 mm, 68 mm de altura (placa inferior + suporte do servo do ombro, impressos em 3D) |
| Braço | Eixo do ombro a 56 mm acima da base, cotovelo a 40.1 mm acima do ombro; montante do antebraço ~17 cm (tubo de 12 mm) |
| Massa | ~136 g (estimativa a partir do modelo v1 com 2× MG90S; prevalece a pesagem real) |
| Ombro | MG90S; limites manuais e da política `±1.45` rad (curso da junta na simulação `[-1.07, +2.07]`) |
| Cotovelo | MG90S; limites manuais e da política `±1.45` rad |
| Controlador | ESP32-S3 SuperMini (4 MB de flash, USB-C nativo; framework Arduino / PlatformIO) |
| Atitude | IMU LSM6DS3 de 6 eixos (endereço I²C 0x6A, 100 kHz, WHO_AM_I 0x69) |
| Acionamento dos servos | LEDC do ESP32, 50 Hz, 14 bits, largura de impulso 600–2400 µs |

## 1.3 Lista de materiais (BOM)

| Categoria | Peça | Quantidade | Notas |
|---|---|---|---|
| Estrutura | Impressos em 3D: placa inferior, suporte do servo do ombro, suporte do servo do cotovelo, montante superior | 1 de cada | PETG ou PLA, 15% de preenchimento; os alojamentos dos servos deixam 0.3–0.5 mm de folga em relação à forma do MG90S; os horns são os fornecidos com os servos |
| Acionamento | Micro servo MG90S PWM de 180° | 2 | Engrenagens metálicas, ~13 g; ~1.8 kg·cm a 4.8 V / 2.2 kg·cm a 6 V |
| Controlador | ESP32-S3 SuperMini | 1 | 4 MB de flash, pastilhas casteladas de bordo para soldadura, USB-C nativo |
| Sensor | Módulo IMU LSM6DS3 de 6 eixos | 1 | Alimentação 3.3 V (VIN através do LDO da própria placa do módulo) |
| Adaptador | Placa portadora de servos (SuperMini + LSM6DS3 + duas interfaces de servo) | 1 | Soldadura por pastilhas casteladas, bases para os servos, jumper de alimentação JP1; ligações na [página 04, secção 4.4](./04-assembly.md) |
| Cablagem | Cabo de dados USB-C, fios Dupont, extensões de servo | vários | — |
| Alimentação | Fonte dos servos 5 V / ≥5 A | 1 | Os 5 V alimentam ao mesmo tempo a pastilha 5V do SuperMini e o barramento dos servos (massa comum); **verificada para as quatro direções de levantamento** |

> O MG90S tem engrenagens metálicas: um bloqueio raramente lhe arranca os dentes, mas um bloqueio prolongado sobreaquece o motor. Durante a
> depuração, não o mantenha bloqueado mais de 1 segundo e não o deixe parado contra os limites
> mecânicos (ver [página 10](./10-troubleshooting.md)).

---

[← Voltar ao índice do tutorial](./index.md)
