# Redmi 6A (cactus) Ubuntu Touch Print3D

面向 **Xiaomi Redmi 6A (`cactus` / MT6765 / ARM64)** 的 Ubuntu Touch 20.04 + 原生未修改 Klipper 全家桶专用 3D 打印控制终端开源项目（**Milestone v2.2**）。  
全部存储与内存优化严格按 **16G+2G** 基线约束（首次开机 `/userdata` 仅占 `2.2 GiB`、可用内存充裕，完整兼容 16G+2G 与 32G+3G 版本）。

## 核心特性（Milestone v2.2）

- **原生 Klipper 全家桶零源码修改**：完整内置最新未修改上游 Klipper（`v0.14.0-18`）、Moonraker（`v0.11.0-28`）、Fluidd（`v1.39.0`）、KlipperScreen（`v0.4.8-63`）、Crowsnest（`v5.0.12-3`）与 KIAUH（`v6.3.2`），完全兼容原版 KIAUH 安装、升级、卸载与重装。
- **Python 3.11 路径 3B 提速**：系统 `/usr/bin/python3` 保持 `3.8.10`（保障 Ubuntu Touch 20.04 底座稳定），物理 `system` 新增 `/usr/local/bin/virtualenv` 智能路由，自动将 `klippy-env` 与 `moonraker-env` 绑定至内置 CPython `3.11.18`（启用 `msgspec` / `uvloop`，Klipper Webhooks 实测提速 `6.79×`），`.KlipperScreen-env` 保持 `3.8.10` 避开 `libmpv` ABI 冲突。
- **内核 `boot_v4.img`（I/O 提速 + KPOC V4 关机插电自动开机）**：
  - `/userdata` 挂载升级为 `noatime,data=ordered,commit=15`（替代老旧 `data=journal`，顺序写提升 `+34.3%`）；
  - 集成内核 **KPOC V4** 补丁：**彻底解决 v2.1 关机插 USB 5V 无限重启限制**，现支持关机插 USB 5V 自动开机进入系统，且保持物理 `system` 块级只读。
- **双模供电策略（默认 `battery` / 无电池 `dc42v` 免重启热切）**：
  - 带原装锂电池用户保持默认 `battery` 模式：支持正常充放电、真实电量百分比显示与正向充电电流遥测；
  - 拆电池改 24V→4.2V 降压直供用户执行 `sudo print3d-power-mode dc42v`：外接 5V 防倒灌且锁定 `UI_SOC=100` 防止电量归零误关机。
- **全系打印机主板即插即用**：
  - 原生 USB CDC-ACM（`/dev/ttyACM*`）：STM32、RP2040、LPC1768/1769、Duet 等；
  - USB 转串口（`/dev/ttyUSB*`）：`usbserial`、`ch341`（CH340/CH341）、`cp210x`（CP2102/CP2104）、`ftdi_sio`（FT232）、`pl2303`（PL2303），按需自动加载并规范为 `root:dialout 0660`。
- **显示交互、性能与安全全面加固**：
  - 解禁 `urfkill` 修复 Wi-Fi 开关重连、恢复 `sensorfwd` 自动横竖屏、恢复 `lomiri-url-dispatcher` 状态栏“Wi-Fi 设置...”直达；
  - KlipperScreen 启用 `GDK_RENDERING=image` 与首帧/首转同步重绘加固（菜单滚动最坏帧耗时 `656.5 → 35.6 ms`，消除冷启顶部红条）；
  - ZRAM `[zstd]` `1.5 GiB`、`print3d-perf-tune`（`schedplus 1218 ↔ 2001 MHz` 1 µs 瞬时升频、`musb-hdrc` IRQ 242 绑核、关闭 `bootprof`）、Moonraker 真实 SoC 温度映射、按需 OTG U 盘管理（`sudo print3d-udisk {on|off|status}`）；
  - 双端口 `sshd`（Wi-Fi `22` / USB RNDIS `8022`）仅允许 `Print3D` 登录（关闭 `phablet` 与 `root` SSH），默认启用内核 4.9 兼容 `ufw` 防火墙。
- **修复版配套 TWRP（`aio_compat=1`）**：提供 `twrp-3.7.0_9-0-cactus-aio-fix-v1.img`，根治 MT6765 原版 TWRP 下 USB ADB 大文件传输掉线问题。

## 快速开始（TWRP 3.7.0_9-0 单包刷入）

1. 前往本仓库 **Releases** 下载 `UbuntuTouch-Redmi6A-Print3D-TWRP-v2.2.zip`、`twrp-3.7.0_9-0-cactus-aio-fix-v1.img`（强烈推荐）与 `SHA256SUMS.txt` 并校验 SHA256。
2. （推荐）解锁 Bootloader 后在 `fastboot` 下刷入修复版 TWRP：`fastboot flash recovery twrp-3.7.0_9-0-cactus-aio-fix-v1.img`。
3. 将 `UbuntuTouch-Redmi6A-Print3D-TWRP-v2.2.zip` 拷入手机 `/sdcard` 或 MicroSD 卡，进入 **TWRP → Install** 刷入，待输出 `INSTALLATION COMPLETED & VERIFIED PASSED` 后重启。
   > **分区安全红线**：切勿手动格式化或擦除 `devinfo`、`seccfg`、`vbmeta`、`nvram`/`nvdata`/`persist` 等基带与引导校验分区（Redmi 6A 上 `mmcblk0p37` 为 `devinfo`，误格式化将导致 BL 回锁）。
4. 重启进入 Ubuntu Touch 后，下拉顶部状态栏点击 **Wi-Fi 设置...** 连接 2.4GHz Wi-Fi（未连 Wi-Fi 时亦可通过 USB RNDIS `10.15.19.82:8022` 登录；Wi-Fi SSH 端口为 `22`；默认账户 `Print3D`，初始密码 `123456`，**请首次登录后立即执行 `passwd` 修改密码**）。
5. 打开 Fluidd 网页（`http://<手机IP>/`）或通过 SSH 上传您的 `printer.cfg` 至 `/home/Print3D/printer_data/config/`，执行 `FIRMWARE_RESTART` 即可连接 MCU 开始打印。
6. **无电池 24V→4.2V 降压直供用户**：请执行 `sudo print3d-power-mode dc42v`；使用锂电池保持默认 `battery` 即可。

## 已知限制

- 从 OTG Host 切回 USB 直连电脑时，若首次 RNDIS 握手偶发超时，重新插拔一次 USB 线即可恢复（MTK `musb-hdrc` 硬件特性）。
- `cp210x` 与 `ftdi_sio` 因缺少实体芯片仅完成 `modprobe`/modalias 验证；目前为单机空白格式化实刷及真实 STM32F407 MCU 全功能验证（尚未在第二台物理主机交叉实刷）。

## 仓库结构

- `docs/`：系统架构、版本演进记录与 Milestone v2.1 / v2.2 验收报告
- `system-overlay/`：物理 `system` 分区固化配置与守卫源码
- `installer/`：TWRP 3.7.0_9-0 `update-binary` 与刷机包构建脚本
- `kernel-modules/`：USB 转串口内核模块编译说明与 SHA256 清单
- `releases/v2.2/`：v2.2 发行元数据、使用说明、Release Notes 与校验清单（历史 `v2.1` 保留于 `releases/v2.1/`）

## 开源协议

本项目基于 **GNU General Public License v3.0 (GPL-3.0-or-later)** 开源。

---

## English Instructions

An open-source Ubuntu Touch 20.04 + unmodified upstream Klipper suite 3D printer control terminal OS tailored for the **Xiaomi Redmi 6A (`cactus` / MT6765 / ARM64)** (**Milestone v2.2**).  
All storage and RAM optimizations strictly target the **16G+2G** hardware baseline (`2.2 GiB` `/userdata` footprint on first boot; fully compatible with both 16G+2G and 32G+3G variants).

## Key Features (Milestone v2.2)

- **Zero-Modification Native Klipper Suite:** Bundles unmodified upstream Klipper (`v0.14.0-18`), Moonraker (`v0.11.0-28`), Fluidd (`v1.39.0`), KlipperScreen (`v0.4.8-63`), Crowsnest (`v5.0.12-3`), and KIAUH (`v6.3.2`) with full standard KIAUH lifecycle compatibility.
- **Python 3.11 Path 3B Acceleration:** Keeps `/usr/bin/python3` at `3.8.10` for Ubuntu Touch 20.04 base stability, while `/usr/local/bin/virtualenv` automatically routes `klippy-env` and `moonraker-env` to bundled CPython `3.11.18` (`msgspec` / `uvloop` enabled; `6.79×` faster Klipper Webhooks JSON), keeping `.KlipperScreen-env` on `3.8.10` to avoid `libmpv` ABI conflicts.
- **Kernel `boot_v4.img` (Storage I/O + KPOC V4 Auto-Boot):**
  - Switches `/userdata` mount options to `noatime,data=ordered,commit=15` (`+34.3%` sequential write speedup over `data=journal`).
  - Integrates **KPOC V4** kernel intercept: **resolves the v2.1 powered-off 5V USB boot-loop limitation**, automatically booting cleanly into Ubuntu Touch when 5V USB is connected while keeping physical `system` strictly read-only.
- **Dual Power Mode (`battery` default / `dc42v` battery-removed hot-switch):**
  - Default `battery` mode supports normal Li-ion charging/discharging with real battery percentage and positive charging current telemetry.
  - Battery-removed 24V→4.2V buck-converter builds can run `sudo print3d-power-mode dc42v` to prevent VBUS backfeed and lock `UI_SOC=100` against false low-battery shutdowns.
- **Plug-and-Play Printer Mainboards:** Native USB CDC-ACM (`/dev/ttyACM*`) plus on-demand `usbserial`, `ch341`, `cp210x`, `ftdi_sio`, and `pl2303` (`/dev/ttyUSB*`), all standardized to `root:dialout 0660`.
- **UI, Performance & Security Hardening:** Restored `urfkill` Wi-Fi toggle, `sensorfwd` auto-rotation, and `lomiri-url-dispatcher` status-bar Wi-Fi settings; `GDK_RENDERING=image` + first-frame/first-rotation sync guard for smooth KlipperScreen scrolling (`f_max 656.5 → 35.6 ms`); ZRAM `[zstd]` `1.5 GiB`; `print3d-perf-tune` (`schedplus 1218 ↔ 2001 MHz`, `musb-hdrc` IRQ 242 affinity); on-demand USB storage (`sudo print3d-udisk {on|off|status}`); SSH restricted to `Print3D` (`phablet`/`root` disabled) on ports `22` and `8022` with `ufw` active.
- **Upgraded TWRP (`aio_compat=1`):** Includes `twrp-3.7.0_9-0-cactus-aio-fix-v1.img`, fixing MT6765 USB ADB drops during large-file transfers.

## Quick Start (Flash via TWRP 3.7.0_9-0)

1. Download `UbuntuTouch-Redmi6A-Print3D-TWRP-v2.2.zip`, `twrp-3.7.0_9-0-cactus-aio-fix-v1.img` (recommended), and `SHA256SUMS.txt` from **Releases**, and verify SHA256 checksums.
2. (Recommended) Flash the upgraded TWRP via fastboot: `fastboot flash recovery twrp-3.7.0_9-0-cactus-aio-fix-v1.img`.
3. Copy the ZIP to `/sdcard` or a MicroSD card, flash via **TWRP → Install**, confirm `INSTALLATION COMPLETED & VERIFIED PASSED`, and reboot.
   > **Partition Safety Warning:** NEVER manually format or wipe `devinfo`, `seccfg`, `vbmeta`, or calibration partitions (`mmcblk0p37` on Redmi 6A is `devinfo` — formatting it relocks the bootloader).
4. Pull down the status bar → **Wi-Fi Settings...** to join your 2.4GHz Wi-Fi (or connect via USB RNDIS `10.15.19.82:8022`; Wi-Fi SSH port `22`; default account `Print3D`, default password `123456` — **change immediately with `passwd`**).
5. Upload your `printer.cfg` to `/home/Print3D/printer_data/config/` via Fluidd (`http://<device-ip>/`) or SSH and run `FIRMWARE_RESTART`.
6. For battery-removed 24V→4.2V DC power builds, run `sudo print3d-power-mode dc42v`.

## Known Limitations

- Switching back from OTG Host mode to direct PC USB may occasionally time out the first RNDIS handshake; replug the USB cable once to recover (MTK `musb-hdrc` quirk).
- `cp210x` and `ftdi_sio` are verified via `modprobe`/modalias only (no physical chips tested); verified via blank-format clean flash and full STM32F407 MCU functional testing on a single physical Redmi 6A unit.

## Repository Structure

- `docs/`: System architecture, changelog, and Milestone v2.1 / v2.2 reports
- `system-overlay/`: Physical `system` partition configs and platform guards
- `installer/`: TWRP 3.7.0_9-0 `update-binary` and build scripts
- `kernel-modules/`: USB-to-serial kernel module build notes and SHA256 manifest
- `releases/v2.2/`: Release metadata, guide, release notes, and SHA256 checksums (`releases/v2.1/` kept for archive)

## Open Source License

Licensed under **GNU General Public License v3.0 (GPL-3.0-or-later)**.
