---
title: 11 Référence : modèle, paramètres et licence
description: Fichiers du modèle de référence (XML MuJoCo / STL), paramètres du firmware, les quatre séquences de référence, état vérifié et licence.
---

# 11 Référence : modèle, paramètres et licence

## 11.1 Fichiers du modèle de référence

La simulation utilise MuJoCo MJCF (`.xml` + maillages `.stl`), issue de la même conception que le
robot réel (conception v1 maison) :

| Fichier | Description |
|---|---|
| `hardware/v1/robot_v1.xml` | Modèle principal (géométrie/masse alignées sur le matériel) |
| `hardware/v1/meshes/*.stl` | 6 maillages STL qui s'assemblent en 4 groupes imprimés (plaque/coque de base, support d'épaule, support de bras supérieur/support de coude, avant-bras) |
| `hardware/v1/meshes/print_mass_model.json` | Table des masses imprimées par pièce (15 % de remplissage) |

Aucun URDF n'est fourni ; pour une utilisation avec ROS, exportez-en un depuis la CAO/les maillages
ci-dessus.

## 11.2 Paramètres du firmware (`firmware/sr_support_b_s3mini_lsm6ds3/include/config.h`, `servo_profile.h`)

| Paramètre | Valeur | Signification |
|---|---|---|
| `POLICY_DT` / `CTRL_PERIOD_US` | 0.02 s / 20000 µs | Période de commande de 50 Hz |
| `MAX_CMD_RATE` | 0.08 rad/tick | Limite de vitesse de sortie (4 rad/s) |
| `FALL_UP_Z` | 0.30 | Seuil up_z du seuil de chute |
| `FALL_W_QUIET` | 0.9 rad/s | Seuil de vitesse angulaire du seuil de chute |
| `FALL_CONFIRM_TICKS` | 25 | Confirmation du seuil de chute (0.5 s) |
| `EXEC_STEPS_PER_WP` | 20 | Ticks par point de passage de référence |
| `EXEC_RETRACT_RATE` | 0.033 rad/tick | Vitesse de rétraction |
| `EXEC_DONE_TICKS` | 50 | Ticks debout consécutifs pour terminer |
| `EXEC_TIMEOUT_MS` | 14000 | Délai d'expiration par référence |
| `EXEC_COOLDOWN_TICKS` | 75 | Temps de repos après done/timeout (1.5 s) |
| `EXEC_SWITCH_TICKS` | 15 | Ticks de confirmation du changement de pose |
| `EXEC_SWITCH_UP` | 0.60 | up_z max pour un changement |
| `EXEC_SWITCH_W` | 0.8 rad/s | Vitesse angulaire max pour un changement |
| `EXEC_MIN_SWITCH_AGE` | 25 | Tick le plus précoce pour un changement |
| `EXEC_MAX_SWITCHES` | 5 | Changements max par exécution |
| `EXEC_NEUTRAL_MAX` | 120 | Ticks max de rétraction au neutre |
| `SERVO_SHOULDER_CENTER_US` | 1500 | Impulsion de zéro de l'épaule (valeur par défaut du firmware ; après calibration, la valeur NVS prime - voir la mise à zéro de [la page 05](./05-zero-tool.md)) |
| `SERVO_CENTER_US` | 1500 | Impulsion de zéro du coude (idem) |
| `SERVO_US_PER_RAD` | 572.96 | 1800 µs / π (course de 180° du MG90S) |
| `SERVO_MIN_US` / `SERVO_MAX_US` | 600 / 2400 µs | Limite de sortie PWM (50 Hz, LEDC 14 bits) |
| `Q_HALF_RANGE` | 1.45 rad | Limite articulaire des sorties de la politique et des commandes manuelles `m` (identique pour épaule et coude) |
| `SERVO_SHOULDER_SIGN/ELBOW_SIGN` | −1 / −1 | Sens des servomoteurs |
| `IMU_I2C_ADDR` | 0x6A | LSM6DS3 (WHO_AM_I 0x69), 104 Hz, ±4 g, ±500 dps |
| `IMU_YAW90` | 1 | Conversion de coordonnées pour l'IMU montée avec un décalage de 90° |
| `MAHONY_KP` / `ACCEL_TRUST_BAND` | 6.0 / 2.5 m/s² | Filtre d'attitude : gain de correction accélérométrique / bande de confiance |
| `WIFI_AP_SSID` / `WIFI_AP_PASS` | SR-Support / srsupport | Point d'accès (`w` l'active/désactive ; actif au démarrage) |

## 11.3 Séquences de référence (épaule, coude ; rad ; identiques valeur pour valeur à `training/b_line/getup_reference_b39.py`)

| Pose | Séquence |
|---|---|
| `roll_pos` | `[1.75,-0.90] → [-0.25,-0.90] → retract` |
| `roll_neg` | `[-1.80,0.70]` appui direct pleine vitesse (maintien ≤40 ticks) → pompes de coin `[-1.80,0.35] → [-1.80,0.05]` ×2 (maintien ≤30 chacune) → repli : `[0.35,0.70] → [0.35,1.10] → [-1.80,0.05]` (whip-slam, maintien ≤40) → maintien final ≤90 → rétraction |
| `pitch_pos` | `[-1.32,1.45] → [-0.25,1.45] → retract` |
| `pitch_neg` | `[-1.32,-1.65] → [-0.25,-1.65] → retract` |

> Les angles articulaires des points de passage qui dépassent `±1.45 rad` sont envoyés directement
> par l'exécuteur, puis écrêtés par la limite PWM 600–2400 µs ; les valeurs des séquences sont
> synchronisées à l'identique avec `training/b_line/getup_reference_b39.py`.

## 11.4 État vérifié et inspection d'usine (2026-12-09, retest)

- **Inspection d'usine** : chaque unité finie reçoit avant expédition - zéros des servomoteurs
  définis par unité selon [la page 05](./05-zero-tool.md) et écrits en NVS, calibration des zéros
  gyroscope + accéléromètre de l'IMU (NVS), et test de redressement dans les quatre directions
  réussi sur chaque unité ;
- Le redressement réel a réussi dans les quatre directions (ESP32-S3 SuperMini + LSM6DS3 + 2× MG90S) :
  la plupart sont des **redressements directs** (environ 3 s) ; en cas de basculement au-delà de la
  verticale, le repli par replan de pose termine le mouvement (retest 2026-12-09 : les 6
  basculements ont fini debout, 2 du premier coup, le plus long environ 28 s) ;
- Recette finale de `roll_neg` : appui direct sur toute la course + pompes de coin de coude ×2,
  nouvelle tentative whip-slam en repli (l'ancien schéma « culbute par-dessus le sommet +
  replanification de pose » est abandonné) ;
- La machine à états a en outre été corrigée par la calibration du zéro d'accéléromètre de l'IMU
  (voir [page 06, 6.2](./06-debug-and-calibrate.md)) ; les poses couchées correspondent désormais
  au robot réel ;
- `roll_neg` ne se reproduit pas dans le modèle de simulation à masse 1× (masse/friction du bras
  différentes du robot réel) : différence de modèle connue ; le firmware matériel est validé sur
  le robot réel.

## 11.5 Licence

- Firmware/code d'entraînement de la ligne B : MIT / Apache-2.0 ;
- CAO/STL de la ligne B : CERN-OHL-S-2.0 (forte réciprocité - vérifiez les obligations avant toute
  utilisation commerciale) ;
- SelfRisingRobot : aucune licence ; ce tutoriel ne contient aucun de ses codes, points de passage
  ou modèles ;
- Brevet CN109693729A/B : effectuez une revue FTO avant toute utilisation commerciale.

---

[← Retour au sommaire du tutoriel](./index.md)
