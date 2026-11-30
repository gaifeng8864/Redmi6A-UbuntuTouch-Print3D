# Redmi 6A / Ubuntu Touch / Print3D Milestone v2.1 里程碑封版报告

> **发布日期**：2026-11-29  
> **发行包**：见仓库 Releases（`v2.1`）  
> **清单与校验**：[MANIFEST.json](../releases/v2.1/MANIFEST.json)、[SHA256SUMS.txt](../releases/v2.1/SHA256SUMS.txt)、[README.md](../README.md)

---

## 1. v2.1 增量更新内容（基于已验收的 v2.0）

1. **新增 5 个主流 USB 转串口内核驱动模块**（`4.9.200-Checkmate♛+` 同源隔离编译，精确匹配 `vermagic`）：
   - `usbserial.ko`（`788,712` B，SHA256 `b83cdc7923efdcc1124df6f3566899ea0da12cee4566d59d65810c751d88af31`）
   - `ch341.ko`（`300,136` B，SHA256 `c883e353d8530d7626344b8da33b28f24dfac23cf666d8b4507ce14d7433808f`）
   - `cp210x.ko`（`380,032` B，SHA256 `29203e1e5c0d987cc70c742a8c1c78c1dfdb97fc17a58633e637972a1235944c`）
   - `ftdi_sio.ko`（`556,048` B，SHA256 `b9e46bb1e0e98a7359097ae78220b9cefb0b09e2175ec88ba3b43595c63cf76c`）
   - `pl2303.ko`（`346,376` B，SHA256 `f20a2976b1ad0f3b737076dc4f88e8617ac7194420a5452f48efd8acd545b77a`）
2. **原生按需自动加载与权限规范**：
   - 更新物理 `system`（`mmcblk0p36`）`/usr/lib/modules/4.9.200-Checkmate♛+/modules.*` 索引，接入原生 `80-drivers.rules` 实现插上即自动加载；
   - 更新 `/usr/lib/udev/rules.d/99-print3d-mcu-serial.rules`，将 `ttyACM[0-9]*` 与 `ttyUSB[0-9]*` 统一规范为 `root:dialout 0660`。

---

## 2. 产物规格与校验（摘自 MANIFEST.json）

| 负载组件 | 打包路径 | 原始大小 (B) | 压缩后大小 (B) | SHA256 |
| --- | --- | ---: | ---: | --- |
| `boot` (`mmcblk0p28`) | `images/boot.img` | `67,108,864` | `67,108,864` | `c12475ee73492fb5144614151711c0f750c223ddd9ca70b3693695e4c192eb2d` |
| `vendor` (`mmcblk0p35`) | `images/vendor.img.gz` | `805,306,368` | `138,378,613` | gz `4d3ed93c5f308663c5374eeb1c6b5f3d08a9ee99efdeeb862a66e5e2a9393fe5` / raw `5489b3fb209514e4f95572f490a105174615a922f47c569e146194ed1005fd56` |
| `system` (`mmcblk0p36`) | `images/system.img.gz` | `2,684,354,560` | `878,492,990` | gz `2f1f842497db6473105d13da1ddf458f7bc6041018fe778783c34495063f75a6` / raw `2a29acb19eaec1136123e99079d079d9eb931b7a9d486925c9b71149d3e017c4` |
| `userdata`（脱敏静态打包） | `payload/userdata.tar.gz` | `41,035` 成员 | `572,798,392` | `41cf2be6e27df4cb9b548a513adeb0b236ea02cb2388b241aaede9a6a68834fd` |
| 整包 ZIP | `UbuntuTouch-Redmi6A-Print3D-TWRP-v2.1.zip` | — | `1,607,655,214` | `69cae7b5b2fd3d96a0782d1a4313ececf1ed9d359b5f3d5db4b0178ca25fc49d` |

---

## 3. 诚实验收边界与已知限制

- **已实机/本地完成验证**：
  - **硬件实测**：STM32F407（`cdc_acm` `/dev/ttyACM*`）、**CH340 刷机小板**（`ch341` `/dev/ttyUSB*`）与 **PL2303 刷机小板**（`pl2303` `/dev/ttyUSB*`）在同一个 USB 扩展坞上三路并发识别、`by-id`/`by-path` 符号链接及非 root `Print3D` 115200 波特率读写均实机通过。
  - **驱动/索引实测**：`cp210x` 与 `ftdi_sio` 已通过 `vermagic` 校验、`insmod`/`modprobe` 及 USB modalias 自动解析验证（无对应实体硬件，未插实体 CP210x/FT232 设备）。
  - **v2.1 最终包原封不动实刷全栈验收（2026-11-29 21:10）**：TWRP 3.7.0_9-0 完整刷入未再改动的 `UbuntuTouch-Redmi6A-Print3D-TWRP-v2.1.zip` 后冷开机：自动按需加载 `ch341`、`pl2303`、`usbserial`，三路并发识别 `/dev/ttyACM0`、`/dev/ttyUSB0`、`/dev/ttyUSB1` 且全为 `root:dialout 0660`，115200 读写通过；`print3d-overlay-root-rw check` 通过、`whiteout` 生效、旧授权公钥清空且主机密钥自动重生成、状态栏 Wi-Fi 设置直达、10 项常驻服务全 `active`、`SYS_FAILED=0`、`USER_FAILED=0`、Fluidd `200 OK`、5 仓库 `dirty=0`、`MemAvailable=1043 MiB`、`zram0` 已用 `0 KiB`、`/userdata` 可用 `7.5 GiB`。
- **未执行项目**：`cp210x`/`ftdi_sio` 无实体芯片测试；尚未在第二台不同物理 Redmi 6A 主机上交叉实刷。
- **已知限制**：`charger.target` 为原版配置，**关机状态下请勿插接电脑或 5V 充电器**；从 OTG Host 切回 USB 直连电脑时若首次 RNDIS 连接偶发超时，重新插拔一次 USB 线即可恢复。
