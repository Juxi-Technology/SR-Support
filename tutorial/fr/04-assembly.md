---
title: 04 Assemblage : impression, montage, câblage
description: Impression, ré-indexation et centrage des palonniers, tableau de câblage, orientation de montage de l'IMU et ordre de mise sous tension du SR-Support.
---

# 04 Assemblage : impression, montage, câblage

> **Les utilisateurs d'une unité finie peuvent ignorer cette page** : l'usine a déjà réalisé
> l'impression, l'assemblage, le câblage et le contrôle du passage des câbles (voir
> [l'état d'usine dans l'index](./index.md)). Ne suivez cette page que pour un montage à partir
> de pièces ou le remplacement de composants.

## 4.1 Impression et vérification

1. Imprimez la plaque inférieure, le support de servomoteur d'épaule, le support de servomoteur
   de coude et l'entretoise supérieure (1 pièce chacun) ;
2. Vérifiez au pied à coulisse le contour de la base, environ 88 × 82 mm, et la hauteur totale de
   68 mm ;
3. Vérifiez que les logements de servomoteur s'adaptent au palonnier **21T** et qu'il n'y a pas
   d'interférence avant de visser ; les MG90S ont des pignons métalliques, mais un logement trop
   serré pince le boîtier du servomoteur et bloque le train de pignons - rectifiez d'abord le
   logement, puis montez le servomoteur ;
4. Pesez et notez chaque pièce imprimée (référence
   `hardware/v1/meshes/print_mass_model.json`) ; la masse totale
   est d'environ 136 g (estimation, à confirmer par pesée réelle).

## 4.2 Préparation des servomoteurs (zéro du firmware et montage des palonniers)

1. **Câblez et flashez d'abord** : câblez les deux servomoteurs, l'IMU, l'alimentation des
   servomoteurs et la masse commune selon le tableau du 4.4 (les pièces mécaniques ne sont pas
   encore montées ; le firmware principal a besoin de l'IMU pour démarrer), puis flashez le
   firmware principal selon [page 03, section 3.1](./03-build-flash.md) ;
2. **Mettez sous tension jusqu'au zéro du firmware** : ouvrez le port série à 115200 (outils
   série / assistant série, voir [page 03, section 3.3](./03-build-flash.md)) et mettez sous
   tension ; une fois le démarrage terminé, le firmware amène les deux servomoteurs à q=0
   (impulsions de centre par défaut 1500 / 1500 µs) ; lorsque le port série affiche
   `servo start q: 0.00 0.00 rad` et `ready; send g to run` (ou `autorun on: ...`), les
   servomoteurs sont en position ;
3. **Mettez hors tension** : débranchez l'alimentation des servomoteurs (l'USB peut rester
   connecté) et confirmez qu'aucun des deux servomoteurs n'est plus sous charge ;
4. **Montez les palonniers** : montez le palonnier d'épaule sur le servomoteur de sorte que le
   grand bras soit vertical, et le palonnier de coude de sorte que l'avant-bras soit aligné avec
   le grand bras ; les palonniers MG90S sont en plastique - ne serrez pas excessivement les vis
   autotaraudeuses et, une fois serré, vérifiez à la main que la course ne présente pas de point
   dur ;
5. Convention de direction (identique à la simulation) : `shoulder +q` déplace le grand bras vers
   **−Y**, `elbow +q` déplace l'avant-bras vers **+X** ; le firmware utilise par défaut
   `SERVO_SHOULDER_SIGN=-1`, `SERVO_ELBOW_SIGN=-1`.

> Les impulsions de centre par défaut du firmware, 1500 / 1500 µs, correspondent au centre
> nominal des MG90S ; si une calibration a déjà été faite, le zéro stocké en NVS remplace les
> valeurs par défaut (`k` lit les valeurs réelles) - avant de monter les palonniers, fiez-vous au
> `servo start q` affiché sur le port série et à `k`. Vous pouvez aussi taper `e` puis Entrée dans
> la zone d'envoi série pour ramener les deux servomoteurs à la position de référence fixe de
> 1520 µs avant le montage (méthode équivalente et facultative, voir le tableau des commandes de
> [page 03](./03-build-flash.md)) ; dans les deux cas, la mise à zéro précise finale se fait avec
> `z` de [la page 05](./05-zero-tool.md).

> L'index des dents n'est qu'un **centrage grossier**. Le zéro précis doit être défini après
> l'assemblage complet et le flashage du firmware principal ([page 03](./03-build-flash.md)), avec
> [la calibration du point zéro de la page 05](./05-zero-tool.md) : déclarez la pose visuellement
> verticale comme q=0 (`z` n'utilise pas l'IMU et fonctionne dans toute pose), le résultat est
> enregistré automatiquement en NVS et conservé après coupure de courant, sans modifier la
> configuration ni reflasher. Même si le palonnier n'a pas été monté droit, vous pouvez définir le
> zéro ainsi ; ce n'est que lorsqu'un côté manque de course (servomoteur limité par 600/2400 µs)
> qu'il faut démonter le palonnier et le ré-indexer (environ 1–2 dents sur un MG90S). L'index des
> dents détermine la répartition de la course entre les deux côtés ; les limites articulaires du
> firmware (`Q_SHOULDER_MIN/MAX`, `Q_ELBOW_MIN/MAX`) doivent correspondre à la course réelle -
> ne les élargissez pas sans raison. Si, après la mise à zéro, le zéro s'est nettement déplacé
> par rapport à l'ancienne valeur, décalez ensemble les points de passage des séquences comme
> décrit à la page 05, sinon les poses physiques du redressement dérivent.

## 4.3 Assemblage de la base et du bras

1. Fixez la plaque inférieure et le support de servomoteur d'épaule avec des vis M3 pour former
   la base (hauteur totale d'environ 68 mm) ;
2. Installez le servomoteur d'épaule dans son support, palonnier vers le haut ; fixez le MG90S
   avec 2 vis autotaraudeuses sans fissurer le boîtier en plastique ;
3. Montez le support de servomoteur de coude sur le palonnier d'épaule et serrez (il forme le
   bras supérieur) ; installez le servomoteur de coude dans le support de coude ;
4. Reliez l'entretoise supérieure (avant-bras) au palonnier de coude ;
5. Une fois assemblé, amenez le bras à la verticale à la main (`q≈0`) et confirmez la cohérence
   avec le centre du servomoteur.

## 4.4 Câblage

Le robot utilise une carte porteuse de servomoteurs
(`hardware/s3mini-lsm6ds3/carrier-board/`) qui intègre le SuperMini, le LSM6DS3, l'alimentation
des servomoteurs et les deux servomoteurs ; sans carte porteuse, câblez en fil volant en suivant
les mêmes noms de broches, les connexions sont identiques.

| Dispositif | SuperMini / carte porteuse | Remarques |
|---|---|---|
| SuperMini 5V / GND | U1 `5V` / `GND` (réseau `5V` de la carte, J1 via F1) | alimenté par J1 en 5 V ; USB-C pour les données/le débogage |
| IMU VIN | U2 `VIN` ← `3V3` | alimentation logique 3.3 V |
| IMU SDA | U2 `SDA` ← GP6 | I²C 0x6A, 100 kHz |
| IMU SCL | U2 `SCL` ← GP7 | I²C 0x6A, 100 kHz |
| IMU CS / SA0 | `CS` → 3V3, `SA0` → GND | CS haut sélectionne l'I²C ; SA0 à la masse donne l'adresse 0x6A |
| Servomoteur d'épaule | J2 : `SIG` ← GP4, `V+` ← `SERVO_V+`, `GND` | PWM 50 Hz ; J2 = épaule |
| Servomoteur de coude | J3 : `SIG` ← GP5, `V+` ← `SERVO_V+`, `GND` | PWM 50 Hz ; J3 = coude |
| Alimentation des servomoteurs | J1 `+5V` / `GND` | 5 V / ≥5 A ; fusible réarmable F1 3 A, C1 1000 µF |
| Alimentation externe des servomoteurs (facultatif) | J4 `+V`, JP1 sur 2-3 | à utiliser uniquement si la tension des servomoteurs dépasse 5 V (JP1 1-2 par défaut = 5 V de la carte) |
| LED d'état (facultatif) | GP2 → R1 → D1 → GND | |
| Pastilles de test | TP_TX / TP_RX / TP_GND / TP_GP1 / TP_GP3 | pour le débogage |

Points de vigilance :

- `3V3` ne porte que les charges logiques (SuperMini + IMU + LED) ; le **V+ des servomoteurs ne
  doit jamais être relié au 3V3** ; la broche `3V3` du module U2 lui-même est une sortie de LDO -
  ne la raccordez pas ;
- J1 ne reçoit que du 5 V. Pour alimenter les servomoteurs sous une tension plus élevée, laissez
  JP1 en 2-3 et branchez l'alimentation externe sur J4 ; **ne branchez jamais une haute tension
  sur J1**, sous peine de détruire le SuperMini ;
- Vérifiez l'ordre des fils des connecteurs de servomoteur sur le matériel réel
  (SIG / V+ / GND) ; une inversion détruit le servomoteur ou la carte ; J2 = épaule, J3 = coude,
  ne les intervertissez pas ;
- Gardez les fils I²C aussi courts que possible (<10 cm) et évitez de les faire cheminer
  longtemps en parallèle avec l'alimentation des servomoteurs ; le module a ses propres
  résistances de tirage de 4.7 k ;
- À la première mise sous tension, ne branchez pas encore les servomoteurs : vérifiez au
  multimètre la tension et la polarité de V+ sur J2/J3 ; branchez ensuite un servomoteur pour
  tester, puis les deux ;
- Alimentation en débogage : le flashage, la surveillance série et la calibration `c` ne
  nécessitent que l'USB (les servomoteurs peuvent rester hors tension) ; `t` / `z` / `e` exigent
  que J1 soit alimenté. En fonctionnement normal, J1 reçoit l'alimentation 5 V et l'USB ne
  transporte que les données ;
- Ordre de câblage : masse commune et signaux → mise sous tension de J1 en 5 V → USB si le port
  série est nécessaire ; inversez au moment de la mise hors tension.

## 4.5 Orientation de montage de l'IMU

Le module LSM6DS3 se branche sur U2 (support 2×6) de la carte porteuse, sa position est fixée par
la carte. Le firmware active `IMU_YAW90` et convertit le vecteur up du repère IMU en coordonnées
du corps :

```c
up_body = (up_imu.y, -up_imu.x, up_imu.z)
```

**Auto-test à la mise sous tension** (possible une fois l'IMU montée et le firmware flashé) :

1. robot debout et immobile, la télémétrie doit donner `up ≈ (0, 0, +1)` ;
2. couchez successivement le haut du robot vers +X, −X, −Y et +Y ; `up` doit correspondre au
   tableau des poses couchées de [page 06, 6.5](./06-debug-and-calibrate.md) : `(-1,0,0)`,
   `(+1,0,0)`, `(0,+1,0)`, `(0,-1,0)` ;
3. si le signe de la composante horizontale est inversé, inversez le signe X / Y de l'IMU avec
   `i` / `j` puis revérifiez ; si les deux axes horizontaux sont interchangés (module tourné de
   90°), l'orientation de montage ne correspond pas à `IMU_YAW90` - remontez le module ou
   modifiez `IMU_YAW90` et le mappage dans `config.h`, puis reflashez.

Vus d'en dessous, les deux servomoteurs se suivent dans l'ordre **servomoteur d'épaule (en bas) →
servomoteur de coude (en haut)** ; ne les intervertissez pas lors du montage des palonniers ou du
câblage.

Après la mise sous tension, revérifiez les lectures up debout et dans les quatre poses couchées
selon [la page 06](./06-debug-and-calibrate.md).

---

[← Retour au sommaire du tutoriel](./index.md)
