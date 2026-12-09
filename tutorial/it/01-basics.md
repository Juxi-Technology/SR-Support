---
title: 01 Nozioni di base
description: Principio di funzionamento, specifiche e BOM di SR-Support.
---

# 01 Nozioni di base

## 1.1 Principio di funzionamento

SR-Support è un dispositivo auto-raddrizzante attivo a 2-DOF (spalla + gomito):

- **Meccanismo**: un braccio a due giunti montato su una base quadrata; la spalla ruota attorno
  all'asse longitudinale del corpo e il gomito piega l'avambraccio;
- **Sensori**: un'IMU a 6 assi fornisce il quaternione di assetto; il firmware classifica ogni
  caduta in una delle quattro pose (`pitch_pos/neg`, `roll_pos/neg`, vedi
  [pagina 06](./06-debug-and-calibrate.md) 6.5) a partire dal vettore up nel sistema di
  riferimento del corpo;
- **Azionamento**: un esecutore di sequenze di riferimento - ogni posa ha una sequenza di
  waypoint (20 tick per waypoint, velocità di variazione 0.08 rad/tick) che pianta/fa leva con
  il braccio per far rotolare il corpo di nuovo in posizione eretta; `roll_neg` usa inoltre
  pompaggi a cuneo del gomito e un fallback a colpo di frusta;
- **Ripieghi**: timeout di 14 s, ri-pianificazione della posa e nuovo tentativo automatico dopo
  la soglia di caduta; `roll_neg` usa mantenimenti adattivi per stadio ed esce in ritrazione
  appena è in posizione eretta;
- **Verificato**: tutte e quattro le direzioni sono verificate sul robot reale: il più delle volte rialzata diretta (circa 3 s), e i rotolamenti occasionali vengono recuperati dal fallback di replan di posa (al massimo circa 28 s nel retest del 2026-12-09); lo stesso modello guida la simulazione MuJoCo e il gemello digitale in tempo reale dell'hardware ([pagina 09](./09-mujoco.md)).

## 1.2 Panoramica

| Voce | Specifica |
|---|---|
| Base | ~88 × 82 mm, 68 mm di altezza (piastra inferiore + supporto del servomotore di spalla, stampati in 3D) |
| Braccio | Asse della spalla 56 mm sopra la base, gomito 40.1 mm sopra la spalla; montante dell'avambraccio ~17 cm (tubo da 12 mm) |
| Massa | ~136 g (stima dal modello v1 con 2× MG90S; fa fede la pesatura reale) |
| Spalla | MG90S; limiti manuali e della policy ±1.45 rad (campo del giunto nella simulazione `[-1.07, +2.07]`) |
| Gomito | MG90S; limiti manuali e della policy ±1.45 rad |
| Controllore | ESP32-S3 SuperMini (4 MB Flash, USB-C nativo; framework Arduino / PlatformIO) |
| Assetto | IMU a 6 assi LSM6DS3 (indirizzo I²C 0x6A, 100 kHz, WHO_AM_I 0x69) |
| Pilotaggio servomotori | LEDC dell'ESP32, 50 Hz, 14 bit, larghezza d'impulso 600–2400 µs |

## 1.3 BOM

| Categoria | Componente | Q.tà | Note |
|---|---|---|---|
| Struttura | Stampati in 3D: piastra inferiore, supporto del servomotore di spalla, supporto del servomotore di gomito, montante superiore | 1 ciascuno | PETG o PLA, 15% di riempimento; gli alloggiamenti dei servomotori lasciano 0.3–0.5 mm di gioco per la sagoma MG90S; le squadrette sono quelle fornite con i servomotori |
| Azionamento | Micro servomotore MG90S 180° PWM | 2 | Ingranaggi metallici, ~13 g; ~1.8 kg·cm a 4.8 V / 2.2 kg·cm a 6 V |
| Controllore | ESP32-S3 SuperMini | 1 | 4 MB Flash, pad laterali a semiforo per montaggio SMD, USB-C nativo |
| Sensore | Modulo IMU a 6 assi LSM6DS3 | 1 | Alimentazione 3.3 V (VIN tramite LDO integrato nel modulo) |
| Adattatore | Scheda portante per servomotori (SuperMini + LSM6DS3 + due connettori servo) | 1 | Montaggio SMD a semiforo, connettori per servomotori, jumper di alimentazione JP1; cablaggio alla [pagina 04, 4.4](./04-assembly.md) |
| Cablaggio | Cavo dati USB-C, fili Dupont, prolunghe per servomotori | diversi | — |
| Alimentazione | Alimentatore per servomotori 5 V / ≥5 A | 1 | Il 5 V alimenta sia il pad 5V della SuperMini sia la linea dei servomotori (massa comune); **verificato per tutte e quattro le direzioni di rialzata** |

> L'MG90S ha ingranaggi metallici: uno stallo raramente li spoglia, ma uno stallo prolungato surriscalda il motore. Durante il debug non forzare
> contro un fermo per più di 1 s e non lasciarlo in appoggio su un limite meccanico
> (vedi [pagina 10](./10-troubleshooting.md)).

---

[← Torna all'indice del tutorial](./index.md)
