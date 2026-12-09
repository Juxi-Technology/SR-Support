---
title: 04 Montagem: imprimir, montar e ligar
description: Impressão, reindexação e centralização do horn do servo, tabela de fiação, orientação de montagem da IMU e ordem de energização do SR-Support.
---

# 04 Montagem: imprimir, montar e ligar

> **Usuários de unidades prontas podem pular esta página**: a fábrica já concluiu a impressão, a
> montagem, a fiação e a inspeção do cabeamento (veja o
> [estado de fábrica no índice](./index.md)). Siga esta página apenas ao montar a partir das peças
> ou substituir componentes.

## 4.1 Impressão e inspeção

1. Imprima a placa inferior, o suporte do servo do ombro, o suporte do servo do cotovelo e a
   travessa superior (1 de cada);
2. Use um paquímetro para conferir o contorno da base (~88 × 82 mm) e a altura total de 68 mm;
3. Verifique o encaixe dos alojamentos dos servos com o horn de **21T** e só aperte os parafusos
   quando não houver interferência; o MG90S tem engrenagens metálicas, mas um alojamento apertado
   demais prende a carcaça do servo e trava o trem de engrenagens — ajuste o alojamento antes de
   instalar;
4. Pese cada peça impressa e registre (compare com `hardware/v1/meshes/print_mass_model.json`);
   a massa total fica em ~136 g (estimativa; vale a
   medição real).

## 4.2 Preparação dos servos (zero do firmware e instalação do horn)

1. **Faça a fiação e grave o firmware primeiro**: ligue os dois servos, a IMU, a alimentação dos
   servos e o terra comum conforme a tabela em 4.4 (peças mecânicas ainda não montadas; o firmware
   principal precisa da IMU para inicializar) e depois grave o firmware principal conforme a
   [página 03, seção 3.1](./03-build-flash.md);
2. **Energize até o zero do firmware**: abra a porta serial a 115200 (ferramentas seriais /
   assistente serial na [página 03, seção 3.3](./03-build-flash.md)) e ligue; após a inicialização
   o firmware leva os dois servos a q=0 (pulsos centrais padrão 1500 / 1500 µs); quando a serial
   mostrar `servo start q: 0.00 0.00 rad` e `ready; send g to run` (ou `autorun on: ...`), os
   servos estão no zero;
3. **Desligue**: corte a alimentação dos servos (o USB pode permanecer conectado) e confirme que
   os dois servos estão sem carga;
4. **Instale os horns**: monte o horn do ombro de modo que o braço superior fique vertical; o horn
   do cotovelo deve deixar o antebraço alinhado com o braço superior; os horns do MG90S são de
   plástico — não aperte demais os parafusos auto-roscantes e, após apertar, verifique manualmente
   que o curso não trava;
5. Convenção de direção (igual à do simulador): `shoulder +q` move o braço grande na direção
   **−Y**, `elbow +q` move o antebraço na direção **+X**; os padrões do firmware são
   `SERVO_SHOULDER_SIGN=-1`, `SERVO_ELBOW_SIGN=-1`.

> Os centros padrão de 1500 / 1500 µs do firmware são exatamente o centro nominal do MG90S; se
> você já calibrou antes, o zero gravado na NVS substitui esses padrões (`k` lê o valor real) —
> antes de instalar o horn, use o `servo start q` impresso na serial e o `k` como referência. Você
> também pode digitar `e` na caixa de envio serial e pressionar Enter para levar os dois servos à
> posição de referência fixa de 1520 µs antes de instalar (alternativa equivalente e opcional,
> veja a tabela de comandos da [página 03](./03-build-flash.md)); de qualquer forma, o `z` da
> [página 05](./05-zero-tool.md) faz o ajuste fino final do zero.

> O índice do horn é apenas uma **centralização grosseira**. O zero preciso deve ser definido após
> a montagem completa e a gravação do firmware principal ([página 03](./03-build-flash.md)), usando
> a [calibração de zero da página 05](./05-zero-tool.md) para declarar a pose visualmente vertical
> como q=0 (`z` não depende da IMU e funciona em qualquer pose); o resultado é gravado
> automaticamente na NVS, sobrevive a um ciclo de energia e não exige alterar configuração nem
> regravar. Mesmo que o horn não tenha sido montado exatamente, a zeragem corrige isso; só quando
> faltar curso de um lado (servo limitado pelo PWM de 600/2400 µs) será preciso remover o horn e
> mudar os dentes (no MG90S, ~1–2 dentes). O índice do horn define como o curso se divide entre os
> dois lados; os limites de junta do firmware (`Q_SHOULDER_MIN/MAX`, `Q_ELBOW_MIN/MAX`) devem
> corresponder ao curso real — não os amplie. Se, após a zeragem, o zero se deslocar claramente em
> relação ao valor antigo, desloque todos os waypoints da sequência conforme a página 05; caso
> contrário as poses físicas de endireitamento derivam.

## 4.3 Montagem da base e do braço

1. Fixe a placa inferior e o suporte do servo do ombro juntos com parafusos M3 para formar a base
   (altura total ~68 mm);
2. Instale o servo do ombro no suporte do ombro, com o horn voltado para cima; fixe o MG90S com 2
   parafusos auto-roscantes, sem rachar a carcaça plástica;
3. Instale o suporte do servo do cotovelo no horn do ombro e aperte (ele forma o braço superior);
   instale o servo do cotovelo no suporte do cotovelo;
4. Conecte a travessa superior (antebraço) ao horn do cotovelo;
5. Após a montagem, mova o braço manualmente até a vertical (`q≈0`) e confirme que coincide com o
   centro do servo.

## 4.4 Fiação

O robô usa uma placa carreadora de servos (`hardware/s3mini-lsm6ds3/carrier-board/`) que
integra o SuperMini, o LSM6DS3, a alimentação dos servos e as duas saídas de servo; sem a placa
carreadora, faça a fiação ponto a ponto conforme a mesma tabela — as conexões não mudam.

| Dispositivo | SuperMini / placa carreadora | Observações |
|---|---|---|
| SuperMini 5V / GND | U1 `5V` / `GND` (rede `5V` da placa, J1 via F1) | Alimentado por J1 (5 V); USB-C apenas para dados/depuração |
| VIN da IMU | U2 `VIN` ← `3V3` | Alimentação de lógica 3.3 V |
| SDA da IMU | U2 `SDA` ← GP6 | I²C 0x6A, 100 kHz |
| SCL da IMU | U2 `SCL` ← GP7 | I²C 0x6A, 100 kHz |
| CS / SA0 da IMU | `CS` → 3V3, `SA0` → GND | CS em nível alto seleciona I²C; SA0 ao GND dá o endereço 0x6A |
| Servo do ombro | J2: `SIG` ← GP4, `V+` ← `SERVO_V+`, `GND` | PWM de 50 Hz; J2 = ombro |
| Servo do cotovelo | J3: `SIG` ← GP5, `V+` ← `SERVO_V+`, `GND` | PWM de 50 Hz; J3 = cotovelo |
| Alimentação dos servos | J1 `+5V` / `GND` | 5 V / ≥5 A; fusível autorrecuperável F1 de 3 A, C1 de 1000 µF |
| Alimentação externa dos servos (opcional) | J4 `+V`, JP1 na posição 2-3 | Só quando a tensão dos servos for maior que 5 V (JP1 1-2 padrão = 5 V da placa) |
| LED de status (opcional) | GP2 → R1 → D1 → GND | |
| Pads de teste | TP_TX / TP_RX / TP_GND / TP_GP1 / TP_GP3 | Para depuração |

Observações:

- o `3V3` alimenta apenas cargas de lógica (SuperMini + IMU + LED); **o V+ dos servos nunca deve
  ser ligado ao 3V3**; o pino `3V3` do próprio módulo U2 é a saída do LDO e não deve ser
  conectado;
- o J1 aceita apenas 5 V. Para usar tensão mais alta nos servos, feche JP1 em 2-3 e ligue a fonte
  externa em J4 — **nunca ligue alta tensão no J1**, sob pena de queimar o SuperMini;
- confira a ordem dos fios (SIG / V+ / GND) dos conectores dos servos na peça real: inverter
  queima o servo ou a placa; J2 é o ombro e J3 é o cotovelo — não os troque;
- mantenha os fios I²C curtos (<10 cm) e não os faça correr em paralelo por longas distâncias com
  os fios de alimentação dos servos; o módulo já traz pull-ups de 4.7 k;
- na primeira energização, deixe os servos desconectados e use um multímetro para confirmar a
  tensão e a polaridade de V+ em J2/J3; depois teste um servo e, por fim, os dois;
- alimentação durante a depuração: gravação, monitor serial e calibração `c` precisam apenas do
  USB (os servos podem ficar sem alimentação); `t` / `z` / `e` exigem energia no J1. Em operação
  normal, o J1 recebe a fonte de 5 V e o USB transporta apenas dados;
- ordem de fiação: terra e sinais → energize o J1 (5 V) → conecte o USB quando precisar da
  serial; ao desligar, inverta a ordem.

## 4.5 Orientação de montagem da IMU

O módulo LSM6DS3 encaixa no U2 da placa carreadora (soquete 2×6) e sua posição é fixada pela
placa. O firmware habilita `IMU_YAW90` e converte o vetor "para cima" do referencial da IMU para
as coordenadas do corpo:

```c
up_body = (up_imu.y, -up_imu.x, up_imu.z)
```

**Autoverificação na energização** (possível após instalar a IMU e gravar o firmware):

1. com o robô em pé e parado, a telemetria deve mostrar `up ≈ (0, 0, +1)`;
2. deite o topo do robô nas direções +X, −X, −Y e +Y; `up` deve coincidir com a tabela de poses
   deitadas da [página 06, 6.5](./06-debug-and-calibrate.md): `(-1,0,0)`, `(+1,0,0)`,
   `(0,+1,0)`, `(0,-1,0)`;
3. se os sinais das componentes horizontais estiverem invertidos, use `i` / `j` para inverter os
   sinais X / Y da IMU e verifique de novo; se os dois eixos horizontais estiverem trocados
   (módulo girado 90°), a orientação de montagem não corresponde a `IMU_YAW90` — remonte o módulo
   ou altere `IMU_YAW90` e o mapeamento no `config.h` e regrave o firmware.

Visto de baixo para cima, a ordem dos dois servos é **ombro (inferior) → cotovelo (superior)**;
não os troque ao instalar os horns ou fazer a fiação.

Após a energização, confira novamente na [página 06](./06-debug-and-calibrate.md) as leituras de
up em pé e nas quatro poses deitadas.

---

[← Voltar ao índice do tutorial](./index.md)
