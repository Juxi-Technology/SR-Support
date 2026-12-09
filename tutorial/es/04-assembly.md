---
title: 04 Montaje: imprimir, construir, cablear
description: Impresión, reindexado y centrado de los brazos de servo, tabla de cableado, orientación de montaje de la IMU y orden de encendido del SR-Support.
---

# 04 Montaje: imprimir, construir, cablear

> **Los usuarios de unidad acabada pueden omitir esta página**: la fábrica ya ha impreso,
> montado, cableado e inspeccionado la unidad (véase el estado de fábrica en el
> [índice](./index.md)). Sigue esta página solo si construyes desde piezas o sustituyes
> componentes.

## 4.1 Impresión e inspección

1. Imprime la placa inferior, el soporte del servo de hombro, el soporte del servo de codo y el
   puntal superior (1 de cada);
2. Comprueba con calibre el contorno de la base (~88 × 82 mm) y la altura total (68 mm);
3. Comprueba el encaje del alojamiento del servo con el brazo de servo de **21T** y atornilla
   solo cuando no haya interferencias; el MG90S tiene engranajes metálicos, pero un alojamiento
   demasiado ajustado pinza la carcasa del servo y bloquea el tren de engranajes, así que
   retoca el alojamiento antes de montarlo;
4. Pesa cada pieza impresa y anota el valor (compáralo con `hardware/v1/meshes/print_mass_model.json`);
   la masa total ronda los 136 g (estimación; prevalece el
   pesaje real).

## 4.2 Preparación de los servos (cero del firmware e instalación de los brazos)

1. **Cablea y flashea primero**: cablea ambos servos, la IMU, la alimentación de los servos y la
   masa común según la tabla de 4.4 (las piezas mecánicas aún sin montar; el firmware principal
   necesita la IMU para arrancar) y flashea el firmware principal según la
   [página 03, sección 3.1](./03-build-flash.md);
2. **Enciende hasta el cero del firmware**: abre el puerto serie a 115200 (herramientas serie /
   asistente serie en la [página 03, sección 3.3](./03-build-flash.md)) y enciende; tras
   completarse el arranque el firmware lleva ambos servos a q=0 (pulsos centrales por defecto
   1500 / 1500 µs); cuando el registro muestre `servo start q: 0.00 0.00 rad` y
   `ready; send g to run` (o `autorun on: ...`), los servos ya están en su posición;
3. **Apaga**: corta la alimentación de los servos (el USB puede seguir conectado) y confirma que
   ambos servos están descargados;
4. **Instala los brazos**: monta el brazo del hombro en el servo de modo que el brazo superior
   quede vertical; el brazo del codo, de modo que el antebrazo quede alineado con el brazo
   superior; los brazos del MG90S son de plástico: no aprietes demasiado los tornillos
   autorroscantes y, tras apretar, comprueba a mano que el recorrido no se agarrota;
5. Convención de direcciones (coincide con el simulador): `shoulder +q` mueve el brazo grande
   hacia **−Y**, `elbow +q` mueve el antebrazo hacia **+X**; los valores por defecto del
   firmware son `SERVO_SHOULDER_SIGN=-1`, `SERVO_ELBOW_SIGN=-1`.

> El centro por defecto del firmware, 1500 / 1500 µs, es el centro nominal del MG90S; si se
> calibró antes, el cero guardado en NVS sobrescribe los valores por defecto (`k` lee el valor
> real); antes de montar los brazos, guíate por el `servo start q` impreso y por `k`. También
> puedes escribir `e` en el cuadro de envío del puerto serie y pulsar Intro para que ambos
> servos vayan a la posición de referencia fija de 1520 µs antes de montar (procedimiento
> opcional equivalente; véase la tabla de comandos de la [página 03](./03-build-flash.md)); en
> cualquier caso, la puesta a cero fina final la realiza el comando `z` de la
> [página 05](./05-zero-tool.md).

> El índice de dientes solo es un **centrado grueso**. El punto cero preciso debe fijarse
> después del montaje completo y del flasheo del firmware principal
> ([página 03](./03-build-flash.md)) con la [calibración de punto cero de la página 05](./05-zero-tool.md):
> define la postura visualmente vertical como q=0 (`z` no depende de la IMU y funciona en
> cualquier postura), y el resultado se guarda automáticamente en NVS, se conserva tras apagar
> y reiniciar y no requiere cambiar la configuración ni reflashear. Aunque el brazo no se haya
> montado recto, esta puesta a cero lo corrige; solo cuando a un lado le falta recorrido (el
> servo se recorta en 600/2400 µs) hay que desmontar el brazo y reindexar los dientes (en el
> MG90S, unos 1–2 dientes). El índice de dientes determina el reparto de recorrido entre ambos
> lados; los límites articulares del firmware (`Q_SHOULDER_MIN/MAX`, `Q_ELBOW_MIN/MAX`) deben
> coincidir con el recorrido real: no los amplíes sin motivo. Si tras la puesta a cero el cero
> se ha movido notablemente respecto al valor anterior, desplaza los puntos de paso de las
> secuencias como se describe en la página 05, o las posturas físicas de incorporación se
> desviarán.

## 4.3 Montaje de la base y el brazo

1. Fija la placa inferior y el soporte del servo de hombro entre sí con tornillos M3 para formar
   la base (~68 mm de alto);
2. Instala el servo del hombro en su soporte, con el brazo del servo hacia arriba; fija el MG90S
   con 2 tornillos autorroscantes, sin agrietar la carcasa de plástico;
3. Monta el soporte del servo de codo sobre el brazo del hombro y apriétalo (forma el brazo
   superior); instala el servo del codo en el soporte del codo;
4. Conecta el puntal superior (antebrazo) al brazo del codo;
5. Tras el montaje, mueve el brazo a mano hasta la vertical (`q≈0`) y confirma que coincide con
   el centro del servo.

## 4.4 Cableado

El robot integra el SuperMini, el LSM6DS3, la alimentación de los servos y los dos
servos en una placa portadora de servos (`hardware/s3mini-lsm6ds3/carrier-board/`); sin la
placa portadora, cablea directamente según estas mismas conexiones: la relación de conexión no
cambia.

| Dispositivo | SuperMini / placa portadora | Notas |
|---|---|---|
| SuperMini 5V / GND | U1 `5V` / `GND` (red `5V` de la placa portadora, J1 vía F1) | Alimentado desde J1 5 V; USB-C para datos/depuración |
| IMU VIN | U2 `VIN` ← `3V3` | Alimentación lógica de 3.3 V |
| IMU SDA | U2 `SDA` ← GP6 | I²C 0x6A, 100 kHz |
| IMU SCL | U2 `SCL` ← GP7 | I²C 0x6A, 100 kHz |
| IMU CS / SA0 | `CS` → 3V3, `SA0` → GND | CS en alto selecciona I²C; SA0 a GND da la dirección 0x6A |
| Servo de hombro | J2: `SIG` ← GP4, `V+` ← `SERVO_V+`, `GND` | PWM de 50 Hz; J2 = hombro |
| Servo de codo | J3: `SIG` ← GP5, `V+` ← `SERVO_V+`, `GND` | PWM de 50 Hz; J3 = codo |
| Alimentación de servos | J1 `+5V` / `GND` | 5 V / ≥5 A; F1 fusible rearmable de 3 A, C1 1000 µF |
| Alimentación externa de servos (opcional) | J4 `+V`, JP1 a 2-3 | Solo si la tensión de los servos supera 5 V (JP1 1-2 por defecto = 5 V de la placa) |
| LED de estado (opcional) | GP2 → R1 → D1 → GND | |
| Pads de prueba | TP_TX / TP_RX / TP_GND / TP_GP1 / TP_GP3 | Para depuración |

Avisos:

- `3V3` solo alimenta cargas lógicas (SuperMini + IMU + LED), **el V+ de los servos no debe
  conectarse nunca a 3V3**; el pin `3V3` del propio módulo U2 es una salida del LDO y no se
  conecta;
- J1 solo admite 5 V. Si los servos necesitan más tensión, puentea JP1 en 2-3 y conecta la
  fuente externa a J4, **nunca metas alta tensión en J1**, o quemarás el SuperMini;
- Comprueba el orden de hilos de los conectores de servo en la pieza real (SIG / V+ / GND):
  invertirlo quema el servo o la placa; J2 es el hombro y J3 el codo, no los intercambies;
- Mantén los cables I²C lo más cortos posible (<10 cm) y no los tiendas en paralelo largo con
  los cables de alimentación de los servos; el módulo incluye pull-ups de 4.7 k;
- En el primer encendido no conectes aún los servos; comprueba con un multímetro la tensión y la
  polaridad de V+ en J2/J3; luego prueba con un servo y al final con los dos;
- Alimentación de depuración: para flashear, monitorizar el puerto serie y la calibración `c`
  basta con el USB (los servos pueden estar sin alimentar); `t` / `z` / `e` necesitan
  alimentación en J1. Durante el funcionamiento normal, J1 va a la fuente de 5 V y el USB solo
  lleva datos;
- Orden de cableado: masa y señales → conectar J1 5 V → USB cuando haga falta el puerto serie;
  al apagar, al revés.

## 4.5 Orientación de montaje de la IMU

El módulo LSM6DS3 va insertado en U2 de la placa portadora (zócalo 2×6); su posición viene
fijada por la placa portadora. El firmware habilita `IMU_YAW90`, que convierte el vector up del
sistema de coordenadas de la IMU al marco del cuerpo:

```c
up_body = (up_imu.y, -up_imu.x, up_imu.z)
```

**Autocomprobación al encender** (posible una vez montada la IMU y flasheado el firmware):

1. Con el robot en vertical y quieto, la telemetría debe dar `up ≈ (0, 0, +1)`;
2. Tumba el robot con la parte superior hacia +X, −X, −Y y +Y respectivamente; `up` debe
   coincidir con la tabla de posturas tumbadas de la [página 06, 6.5](./06-debug-and-calibrate.md):
   `(-1,0,0)`, `(+1,0,0)`, `(0,+1,0)`, `(0,-1,0)`;
3. Si los signos de las componentes horizontales están invertidos, usa `i` / `j` para invertir
   el signo X / Y de la IMU y vuelve a comprobarlo; si los dos ejes horizontales están
   intercambiados (el módulo girado 90°), la orientación de montaje no coincide con
   `IMU_YAW90`: vuelve a montar el módulo o cambia `IMU_YAW90` y el mapeo en `config.h` y
   reflashea.

Visto desde abajo hacia arriba, el orden de los dos servos es **servo de hombro (abajo) →
servo de codo (arriba)**; no los intercambies al montar los brazos ni al cablear.

Tras encender, revisa de nuevo en la [página 06](./06-debug-and-calibrate.md) las lecturas de
`up` en vertical y en las cuatro posturas tumbadas.

---

[← Volver al índice del tutorial](./index.md)
