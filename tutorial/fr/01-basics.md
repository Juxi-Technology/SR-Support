---
title: 01 Bases
description: Principe de fonctionnement, spécifications et nomenclature (BOM) du SR-Support.
---

# 01 Bases

## 1.1 Principe de fonctionnement

SR-Support est un dispositif actif d'auto-redressement à 2 DDL (épaule + coude) :

- **Mécanisme** : un bras à deux articulations monté sur une base carrée ; l'épaule pivote autour
  de l'axe longitudinal du corps et le coude replie l'avant-bras ;
- **Acquisition** : une IMU 6 axes fournit le quaternion d'attitude ; le firmware classe chaque
  chute dans l'une de quatre poses (`pitch_pos/neg`, `roll_pos/neg`, voir
  [page 06](./06-debug-and-calibrate.md) 6.5) à partir du vecteur up exprimé dans le repère du corps ;
- **Actionnement** : un exécuteur de séquences de référence — chaque pose possède une suite de
  points de passage (20 ticks par point de passage, 0.08 rad/tick de vitesse) qui plante/fait
  levier avec le bras pour faire rouler le corps et le redresser ; `roll_neg` utilise en plus des
  pompes de coin de coude et un repli de type coup de fouet (whip-slam) ;
- **Replis** : délai d'expiration de 14 s, replanification de pose et nouvelle tentative
  automatique après le seuil de chute ; `roll_neg` utilise des maintiens adaptatifs par étape et
  sort vers la rétraction dès qu'il est redressé ;
- **Vérifié** : les quatre directions sont vérifiées sur le robot réel : la plupart des redressements sont directs (environ 3 s) ; les bascules occasionnelles sont rattrapées par le repli de replan de pose (au plus environ 28 s lors du retest du 2026-12-09) ; le même modèle pilote la simulation MuJoCo et le jumeau matériel en direct ([page 09](./09-mujoco.md)).

## 1.2 Vue d'ensemble

| Élément | Spécification |
|---|---|
| Base | ~88 × 82 mm, 68 mm de haut (plaque inférieure + support de servomoteur d'épaule, imprimés en 3D) |
| Bras | Axe d'épaule à 56 mm au-dessus de la base, coude à 40.1 mm au-dessus de l'épaule ; entretoise de l'avant-bras ~17 cm (tube de 12 mm) |
| Masse | ~136 g (estimation d'après le modèle v1 avec 2× MG90S ; à confirmer par pesée réelle) |
| Épaule | MG90S ; limites de la politique et des commandes manuelles ±1.45 rad (plage articulaire en simulation `[-1.07, +2.07]`) |
| Coude | MG90S ; limites de la politique et des commandes manuelles ±1.45 rad |
| Contrôleur | ESP32-S3 SuperMini (4 Mo de flash, USB-C natif ; framework Arduino / PlatformIO) |
| Attitude | IMU 6 axes LSM6DS3 (adresse I²C 0x6A, 100 kHz, WHO_AM_I 0x69) |
| Commande servomoteur | LEDC de l'ESP32, 50 Hz, 14 bits, largeur d'impulsion 600–2400 µs |

## 1.3 Nomenclature (BOM)

| Catégorie | Pièce | Qté | Remarques |
|---|---|---|---|
| Structure | Imprimés 3D : plaque inférieure, support de servomoteur d'épaule, support de servomoteur de coude, entretoise supérieure | 1 de chaque | PETG ou PLA, 15 % de remplissage ; les logements de servomoteur prévoient 0.3–0.5 mm de jeu pour le gabarit MG90S ; les palonniers sont ceux fournis avec les servomoteurs |
| Actionnement | Micro servomoteur MG90S PWM 180° | 2 | Pignons métalliques, ~13 g ; couple ~1.8 kg·cm à 4.8 V / 2.2 kg·cm à 6 V |
| Contrôleur | ESP32-S3 SuperMini | 1 | 4 Mo de flash, pastilles latérales à demi-trous (castellated) soudées en surface, USB-C natif |
| Capteur | Module IMU 6 axes LSM6DS3 | 1 | Alimentation 3.3 V (VIN via le LDO embarqué du module) |
| Adaptateur | Carte porteuse de servomoteurs (SuperMini + LSM6DS3 + deux interfaces de servomoteur) | 1 | pastilles à demi-trous, supports de servomoteur, cavalier d'alimentation JP1 ; câblage voir [page 04, 4.4](./04-assembly.md) |
| Câblage | Câble de données USB-C, fils Dupont, rallonges de servomoteur | plusieurs | — |
| Alimentation | Alimentation de servomoteurs 5 V / ≥5 A | 1 | Le 5 V alimente à la fois la pastille 5V du SuperMini et le rail des servomoteurs (masse commune) ; **validée sur le robot réel pour les quatre directions de redressement** |

> Les MG90S ont des pignons métalliques : un blocage les arrache rarement, mais un blocage prolongé fait chauffer le moteur. Pendant le débogage,
> ne maintenez jamais un servomoteur bloqué en butée plus d'une seconde et ne le laissez pas en
> butée mécanique (voir [page 10](./10-troubleshooting.md)).

---

[← Retour au sommaire du tutoriel](./index.md)
