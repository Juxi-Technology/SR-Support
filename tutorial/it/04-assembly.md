---
title: 04 Assemblaggio: stampa, montaggio, cablaggio
description: Stampa, re-indicizzazione e centratura delle squadrette dei servomotori, tabella dei collegamenti, orientamento di montaggio dell'IMU e ordine di accensione per SR-Support.
---

# 04 Assemblaggio: stampa, montaggio, cablaggio

> **Gli utenti di un'unità finita possono saltare questa pagina**: la fabbrica ha già stampato,
> assemblato, cablato e ispezionato l'unità (vedi lo [stato di fabbrica nell'indice](./index.md)).
> Segui questa pagina solo se costruisci dai componenti o sostituisci componenti.

## 4.1 Stampa e ispezione

1. Stampa la piastra inferiore, il supporto del servomotore di spalla, il supporto del
   servomotore di gomito e il montante superiore (1 ciascuno);
2. controlla con un calibro che la sagoma della base sia ~88 × 82 mm e l'altezza totale 68 mm;
3. verifica l'accoppiamento tra gli alloggiamenti dei servomotori e la squadretta **21T** e
   avvita solo se non ci sono interferenze; l'MG90S ha ingranaggi metallici, ma un alloggiamento
   troppo stretto serra la scocca del servomotore e blocca il riduttore: rifinisci
   l'alloggiamento prima di montare;
4. pesa ogni parte stampata e registrala (confronto con `hardware/v1/meshes/print_mass_model.json`);
   la massa totale è di circa 136 g (stima; fa fede la misura
   reale).

## 4.2 Preparazione dei servomotori (zero del firmware e installazione delle squadrette)

1. **Collega prima i cavi e scrivi il firmware**: collega i due canali dei servomotori, l'IMU,
   l'alimentazione dei servomotori e la massa comune secondo la tabella di 4.4 (le parti
   meccaniche ancora no; il firmware principale richiede l'IMU per avviarsi), poi scrivi in flash
   il firmware principale secondo la [pagina 03, sezione 3.1](./03-build-flash.md);
2. **Accendi fino allo zero del firmware**: apri la porta seriale a 115200 (strumenti seriali /
   assistente seriale: [pagina 03, sezione 3.3](./03-build-flash.md)) e accendi; al termine
   dell'avvio il firmware porta entrambi i servomotori a q=0 (impulsi di centratura predefiniti
   1500 / 1500 µs); quando sulla seriale compaiono `servo start q: 0.00 0.00 rad` e
   `ready; send g to run` (oppure `autorun on: ...`), i servomotori sono allo zero;
3. **Spegni**: togli l'alimentazione ai servomotori (l'USB può restare collegato) e conferma che
   entrambi i servomotori non siano più sotto sforzo;
4. **Installa le squadrette**: monta la squadretta della spalla in modo che il braccio superiore
   sia verticale; quella del gomito in modo che l'avambraccio sia in linea con il braccio; la
   squadretta MG90S è in plastica: non serrare troppo le viti autofilettanti e, una volta serrata,
   verifica a mano che la corsa non si impunti;
5. convenzione di direzione (coerente con il simulatore): `shoulder +q` muove il braccio grande
   verso **−Y**, `elbow +q` muove l'avambraccio verso **+X**; i valori predefiniti del firmware
   sono `SERVO_SHOULDER_SIGN=-1`, `SERVO_ELBOW_SIGN=-1`.

> L'impulso di centratura predefinito 1500 / 1500 µs del firmware è il centro nominale
> dell'MG90S; se hai già calibrato, lo zero salvato in NVS sovrascrive il valore predefinito
> (`k` mostra i valori reali), quindi prima di montare le squadrette fai fede al
> `servo start q` stampato sulla seriale e a `k`. In alternativa puoi digitare `e` nella casella
> di invio seriale e premere Invio per riportare entrambi i servomotori alla posizione di
> riferimento fissa di 1520 µs e montare lì (variante opzionale equivalente, vedi la tabella dei
> comandi della [pagina 03](./03-build-flash.md)); in entrambi i casi lo zero fine si fa con `z`
> della [pagina 05](./05-zero-tool.md).

> La dentatura della squadretta è solo un **centraggio grossolano**. Lo zero preciso va impostato
> dopo l'assemblaggio completo e il flash del firmware principale ([pagina 03](./03-build-flash.md)),
> con la [calibrazione dello zero della pagina 05](./05-zero-tool.md): la posa visivamente
> verticale diventa q=0 (`z` non usa l'IMU e funziona in qualsiasi posa), il risultato viene
> salvato automaticamente in NVS e resta valido dopo lo spegnimento e il riavvio, senza
> modificare la configurazione né riscrivere il firmware. Anche se la squadretta non è stata
> montata perfettamente, l'azzeramento lo corregge; solo se un lato è a corto di corsa (il
> servomotore viene limitato a 600/2400 µs) devi estrarre la squadretta e spostarla di un dente
> (con l'MG90S circa 1–2 denti). L'indicizzazione della squadretta determina come la corsa si
> divide tra i due lati; i limiti dei giunti del firmware (`Q_SHOULDER_MIN/MAX`,
> `Q_ELBOW_MIN/MAX`) devono corrispondere alla corsa reale: non allargarli arbitrariamente. Dopo
> l'azzeramento, se lo zero si è spostato in modo evidente rispetto al valore precedente, sposta
> tutti i waypoint delle sequenze come descritto alla pagina 05, altrimenti le pose fisiche di
> rialzata derivano.

## 4.3 Assemblaggio di base e braccio

1. Fissa la piastra inferiore e il supporto del servomotore di spalla con viti M3 per formare la
   base (altezza totale ~68 mm);
2. installa il servomotore di spalla nel suo supporto, con la squadretta verso l'alto; l'MG90S si
   fissa con 2 viti autofilettanti, senza crepare la scocca in plastica;
3. fissa il supporto del servomotore di gomito alla squadretta della spalla e serra (forma il
   braccio superiore); installa il servomotore di gomito nel supporto del gomito;
4. collega il montante superiore (avambraccio) alla squadretta del gomito;
5. dopo il montaggio porta il braccio in verticale a mano (`q≈0`) e conferma che coincida con il
   centro dei servomotori.

## 4.4 Cablaggio

Il robot usa una scheda portante per servomotori (`hardware/s3mini-lsm6ds3/carrier-board/`)
che integra SuperMini, LSM6DS3, l'alimentazione dei servomotori e i due canali servo; senza la
scheda portante, collega i fili seguendo gli stessi nomi: le connessioni non cambiano.

| Dispositivo | SuperMini / scheda portante | Note |
|---|---|---|
| SuperMini 5V / GND | U1 `5V` / `GND` (rete `5V` della scheda, J1 tramite F1) | Alimentato dal 5 V di J1; l'USB-C serve per dati/debug |
| IMU VIN | U2 `VIN` ← `3V3` | Alimentazione logica a 3.3 V |
| IMU SDA | U2 `SDA` ← GP6 | I²C 0x6A, 100 kHz |
| IMU SCL | U2 `SCL` ← GP7 | I²C 0x6A, 100 kHz |
| IMU CS / SA0 | `CS` → 3V3, `SA0` → GND | CS alto seleziona I²C; SA0 a massa dà l'indirizzo 0x6A |
| Servomotore di spalla | J2: `SIG` ← GP4, `V+` ← `SERVO_V+`, `GND` | PWM a 50 Hz; J2 = spalla |
| Servomotore di gomito | J3: `SIG` ← GP5, `V+` ← `SERVO_V+`, `GND` | PWM a 50 Hz; J3 = gomito |
| Alimentazione servomotori | J1 `+5V` / `GND` | 5 V / ≥5 A; F1 fusibile autoripristinante 3 A, C1 1000 µF |
| Alimentazione esterna dei servomotori (opzionale) | J4 `+V`, JP1 su 2-3 | Solo se la tensione dei servomotori è superiore a 5 V; JP1 1-2 (predefinito) = 5 V della scheda |
| LED di stato (opzionale) | GP2 → R1 → D1 → GND | |
| Pad di test | TP_TX / TP_RX / TP_GND / TP_GP1 / TP_GP3 | Per il debug |

Note:

- `3V3` porta solo carichi logici (SuperMini + IMU + LED): **il V+ dei servomotori non va mai
  collegato a 3V3**; il pin `3V3` del modulo U2 è l'uscita dell'LDO e non si collega;
- J1 accetta solo 5 V. Se i servomotori richiedono una tensione più alta, cortocircuita JP1
  su 2-3 e collega l'alimentazione esterna a J4; **non portare mai tensioni elevate su J1**,
  altrimenti bruci la SuperMini;
- controlla la sequenza dei fili dei connettori servo sul pezzo reale (SIG / V+ / GND): una
  polarità invertita brucia il servomotore o la scheda; J2 va alla spalla e J3 al gomito, non
  invertirli;
- tieni i fili I²C corti (<10 cm) e non farli correre a lungo in parallelo ai fili
  dell'alimentazione dei servomotori; il modulo ha pull-up da 4.7 k integrati;
- alla prima accensione lascia prima scollegati i servomotori, verifica con un multimetro
  tensione e polarità di V+ su J2/J3; poi prova un servomotore, infine entrambi;
- alimentazione durante il debug: per flash, monitor seriale e calibrazione `c` basta collegare
  l'USB (i servomotori possono restare spenti); `t` / `z` / `e` richiedono tensione su J1.
  Durante il funzionamento normale J1 va al 5 V e l'USB serve solo per i dati;
- ordine di cablaggio: massa e segnali → alimentazione 5 V su J1 → USB per la seriale quando
  serve; allo spegnimento l'ordine è inverso.

## 4.5 Orientamento di montaggio dell'IMU

Il modulo LSM6DS3 si inserisce su U2 (zoccolo 2×6) della scheda portante; la posizione è fissata
dalla scheda. Il firmware abilita `IMU_YAW90` e converte il vettore up dal sistema di riferimento
dell'IMU alle coordinate del corpo:

```c
up_body = (up_imu.y, -up_imu.x, up_imu.z)
```

**Autotest all'accensione** (si può fare una volta montata l'IMU e scritto il firmware):

1. con il robot in piedi e fermo la telemetria deve dare `up ≈ (0, 0, +1)`;
2. inclina la parte superiore verso +X, −X, −Y e +Y: `up` deve corrispondere alla tabella delle
   pose sdraiate della [pagina 06, 6.5](./06-debug-and-calibrate.md): `(-1,0,0)`, `(+1,0,0)`,
   `(0,+1,0)`, `(0,-1,0)`;
3. se i segni delle componenti orizzontali sono opposti, inverti i segni X / Y dell'IMU con `i` /
   `j` e ricontrolla; se i due assi orizzontali sono scambiati (modulo ruotato di 90°),
   l'orientamento di montaggio non corrisponde a `IMU_YAW90`: rimonta il modulo oppure modifica
   `IMU_YAW90` e la mappatura in `config.h` e riscrivi il firmware.

Visti dal basso, l'ordine dei due servomotori è **spalla (in basso) → gomito (in alto)**: non
scambiarli quando monti le squadrette o fai il cablaggio.

Dopo l'accensione, riverifica alla [pagina 06](./06-debug-and-calibrate.md) le letture di up in
posizione eretta e nelle quattro pose sdraiate.

---

[← Torna all'indice del tutorial](./index.md)
