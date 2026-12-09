# Firmware / 固件项目

本目录只放固件工程；教程在 [`../tutorial`](../tutorial)，工具在 [`../tools`](../tools)，
训练在 [`../training`](../training)。

| 项目 | 用途 | 状态 |
|---|---|---|
| [`releases/`](releases/) | **预编译固件（客户直接烧录）**：新/旧硬件主固件 + `SHA256SUMS` | 发布产物 |
| [`sr_support_b_s3mini_lsm6ds3/`](sr_support_b_s3mini_lsm6ds3/) | **当前主固件**：ESP32-S3 SuperMini + LSM6DS3 + 2× MG90S；参考序列执行器、四方向自扶正、WiFi 状态页/配网/MuJoCo 镜像、方向键零点校准（NVS 保存） | **已实机验证（四方向通过，2026-12-07）** |
| [`sr_support_b_ptk/`](sr_support_b_ptk/) | 旧硬件固件：DevKitC-1 + Juxi ICM42670P + PTK7452MG；应急维护保留，不要改动 | 旧硬件（已冻结） |
| [`i2c_scanner/`](i2c_scanner/) | IMU 地址/接线诊断（GPIO6/7；新硬件 LSM6DS3 在 0x6A） | 诊断工具 |
| [`servo_center_ptk/`](servo_center_ptk/) | 旧装配找中辅助（已被主固件 `e` 命令覆盖，保留参考） | 参考 |
| [`servo_test_ptk/`](servo_test_ptk/) | PTK 舵机单路测试（旧硬件） | 辅助工具 |
| [`imu_module_i2c_test/`](imu_module_i2c_test/) | Juxi IMU I²C 读取测试（旧硬件） | 参考 |

> 旧 `sr_support_2dof`（8 路骨架）与 `reference_*` 示例已随 2026-11 瘦身移除。
> 许可：B 线固件基于 Juxi-Technology/2dof-selfrighting-robot（MIT/Apache-2.0），
> 见 [`../third_party/juxi-2dof/`](../third_party/juxi-2dof/)。
