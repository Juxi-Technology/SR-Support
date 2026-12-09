---
title: 11 Referência: modelo, parâmetros e licenciamento
description: Ficheiros de modelo de referência (MuJoCo XML / STL), parâmetros do firmware, as quatro sequências de referência, estado verificado e licenciamento.
---

# 11 Referência: modelo, parâmetros e licenciamento

## 11.1 Ficheiros de modelo de referência

A simulação usa MuJoCo MJCF (`.xml` + malhas `.stl`), partilhando o próprio design do hardware:

| Ficheiro | Descrição |
|---|---|
| `hardware/v1/robot_v1.xml` | Modelo principal (geometria/massa correspondentes ao hardware) |
| `hardware/v1/meshes/*.stl` | 6 malhas STL que se agrupam em 4 grupos impressos (placa/carcaça da base, suporte do ombro, suporte do braço superior/suporte do cotovelo, antebraço) |
| `hardware/v1/meshes/print_mass_model.json` | Tabela de massa impressa por peça (15% de preenchimento) |

Não é incluído nenhum URDF; para utilização com ROS, exporte um a partir do CAD/malhas acima.

## 11.2 Parâmetros do firmware (`firmware/sr_support_b_s3mini_lsm6ds3/include/config.h`, `servo_profile.h`)

| Parâmetro | Valor | Significado |
|---|---|---|
| `POLICY_DT` / `CTRL_PERIOD_US` | 0.02 s / 20000 µs | Período de controlo de 50 Hz |
| `MAX_CMD_RATE` | 0.08 rad/tick | Limite de slew da saída (4 rad/s) |
| `FALL_UP_Z` | 0.30 | Limiar de up_z da condição de queda |
| `FALL_W_QUIET` | 0.9 rad/s | Limiar de velocidade angular da condição de queda |
| `FALL_CONFIRM_TICKS` | 25 | Confirmação da condição de queda (0.5 s) |
| `EXEC_STEPS_PER_WP` | 20 | Ticks por waypoint de referência |
| `EXEC_RETRACT_RATE` | 0.033 rad/tick | Taxa de retração |
| `EXEC_DONE_TICKS` | 50 | Ticks consecutivos de pé para concluir |
| `EXEC_TIMEOUT_MS` | 14000 | Timeout por referência |
| `EXEC_COOLDOWN_TICKS` | 75 | Arrefecimento após conclusão/timeout (1.5 s) |
| `EXEC_SWITCH_TICKS` | 15 | Ticks de confirmação da mudança de postura |
| `EXEC_SWITCH_UP` | 0.60 | up_z máximo para uma mudança |
| `EXEC_SWITCH_W` | 0.8 rad/s | Velocidade angular máxima para uma mudança |
| `EXEC_MIN_SWITCH_AGE` | 25 | Tick mais cedo para uma mudança |
| `EXEC_MAX_SWITCHES` | 5 | Máximo de mudanças por execução |
| `EXEC_NEUTRAL_MAX` | 120 | Máximo de ticks de retração para o neutro |
| `SERVO_SHOULDER_CENTER_US` | 1500 | Impulso do zero do ombro (predefinição do firmware; após a calibração prevalece o valor na NVS, definido conforme a [página 05](./05-zero-tool.md)) |
| `SERVO_CENTER_US` | 1500 | Impulso do zero do cotovelo (idem) |
| `SERVO_US_PER_RAD` | 572.96 | 1800 µs / π (curso de 180° do MG90S) |
| `SERVO_MIN_US` / `SERVO_MAX_US` | 600 / 2400 µs | Limite da saída PWM (50 Hz, LEDC de 14 bits) |
| `Q_HALF_RANGE` | 1.45 rad | Limite das juntas na saída da política e nos comandos manuais `m` (ombro e cotovelo iguais) |
| `SERVO_SHOULDER_SIGN/ELBOW_SIGN` | −1 / −1 | Direção do servo |
| `IMU_I2C_ADDR` | 0x6A | LSM6DS3 (WHO_AM_I 0x69), 104 Hz, ±4 g, ±500 dps |
| `IMU_YAW90` | 1 | Conversão de coordenadas para a IMU montada com desvio de 90° |
| `MAHONY_KP` / `ACCEL_TRUST_BAND` | 6.0 / 2.5 m/s² | Filtro de atitude: ganho de correção do acelerómetro / banda de confiança |
| `WIFI_AP_SSID` / `WIFI_AP_PASS` | SR-Support / srsupport | Hotspot (o `w` alterna-o; ativo no arranque) |

## 11.3 Sequências de referência (ombro, cotovelo; rad; valor a valor com `training/b_line/getup_reference_b39.py`)

| Postura | Sequência |
|---|---|
| `roll_pos` | `[1.75,-0.90] → [-0.25,-0.90] → retract` |
| `roll_neg` | `[-1.80,0.70]` pressão direta a toda a velocidade (manter ≤40 ticks) → bombeamentos de cunha `[-1.80,0.35] → [-1.80,0.05]` ×2 (manter ≤30 cada) → recurso: `[0.35,0.70] → [0.35,1.10] → [-1.80,0.05]` (whip-slam, manter ≤40) → espera final ≤90 → retrair |
| `pitch_pos` | `[-1.32,1.45] → [-0.25,1.45] → retract` |
| `pitch_neg` | `[-1.32,-1.65] → [-0.25,-1.65] → retract` |

> Ângulos das juntas superiores a `±1.45 rad` nos waypoints são enviados diretamente pelo
> executor e acabam por ser cortados pelo limite da saída PWM de 600–2400 µs; os valores das
> sequências coincidem ponto por ponto com `training/b_line/getup_reference_b39.py`.

## 11.4 Estado verificado e inspeção de fábrica (2026-12-09, reteste)

- **Inspeção de fábrica**: cada unidade acabada passa, antes do envio, por — zeros dos servos
  definidos unidade a unidade e gravados na NVS conforme a [página 05](./05-zero-tool.md),
  calibração do zero do giroscópio e do acelerómetro da IMU (NVS) e um teste de levantamento nas
  quatro direções;
- O levantamento no robô real passa nas quatro direções (ESP32-S3 SuperMini + LSM6DS3 + 2× MG90S):
  na maioria das vezes é **levantamento direto** (cerca de 3 s); se o corpo rolar além da vertical
  para o outro lado, o recurso de replaneamento de pose conclui (reteste 2026-12-09: os 6
  tombamentos terminaram de pé, 2 à primeira, o mais longo cerca de 28 s);
- Receita final do `roll_neg`: pressão direta a todo o curso + bombeamentos de cunha do
  cotovelo ×2, com nova tentativa whip-slam em caso de falha (o esquema anterior de «rolar por
  cima + replaneamento» foi abandonado);
- A máquina de estados foi ainda corrigida com a calibração do zero do acelerómetro da IMU (ver
  [página 06, secção 6.2](./06-debug-and-calibrate.md)); as posturas deitadas correspondem agora
  ao robô real;
- O `roll_neg` ainda não se reproduz no modelo de simulação com massa 1× (massa/atrito do braço
  diferem do robô real); é uma diferença conhecida do modelo — o firmware do hardware é
  validado no hardware.

## 11.5 Licenciamento

- Código de firmware/treino da linha B: MIT / Apache-2.0;
- CAD/STL da linha B: CERN-OHL-S-2.0 (reciprocidade forte — verifique as obrigações antes de uso
  comercial);
- SelfRisingRobot: sem licença; este tutorial não contém nenhum do seu código, waypoints ou
  modelos;
- Patente CN109693729A/B: faça uma revisão FTO antes de uso comercial.

---

[← Voltar ao índice do tutorial](./index.md)
