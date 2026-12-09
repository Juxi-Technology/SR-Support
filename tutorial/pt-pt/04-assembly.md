---
title: 04 Montagem: imprimir, montar, ligar
description: Impressão, reindexação e centragem do horn do servo, tabela de ligações, orientação de montagem da IMU e ordem de ligação do SR-Support.
---

# 04 Montagem: imprimir, montar, ligar

> **Os utilizadores de unidades acabadas podem saltar esta página**: a fábrica já imprimiu,
> montou, ligou e inspecionou a unidade (ver a secção de estado de fábrica no
> [índice](./index.md)). Siga esta página apenas quando construir a partir de peças ou
> substituir componentes.

## 4.1 Impressão e inspeção

1. Imprima a placa inferior, o suporte do servo do ombro, o suporte do servo do cotovelo e o
   montante superior (1 de cada);
2. Verifique com um paquímetro o contorno da base (~88 × 82 mm) e a altura total (68 mm);
3. Verifique o encaixe do alojamento do servo com o horn de **21T** e só aperte os parafusos
   quando não houver interferência; o MG90S tem engrenagens metálicas, mas um alojamento apertado
   demais prende a carcaça do servo e bloqueia o conjunto de engrenagens — corrija o alojamento
   antes de montar;
4. Pese cada peça impressa e registe o valor (compare com
   `hardware/v1/meshes/print_mass_model.json`); o robô completo
   pesa cerca de 136 g (estimativa; prevalece a medição real).

## 4.2 Preparação dos servos (zero do firmware e instalação dos horns)

1. **Ligue primeiro e grave o firmware**: ligue os dois servos, a IMU, a alimentação dos servos
   e a massa comum conforme a tabela de ligações em 4.4 (as peças mecânicas ainda não montadas;
   o firmware principal precisa da IMU para arrancar) e grave o firmware principal conforme a
   [página 03, secção 3.1](./03-build-flash.md);
2. **Ligar até ao zero do firmware**: abra a porta série a 115200 (as ferramentas de série / o
   assistente série estão na [página 03, secção 3.3](./03-build-flash.md)) e ligue a
   alimentação; após o arranque, o firmware leva ambos os servos a q=0 (impulsos centrais por
   omissão de 1500 / 1500 µs). Quando a série mostrar `servo start q: 0.00 0.00 rad` e
   `ready; send g to run` (ou `autorun on: ...`), os servos estão no zero;
3. **Desligue**: corte a alimentação dos servos (o USB pode ficar ligado) e confirme que ambos
   os servos ficaram sem torque;
4. **Instale os horns**: monte o horn do ombro no servo de modo a que o braço superior fique
   vertical, e o horn do cotovelo de modo a que o antebraço fique alinhado com o braço superior;
   os horns do MG90S são de plástico — não aperte em excesso os parafusos autoatarraxantes e,
   depois de apertar, verifique o curso à mão;
5. Convenção de direções (igual à da simulação): `shoulder +q` move o braço grande para **−Y**,
   `elbow +q` move o antebraço para **+X**; os valores por omissão do firmware são
   `SERVO_SHOULDER_SIGN=-1`, `SERVO_ELBOW_SIGN=-1`.

> Os impulsos centrais por omissão de 1500 / 1500 µs são o centro nominal do MG90S;
> se já tiver calibrado antes, o zero guardado na NVS sobrepõe-se ao valor por omissão (o `k`
> mostra o valor real) — antes de montar os horns, guie-se pelo `servo start q` impresso na
> série e pelo `k`. Também pode escrever `e` na caixa de envio da série e premir Enter para
> colocar ambos os servos na referência fixa de 1520 µs antes de montar (alternativa
> equivalente e opcional, ver a tabela de comandos da [página 03](./03-build-flash.md)); de
> qualquer forma, o `z` da [página 05](./05-zero-tool.md) faz a definição fina final do zero.

> A posição dos dentes é apenas uma **centragem grosseira**. O ponto zero preciso tem de ser
> definido depois de a montagem completa estar feita e o firmware principal gravado
> ([página 03](./03-build-flash.md)), com a
> [calibração do ponto zero da página 05](./05-zero-tool.md): declare como q=0 a postura
> visualmente vertical (o `z` não usa a IMU e funciona em qualquer postura) e o resultado é
> guardado automaticamente na NVS, mantido após corte de energia — sem alterar configurações
> nem voltar a gravar. Mesmo que o horn não tenha sido montado na perfeição, o zero corrige-o;
> só quando um dos lados não tiver curso suficiente (o servo fica limitado a 600/2400 µs) é
> preciso tirar o horn e reindexá-lo (no MG90S, cerca de 1–2 dentes). O índice do horn determina
> como o curso se reparte entre os dois lados; os limites das juntas no firmware
> (`Q_SHOULDER_MIN/MAX`, `Q_ELBOW_MIN/MAX`) têm de corresponder ao curso real — não os alargue.
> Se, após o ponto zero, o zero se deslocar muito em relação ao valor anterior, desloque os
> waypoints das sequências como descrito na página 05, caso contrário as posturas físicas de
> levantamento desviam-se.

## 4.3 Montagem da base e do braço

1. Fixe a placa inferior ao suporte do servo do ombro com parafusos M3 para formar a base
   (~68 mm de altura);
2. Instale o servo do ombro no respetivo suporte, com o horn voltado para cima; o MG90S
   fixa-se com 2 parafusos autoatarraxantes — não fenda a carcaça de plástico;
3. Monte o suporte do servo do cotovelo no horn do ombro e aperte (forma o braço superior);
   instale o servo do cotovelo no suporte do cotovelo;
4. Ligue o montante superior (antebraço) ao horn do cotovelo;
5. Depois de montar, coloque o braço na vertical à mão (`q≈0`) e confirme que coincide com o
   centro dos servos.

## 4.4 Ligações

O robô usa uma placa portadora de servos (`hardware/s3mini-lsm6ds3/carrier-board/`)
que integra o SuperMini, o LSM6DS3, a alimentação dos servos e os dois servos; sem a placa
portadora, ligue fios soltos segundo os mesmos nomes de rede — as relações de ligação não
mudam.

| Dispositivo | SuperMini / placa portadora | Notas |
|---|---|---|
| SuperMini 5V / GND | U1 `5V` / `GND` (rede `5V` da placa portadora, J1 via F1) | Alimentado por J1 5 V; USB-C para dados/depuração |
| VIN da IMU | U2 `VIN` ← `3V3` | Alimentação lógica de 3.3 V |
| SDA da IMU | U2 `SDA` ← GP6 | I²C 0x6A, 100 kHz |
| SCL da IMU | U2 `SCL` ← GP7 | I²C 0x6A, 100 kHz |
| CS / SA0 da IMU | `CS` → 3V3, `SA0` → GND | CS em nível alto seleciona I²C; SA0 à massa dá o endereço 0x6A |
| Servo do ombro | J2: `SIG` ← GP4, `V+` ← `SERVO_V+`, `GND` | PWM de 50 Hz; J2 = ombro |
| Servo do cotovelo | J3: `SIG` ← GP5, `V+` ← `SERVO_V+`, `GND` | PWM de 50 Hz; J3 = cotovelo |
| Alimentação dos servos | J1 `+5V` / `GND` | 5 V / ≥5 A; F1 fusível rearmável de 3 A, C1 1000 µF |
| Alimentação externa dos servos (opcional) | J4 `+V`, JP1 em 2-3 | Só quando a tensão dos servos for superior a 5 V (predefinição: JP1 em 1-2 = 5 V de bordo do J1) |
| LED de estado (opcional) | GP2 → R1 → D1 → GND | |
| Pastilhas de teste | TP_TX / TP_RX / TP_GND / TP_GP1 / TP_GP3 | para depuração |

Notas:

- O `3V3` só alimenta cargas lógicas (SuperMini + IMU + LED); **o V+ dos servos nunca pode ir
  ao 3V3**; o pino `3V3` do próprio módulo U2 é a saída do LDO e não se liga;
- O J1 só recebe 5 V. Para os servos usarem uma tensão mais alta, feche JP1 em 2-3 e ligue a
  fonte externa ao J4; **nunca ligue alta tensão ao J1**, caso contrário queima o SuperMini;
- Confirme a ordem dos fios dos conectores dos servos (SIG / V+ / GND) na peça real; inverter
  queima o servo ou a placa; J2 é o ombro, J3 é o cotovelo — não os troque;
- Mantenha os fios I²C curtos (<10 cm) e não os faça correr longos trechos paralelos aos fios
  de alimentação dos servos; o módulo já traz pull-ups de 4.7 k;
- Na primeira ligação, não ligue os servos; confirme com um multímetro a tensão e a polaridade
  de V+ em J2/J3; depois teste com um servo e só por fim com os dois;
- Alimentação durante a depuração: para gravar, monitorizar a série e calibrar com `c` basta o
  USB (os servos podem ficar sem alimentação); `t` / `z` / `e` precisam de tensão no J1. Em
  funcionamento autónomo, o J1 recebe a fonte de 5 V e o USB só transporta dados;
- Ordem de ligação: massa e sinais → ligar os 5 V do J1 → USB quando for precisa a porta
  série; ao desligar, inverta.

## 4.5 Orientação de montagem da IMU

O módulo LSM6DS3 encaixa no U2 da placa portadora (base de 2×6), pelo que a posição é fixada
pela placa. O firmware ativa `IMU_YAW90` e converte o vetor up do referencial da IMU para
coordenadas do corpo:

```c
up_body = (up_imu.y, -up_imu.x, up_imu.z)
```

**Autoverificação na ligação** (possível depois de montar a IMU e gravar o firmware):

1. Com o robô vertical e parado, a telemetria deve mostrar `up ≈ (0, 0, +1)`;
2. Deite o topo para +X, −X, −Y e +Y; o `up` deve coincidir com a tabela de posturas deitadas
   da [página 06, secção 6.5](./06-debug-and-calibrate.md): `(-1,0,0)`, `(+1,0,0)`,
   `(0,+1,0)`, `(0,-1,0)`;
3. Se os sinais das componentes horizontais estiverem trocados, inverta os sinais X / Y da IMU
   com `i` / `j` e confirme de novo; se os dois eixos horizontais estiverem trocados entre si
   (módulo rodado 90°), a montagem não corresponde a `IMU_YAW90` — remonte o módulo ou altere
   `IMU_YAW90` e o mapeamento no `config.h` e volte a gravar.

De baixo para cima, a ordem dos dois servos é **ombro (inferior) → cotovelo (superior)**; não
os troque ao montar os horns nem ao ligar.

Após ligar, reveja na [página 06 de depuração](./06-debug-and-calibrate.md) as leituras de up
na vertical e nas quatro posturas deitadas.

---

[← Voltar ao índice do tutorial](./index.md)
