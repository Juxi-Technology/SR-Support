# S3 Mini + LSM6DS3 新硬件配置（备选方案）

> **状态：规划/验证中，未替换现产配置。** 现有 DevKitC-1 + ICM42670P 配置继续使用：
> `hardware/v1`（3D/MuJoCo 模型）、`firmware/sr_support_b_ptk`（固件）、`tutorial/`（教程）
> 全部保持不变，本目录只记录下一版电控选型方案，供打样与验证使用。

## 1. 组成与变更

| 部件 | 现配置（继续使用） | 新配置（本目录） |
|---|---|---|
| 主控 | ESP32-S3-DevKitC-1 | **ESP32-S3 SuperMini**（图一上半，边缘半孔焊盘贴片） |
| IMU | Juxi ICM42670P（I2C `0x23`） | **LSM6DS3 6 轴模块**（图二） |
| 舵机 | PTK7452MG ×2 | 不变（暂继续用 PTK） |
| 舵机电源 | 5 V / ≥5 A，一分二共地 | 不变 |
| 固件 | `firmware/sr_support_b_ptk` | 需新增 LSM6DS3 驱动分支（见 §5），不改现固件 |

3D 打印件与 MuJoCo 模型不含电控板外形，`hardware/v1` 不受影响。
（图一下半是另一款焊盘版模组，本项目不使用，仅作对照。）

## 2. 主控：外圈半孔焊盘引脚

SuperMini 以边缘半孔焊盘贴片（SMT）焊到载板上，**只有外圈引脚可用**；内侧焊盘
（`B+`/`B-` 电池焊盘、`BOOST` 跳线等）贴片后按不可用处理。

| 边 | 可用引脚（自上而下） |
|---|---|
| 左 | `TX`（UART0）、`RX`（UART0）、`GP1`、`GP2`、`GP3`、`GP4`、`GP5`、`GP6`、`GP7` |
| 右 | `5V`、`GND`、`3V3(OUT)`、`GP13`、`GP12`、`GP11`、`GP10`、`GP9`、`GP8` |

要点：

- **GP48 被板载 WS2818 RGB 灯占用**，不要挪用；
- `3V3` 为板载 LDO 输出，只供逻辑，**舵机绝不能从 5V/3V3 取电**；
- `USB-C`、`BOOT`、`RESET` 都在板上：贴片后载板需开孔留出，烧录/串口控制台仍走 USB-C；
- `BOOST` 跳线在内侧（短接后电池充电电流 100→300 mA，仅电池 >500 mAh 时短接）：
  不用电池可忽略；用电池时在贴片前决定是否短接；
- `TX`/`RX` 为 UART0（GP43/44）备用串口。

## 3. 引脚分配

刻意选用与现固件 `config.h` 相同的 GPIO——两条排针全都引出，**换板不用改引脚定义，
只改接线**：

| 功能 | 新配置（SuperMini） | 现配置（DevKitC-1） |
|---|---|---|
| I2C SDA | `GP6` | GPIO6 |
| I2C SCL | `GP7` | GPIO7 |
| 肩舵机 PWM | `GP4` | GPIO4 |
| 肘舵机 PWM | `GP5` | GPIO5 |
| 状态灯 | `GP2`（可接载板指示灯，不接也可） | GPIO2 |

机器可读版本见 [pins.json](pins.json)。

## 4. 接线表

### IMU（LSM6DS3 模块）

| SuperMini 边缘焊盘 | LSM6DS3 模块 | 说明 |
|---|---|---|
| `3V3(OUT)` | VIN | 模块带 LDO，VIN 支持 3.3–5 V；**不要**接模块的 3V3 脚（该脚为稳压输出） |
| `GND` | GND | 共地（与舵机电源同一地） |
| `GP6` | SDA | 模块板上自带 4.7 k 上拉，无需外加 |
| `GP7` | SCL | 同上 |
| `GND` | SA0 | 地址固定 `0x6A`（SA0 接 3V3 则为 `0x6B`） |
| `3V3(OUT)` | CS | 接高确定 I2C 模式（模块自带下拉/上拉时也按此接，无副作用）。外圈只有一个 3V3 焊盘时，可在模块端把 CS 短接到 `VIN`（同一 3.3 V 网络） |
| — | INT1、INT2、OCS、SCX、SDX | 悬空（中断与辅助传感器接口，本项目不用） |

### 舵机（PTK7452MG，不变）

| 舵机 | 信号线接 | 电源 |
|---|---|---|
| 肩 | `GP4` | 5 V / ≥5 A 舵机轨 + GND |
| 肘 | `GP5` | 同上 |

信号为 3.3 V PWM（50 Hz），与现配置相同；5 V 电源经一分二同时供 SuperMini `5V` 焊盘
与舵机轨，全部共地。与现配置一致：电池供电时尽量不同时接 USB-C 长时间运行。

### 烧录/串口

- SuperMini 板载 USB-C（ESP32-S3 原生 USB），贴片后载板开孔即可直接烧录与看串口；
- 固件分支 `firmware/sr_support_b_s3mini_lsm6ds3/` 已按 **4 MB Flash** 构建
  （`board_upload.flash_size = 4MB` + `huge_app.csv` 分区），控制台输出走 **USB-C**
  （`ARDUINO_USB_CDC_ON_BOOT=1`），一根线即可看遥测/发命令；
- `TX`/`RX`（UART0）留作备用，可接外部 USB-UART 或测试点。

## 5. IMU 驱动差异（固件另起分支，不改现工程）

| 项 | ICM42670P（现） | LSM6DS3（新） |
|---|---|---|
| I2C 地址 | `0x23` | `0x6A`（SA0=0）/ `0x6B`（SA0=1） |
| WHO_AM_I | 寄存器 `0x75` | 寄存器 `0x0F`（LSM6DS3 读 `0x69`；LSM6DS3TR-C / LSM6DSL 读 `0x6A`；LSM6DSO 读 `0x6C`，以实测为准） |
| 关键配置 | ODR/FSR 寄存器组 | CTRL1_XL（ODR/±g）、CTRL2_G（ODR/±dps）、CTRL3_C（BDU/IF_INC） |

适配要点：

1. 新增 `lsm6ds3` 驱动（WHO_AM_I 校验 + ODR/量程配置，建议先取 104–208 Hz、±4 g、±500 dps），
   对外接口与现驱动一致（四元数 / up 向量 / 角速度 / 加速度），上层 Mahony 滤波、跌倒门、
   执行器逻辑不改；
2. I2C 与舵机引脚与现固件相同（`GP6`/`GP7`、`GP4`/`GP5`），引脚宏不用改；
3. 模块轴向与 ICM42670P 不同，装机后需重新确认轴映射与安装偏转（等价于现 `IMU_YAW90`），
   用直立 `up≈(0,0,1)` 与四躺姿符号逐项核对（对照教程 06 页）；
4. `c` 标定（陀螺/加速度计零点写 NVS）流程沿用，量程变化后阈值需复核。

## 6. 打样验证清单

- [ ] 载板打样：`5V`/`GND` 焊盘供电、USB-C 开孔、BOOT/RESET 可操作；
- [ ] I2C 扫描到 `0x6A`，读 WHO_AM_I 与批次核对；
- [ ] 直立静置 `up≈(0,0,1)`，up 条满格、无漂移；
- [ ] 四种躺姿 up 符号与现机一致（`roll_pos/neg`、`pitch_pos/neg`）；
- [ ] `c` 标定通过（加速度模长在 9.8±1.5 m/s² 内）；
- [ ] 两舵机中位/行程与原机一致，四方向扶正逐项复测；
- [ ] 连续供电 30 min，模组与 IMU 温升正常，舵机轨电压 ≥4.8 V。

## 7. 参考图（供应商引脚图，仅作选型参考）

![图一 ESP32-S3 SuperMini 引脚图（上半为本项目所用板型）](images/01-esp32s3-supermini-pinout.jpg)

![图一放大本板：外圈半孔焊盘引脚](images/03-supermini-closeup.webp)

![图二 LSM6DS3 模块引脚图](images/02-lsm6ds3-module.jpg)

---

来源与许可：引脚图来自模块供应商资料；本目录文档随仓库 LICENSE。
