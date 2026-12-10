# Firmware / 固件项目

本目录只放固件工程；教程在 [`../tutorial`](../tutorial)，工具在 [`../tools`](../tools)，
训练在 [`../training`](../training)。

| 项目 | 用途 | 状态 |
|---|---|---|
| [`releases/`](releases/) | **预编译固件（客户直接烧录）**：主固件 + `SHA256SUMS` | 发布产物 |
| [`sr_support_b_s3mini_lsm6ds3/`](sr_support_b_s3mini_lsm6ds3/) | **当前主固件**：ESP32-S3 SuperMini + LSM6DS3 + 2× MG90S；参考序列执行器、四方向自扶正、WiFi 状态页/配网/MuJoCo 镜像、方向键零点校准（NVS 保存） | **已实机验证（四方向通过，2026-12-07）** |
| [`i2c_scanner/`](i2c_scanner/) | IMU 地址/接线诊断（GPIO6/7；LSM6DS3 在 0x6A） | 诊断工具 |

> 旧 `sr_support_2dof`（8 路骨架）与 `reference_*` 示例已随 2026-11 瘦身移除。
> 许可：B 线固件基于 Juxi-Technology/2dof-selfrighting-robot（MIT/Apache-2.0），
> 见 [`../third_party/juxi-2dof/`](../third_party/juxi-2dof/)。
