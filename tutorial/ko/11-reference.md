---
title: 11 레퍼런스: 모델, 파라미터 및 라이선스
description: 레퍼런스 모델 파일(MuJoCo XML / STL), 펌웨어 파라미터, 네 가지 레퍼런스 시퀀스, 검증 상태 및 라이선스.
---

# 11 레퍼런스: 모델, 파라미터 및 라이선스

## 11.1 레퍼런스 모델 파일

시뮬레이션은 실기와 같은 소스(자체 개발 v1 설계)인 MuJoCo MJCF(`.xml` + `.stl` 메시)를
사용합니다:

| 파일 | 설명 |
|---|---|
| `hardware/v1/robot_v1.xml` | 메인 모델(형상/질량이 하드웨어와 일치) |
| `hardware/v1/meshes/*.stl` | 4개의 출력 그룹(베이스 플레이트/셸, 숄더 마운트, 상부 암 브래킷/엘보 마운트, 전완)으로 조립되는 6개의 STL 메시 |
| `hardware/v1/meshes/print_mass_model.json` | 부품별 출력 질량 표(15% 인필) |

URDF는 포함되어 있지 않습니다; ROS에서 사용하려면 위의 CAD/메시에서 내보내세요.

## 11.2 펌웨어 파라미터 (`firmware/sr_support_b_s3mini_lsm6ds3/include/config.h`, `servo_profile.h`)

| 파라미터 | 값 | 의미 |
|---|---|---|
| `POLICY_DT` / `CTRL_PERIOD_US` | 0.02 s / 20000 µs | 50 Hz 제어 주기 |
| `MAX_CMD_RATE` | 0.08 rad/tick | 출력 슬루 제한(4 rad/s) |
| `FALL_UP_Z` | 0.30 | 폴 게이트 up_z 임계값 |
| `FALL_W_QUIET` | 0.9 rad/s | 폴 게이트 각속도 임계값 |
| `FALL_CONFIRM_TICKS` | 25 | 폴 게이트 확인(0.5초) |
| `EXEC_STEPS_PER_WP` | 20 | 레퍼런스 웨이포인트당 틱 수 |
| `EXEC_RETRACT_RATE` | 0.033 rad/tick | 수축 속도 |
| `EXEC_DONE_TICKS` | 50 | 완료 판정을 위한 연속 기립 틱 수 |
| `EXEC_TIMEOUT_MS` | 14000 | 레퍼런스별 타임아웃 |
| `EXEC_COOLDOWN_TICKS` | 75 | 완료/타임아웃 후 쿨다운(1.5초) |
| `EXEC_SWITCH_TICKS` | 15 | 자세 전환 확인 틱 수 |
| `EXEC_SWITCH_UP` | 0.60 | 전환을 위한 최대 up_z |
| `EXEC_SWITCH_W` | 0.8 rad/s | 전환을 위한 최대 각속도 |
| `EXEC_MIN_SWITCH_AGE` | 25 | 전환이 가능한 가장 이른 틱 |
| `EXEC_MAX_SWITCHES` | 5 | 실행당 최대 전환 횟수 |
| `EXEC_NEUTRAL_MAX` | 120 | 중립 수축 최대 틱 수 |
| `SERVO_SHOULDER_CENTER_US` | 1500 | 숄더 영점 펄스(펌웨어 기본값; 캘리브레이션 후에는 NVS 값 우선, [05 페이지](./05-zero-tool.md) 영점 조정 기준) |
| `SERVO_CENTER_US` | 1500 | 엘보 영점 펄스(동일) |
| `SERVO_US_PER_RAD` | 572.96 | 1800 µs / π(MG90S 180° 행정) |
| `SERVO_MIN_US` / `SERVO_MAX_US` | 600 / 2400 µs | PWM 출력 제한(50 Hz, 14비트 LEDC) |
| `Q_HALF_RANGE` | 1.45 rad | 정책 출력과 `m` 수동 명령의 관절 제한(숄더/엘보 동일) |
| `SERVO_SHOULDER_SIGN/ELBOW_SIGN` | −1 / −1 | 서보 방향 |
| `IMU_I2C_ADDR` | 0x6A | LSM6DS3(WHO_AM_I 0x69), 104 Hz, ±4 g, ±500 dps |
| `IMU_YAW90` | 1 | IMU 90° 회전 장착 |
| `MAHONY_KP` / `ACCEL_TRUST_BAND` | 6.0 / 2.5 m/s² | 자세 필터: 가속도 보정 이득 / 신뢰 대역 |
| `WIFI_AP_SSID` / `WIFI_AP_PASS` | SR-Support / srsupport | 핫스팟(`w`로 토글; 부팅 시 켜짐) |

## 11.3 레퍼런스 시퀀스 (숄더, 엘보; rad; `training/b_line/getup_reference_b39.py`와 값 단위로 동일)

| 자세 | 시퀀스 |
|---|---|
| `roll_pos` | `[1.75,-0.90] → [-0.25,-0.90] → retract` |
| `roll_neg` | `[-1.80,0.70]` 전체 속도 직접 누름(홀드 ≤40틱) → 웨지 펌프 `[-1.80,0.35] → [-1.80,0.05]` ×2(각 홀드 ≤30) → 폴백: `[0.35,0.70] → [0.35,1.10] → [-1.80,0.05]`(휩-슬램, 홀드 ≤40) → 최종 홀드 ≤90 → 수축 |
| `pitch_pos` | `[-1.32,1.45] → [-0.25,1.45] → retract` |
| `pitch_neg` | `[-1.32,-1.65] → [-0.25,-1.65] → retract` |

> 웨이포인트 중 `±1.45 rad`를 넘는 관절 각도는 실행기가 그대로 하달하며, 최종적으로 PWM
> 600–2400 µs 한도에서 잘립니다; 시퀀스 값은 `training/b_line/getup_reference_b39.py`와
> 값 단위로 동일합니다.

## 11.4 검증 상태와 공장 검사 (2026-12-09 재시험)

- **공장 검사**: 각 완성품은 출하 전에 - 서보 영점을 [05 페이지](./05-zero-tool.md)에 따라
  제품별로 잡아 NVS에 기록, IMU 자이로+가속도 영점 캘리브레이션(NVS), 네 방향 기립 테스트를
  모두 통과합니다;
- 네 방향 모두 실기 기립에 통과했습니다(ESP32-S3 SuperMini + LSM6DS3 + 2× MG90S): 대부분
  **직접 기립**(약 3초)이며, 간혹 몸체가 직립을 넘어 반대쪽으로 굴러가면 자세 리플랜 폴백이
  완료합니다(2026-12-09 재시험: 6회 전도 모두 최종 기립, 2회는 한 번에, 최장 약 28초);
- `roll_neg` 최종 레시피: 전체 가동 범위 직접 누름 + 엘보 웨지 펌프 ×2, 폴백으로 휩-슬램
  재시도(이전의 굴러 넘기기 + 재계획 방식은 폐기됨);
- 자세 파이프라인은 가속도 바이어스 캘리브레이션으로 수정되었습니다([06 페이지 6.2절](./06-debug-and-calibrate.md) 참조);
  이제 눕힌 자세가 실제 로봇과 일치합니다;
- `roll_neg`는 1× 질량 시뮬레이션 모델에서는 여전히 재현되지 않습니다(암 질량/마찰이
  다름); 이는 알려진 모델 격차입니다 - 하드웨어 펌웨어는 하드웨어에서 검증됩니다.

## 11.5 라이선스

- B-line 펌웨어/학습 코드: MIT / Apache-2.0;
- B-line CAD/STL: CERN-OHL-S-2.0(강한 상호성 — 상용 사용 전에 의무 사항 확인);
- SelfRisingRobot: 라이선스 없음; 이 튜토리얼에는 해당 코드, 웨이포인트, 모델이 포함되어
  있지 않습니다;
- 특허 CN109693729A/B: 상용 사용 전에 FTO 검토를 수행하세요.

---

[← 튜토리얼 목차로 돌아가기](./index.md)
