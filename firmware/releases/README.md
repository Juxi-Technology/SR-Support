# firmware/releases — 预编译固件（客户直接烧录）

| 文件 | 用途 | 烧录地址 |
|---|---|---|
| `sr_support_b_s3mini_lsm6ds3_factory.bin` | 新硬件主固件（SuperMini + LSM6DS3 + MG90S） | **0x0** |
| `sr_support_b_ptk_factory.bin` | 旧硬件固件（DevKitC-1 + ICM42670P + PTK7452MG，应急保留） | **0x0** |
| `SHA256SUMS` | 文件校验和 | — |

- 新硬件：ESP32-S3 SuperMini（4 MB Flash）+ LSM6DS3（I²C 0x6A）+ 2× MG90S；
- 旧硬件：ESP32-S3-DevKitC-1（8 MB Flash）+ Juxi ICM42670P + 2× PTK7452MG；
  旧教程快照仅本地存档（不随仓库发布）；
- 两个镜像都是合并镜像，已包含 bootloader（0x0）、分区表（0x8000）、boot_app0（0xe000）、
  应用（0x10000），所以只需要在 **0x0** 烧这一个文件，不需要 PlatformIO；
- 装配找中不需要额外固件：主固件内置 `e` 命令（两舵机输出 1520 µs，见教程 03 页 3.4）；
- 中位保存：新固件的 `z` / `o` / `p` 写入 NVS，断电重启保持，`q` 清除；旧固件的 `z`
  只改内存，需写回配置并重烧；
- **整包镜像会覆盖 NVS**：烧到 `0x0` 的连续镜像包含 0x0–应用末尾的全部区域，NVS
  （0x9000，舵机中位 + IMU 零点）会被空白覆盖。升级工厂镜像后需重新 `z` 定零与 `c`
  标定；PlatformIO `-t upload` 只写应用分区，不动 NVS；
- 构建环境：espressif32 8.0.0 / Arduino core 3.3.12；时间：新硬件 2026-12-09
  （实机验证的应用二进制，含 WiFi twin 转发修复与 USB CDC 不阻塞控制环修复），
  旧硬件 2026-11-06。

## 烧录方式

**Windows（图形界面）**

1. 从乐鑫官方 "Other Tools" 页下载 Flash Download Tool：
   <https://www.espressif.com/zh-hans/support/download/other-tools>
2. 打开工具选 **ESP32-S3**；在地址 `0x0` 处加载对应的 factory bin；
   选择串口，点击 **START**。

**Windows / Linux / macOS（命令行，推荐）**

```bash
pip install esptool
python -m esptool --chip esp32s3 -p COM27 -b 460800 write_flash 0x0 sr_support_b_s3mini_lsm6ds3_factory.bin
```

Linux/macOS 把 `COM27` 换成 `/dev/ttyACM0` 或 `/dev/tty.usbmodem*`。
国内网络装不上时可用镜像：`pip install esptool -i https://pypi.tuna.tsinghua.edu.cn/simple`。

进入下载模式：按住 **BOOT**，点按一下 **RST**，松开 **BOOT**；烧录完成后按 RST 启动。

## 校验

```bash
sha256sum -c SHA256SUMS
```

## 版本与再生成

- 新硬件：构建 `firmware/sr_support_b_s3mini_lsm6ds3`，再用 esptool `merge-bin` 按
  `0x0 bootloader / 0x8000 partitions / 0xe000 boot_app0 / 0x10000 firmware` 合并；
- 旧硬件：构建 `firmware/sr_support_b_ptk`，按同样的偏移合并；
- 推送 `v*` 标签时，GitHub Actions（`.github/workflows/firmware-release.yml`）目前仍只
  构建旧硬件镜像；新硬件镜像在本地构建后放入本目录并提交（不随 tag 自动构建）。
- 许可：固件基于 MIT/Apache-2.0，见根目录 `LICENSE` 与 `third_party/juxi-2dof/`。
