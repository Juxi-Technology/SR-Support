---
title: 01 Fundamentos
description: Princípio de funcionamento, especificações e BOM do SR-Support.
---

# 01 Fundamentos

## 1.1 Princípio de funcionamento

O SR-Support é um dispositivo ativo de auto-endireitamento de 2 GDL (ombro + cotovelo):

- **Mecanismo**: um braço de duas juntas montado sobre uma base quadrada; o ombro gira em torno
  do eixo longitudinal do corpo e o cotovelo dobra o antebraço;
- **Sensoriamento**: uma IMU de 6 eixos fornece o quatérnio de atitude; o firmware classifica
  cada queda em uma de quatro poses (`pitch_pos/neg`, `roll_pos/neg`, veja a
  [página 06](./06-debug-and-calibrate.md) 6.5) a partir do vetor "para cima" no referencial do corpo;
- **Atuação**: um executor de sequências de referência — cada pose tem uma programação de
  waypoints (20 ticks por waypoint, slew de 0.08 rad/tick) que apoia/alavanca o braço para rolar
  o corpo de volta à posição vertical; `roll_neg` usa ainda bombeamentos de cunha com o cotovelo e um
  fallback de whip-slam;
- **Fallbacks**: timeout de 14 s, replanejamento de pose e nova tentativa automática após a
  condição de queda; `roll_neg` usa esperas adaptativas por estágio e passa para a retração
  assim que está na vertical;
- **Verificado**: as quatro direções foram verificadas no robô real: na maioria das vezes o endireitamento é direto (cerca de 3 s) e rolamentos ocasionais são recuperados pelo fallback de replanejamento de pose (no máximo cerca de 28 s no reteste de 2026-12-09); o mesmo modelo alimenta a simulação MuJoCo e o gêmeo ao vivo do hardware ([página 09](./09-mujoco.md)).

## 1.2 Visão geral

| Item | Especificação |
|---|---|
| Base | ~88 × 82 mm, 68 mm de altura (placa inferior + suporte do servo do ombro, impressos em 3D) |
| Braço | Eixo do ombro 56 mm acima da base, cotovelo 40.1 mm acima do ombro; haste do antebraço ~17 cm (tubo de 12 mm) |
| Massa | ~136 g (estimativa a partir do modelo v1 com 2× MG90S; vale a medição real) |
| Ombro | MG90S; limites manuais e da política ±1.45 rad (faixa da junta na simulação `[-1.07, +2.07]`) |
| Cotovelo | MG90S; limites manuais e da política ±1.45 rad |
| Controlador | ESP32-S3 SuperMini (4 MB de flash, USB-C nativo; framework Arduino / PlatformIO) |
| Atitude | IMU de 6 eixos LSM6DS3 (endereço I²C 0x6A, 100 kHz, WHO_AM_I 0x69) |
| Acionamento dos servos | ESP32 LEDC, 50 Hz, 14 bits, largura de pulso 600–2400 µs |

## 1.3 BOM

| Categoria | Peça | Qtd | Observações |
|---|---|---|---|
| Estrutura | Impressas em 3D: placa inferior, suporte do servo do ombro, suporte do servo do cotovelo, travessa superior | 1 de cada | PETG ou PLA, 15% de preenchimento; alojamentos dos servos com 0.3–0.5 mm de folga para o formato do MG90S; os horns são os inclusos com os servos |
| Atuação | Servo micro MG90S 180° PWM | 2 | Engrenagens metálicas, ~13 g; alimentação 4.8–6 V, ~1.8 kg·cm a 4.8 V / 2.2 kg·cm a 6 V |
| Controlador | ESP32-S3 SuperMini | 1 | 4 MB de flash, pads castelados nas bordas (montagem SMD), USB-C nativo |
| Sensor | Módulo IMU de 6 eixos LSM6DS3 | 1 | Alimentação de 3.3 V (VIN via LDO integrado do módulo) |
| Adaptador | Placa carreadora de servos (SuperMini + LSM6DS3 + dois conectores de servo) | 1 | Pastilhas casteladas para SMD, soquetes de servo, jumper de alimentação JP1; fiação na [página 04, 4.4](./04-assembly.md) |
| Cabeamento | Cabo de dados USB-C, fios Dupont, extensões de servo | vários | — |
| Alimentação | Fonte para servos 5 V / ≥5 A | 1 | Os 5 V alimentam a almofada 5V do SuperMini e o trilho dos servos (terra comum); **verificada para as quatro direções de endireitamento** |

> O MG90S tem engrenagens metálicas: um travamento (stall) raramente esmerilha os dentes, mas um stall prolongado superaquece o motor. Na depuração,
> não o deixe travado por mais de 1 s nem o mantenha parado nos limites mecânicos
> (veja a [página 10](./10-troubleshooting.md)).

---

[← Voltar ao índice do tutorial](./index.md)
