## Xiaomi Redmi 6A (cactus) Ubuntu Touch + 原生 Klipper 全家桶 — Milestone v2.2

### 中文说明

#### 1. v2.2 核心升级（相比 v2.1）
- **内核 `boot_v4.img`（I/O 提速 + KPOC V4 关机插电自动开机）**：`/userdata` 升级为 `noatime,data=ordered,commit=15`（顺序写 `+34.3%`）；集成 KPOC V4 拦截，**彻底解决 v2.1 关机插 5V USB 无限重启的限制**，现在关机插 USB 即可自动正常开机。
- **Python 3.11 路径 3B**：`/usr/bin/python3` 与 `.KlipperScreen-env` 守 `3.8.10` 保稳定，物理 `system` `/usr/local/bin/virtualenv` 自动将 `klippy-env`/`moonraker-env` 路由至内置 CPython `3.11.18`（启用 `msgspec`/`uvloop`，Klipper Webhooks 实测提速 `6.79×`，原生兼容未修改 KIAUH）。
- **双模供电策略（默认 `battery` / 无电池 `dc42v` 免重启热切）**：带原装锂电池正常充放电并显示真实电量百分比与正向电流；拆电池改 24V→4.2V 降压直供执行 `sudo print3d-power-mode dc42v` 即可防倒灌并锁定 `UI_SOC=100` 防误关机。
- **UI、性能与安全全面加固**：修复 Wi-Fi 开关（`urfkill`）、自动横竖屏（`sensorfwd`）、状态栏 Wi-Fi 设置直达（`lomiri-url-dispatcher`）；KlipperScreen 启用 `GDK_RENDERING=image` + 首帧/首转同步重绘加固（滚动卡顿 `656.5 → 35.6 ms`，消除顶部红条）；ZRAM `[zstd]` `1.5 GiB`、`print3d-perf-tune`（`schedplus 1218 ↔ 2001 MHz`、`musb-hdrc` IRQ 242 绑核）、Moonraker 真实 SoC 温度、按需 OTG U 盘（`sudo print3d-udisk on/off`）、`ufw` 防火墙，且双端口 SSH 仅允许 `Print3D` 登录（关闭 `phablet`/`root` SSH）。
- **Klipper 全家桶同步至最新上游且零修改**：`klipper v0.14.0-18`、`moonraker v0.11.0-28`、`fluidd v1.39.0`、`KlipperScreen v0.4.8-63`、`crowsnest v5.0.12-3`、`kiauh v6.3.2`（全部 `dirty=0`）。按 `16G+2G` 基线优化（首启 `/userdata` 仅占 `2.2 GiB`），兼容 `16G+2G` 与 `32G+3G`。

#### 2. 附件清单与 SHA256 校验
- **一体化 TWRP 刷机包**：`UbuntuTouch-Redmi6A-Print3D-TWRP-v2.2.zip`（`1,670,451,736` 字节，标准 32 位 ZIP）
  - SHA256：`197b0d6fb2605435913ac344dc95f4572e0644de23ecd4064c03049291f6cb18`
- **推荐配套 TWRP 镜像（`aio_compat=1` 修复版，根治 ADB 大文件传输掉线）**：`twrp-3.7.0_9-0-cactus-aio-fix-v1.img`（`28,817,408` 字节）
  - SHA256：`f54d1043f3a4017091326ceaada3f09e64d0b8a44fb85b6e617246151741af0e`
  - 刷入命令：`fastboot flash recovery twrp-3.7.0_9-0-cactus-aio-fix-v1.img`

#### 3. 刷机与快速上手
1. 下载上述文件与 `SHA256SUMS.txt` 并核对 SHA256。
2. 拷入手机 `/sdcard` 或 MicroSD 卡，进入 TWRP → **Install** 刷入，确认 `INSTALLATION COMPLETED & VERIFIED PASSED` 后重启。（**切勿手动格式化 `devinfo`/`seccfg`/`vbmeta`/基带校准分区**）
3. 下拉状态栏点击 **Wi-Fi 设置...** 连接 2.4GHz Wi-Fi（未连 Wi-Fi 时可通过 USB RNDIS `10.15.19.82:8022` 登录；Wi-Fi SSH 端口 `22`；默认账户 `Print3D`，初始密码 `123456`，**请首次登录后立即运行 `passwd` 修改密码**）。
4. 通过 Fluidd 网页或 SSH 上传 `printer.cfg` 至 `/home/Print3D/printer_data/config/` 并执行 `FIRMWARE_RESTART`。无电池 24V→4.2V 供电请执行 `sudo print3d-power-mode dc42v`。

#### 4. 验证范围
- 已在本机完成空白分区格式化实刷、首次冷启全栈审计、深度开源脱敏复扫以及真实 STM32F407（Monster8 V2.0）MCU 全功能实测（USB OTG 通信、5 路 TMC2209 UART、4 路温度、三轴归零、舵机、风扇、加热温控、冷挤出保护与探针断言）；`cp210x`/`ftdi_sio` 仅完成内核模块验证；尚未在第二台不同物理主机交叉实刷。

---

### English Summary

#### 1. What's New in v2.2 (vs v2.1)
- **Kernel `boot_v4.img` (Storage I/O + KPOC V4 Auto-Boot):** Switches `/userdata` to `noatime,data=ordered,commit=15` (`+34.3%` sequential write speed) and integrates KPOC V4, **eliminating the v2.1 powered-off 5V USB boot loop** — plugging in 5V USB while powered off now boots cleanly into Ubuntu Touch.
- **Python 3.11 Path 3B:** Keeps `/usr/bin/python3` and `.KlipperScreen-env` on `3.8.10` for OS/libmpv stability while `/usr/local/bin/virtualenv` automatically routes `klippy-env` and `moonraker-env` to bundled CPython `3.11.18` (`msgspec`/`uvloop`; `6.79×` faster Klipper Webhooks JSON; 100% compatible with unmodified KIAUH).
- **Dual Power Mode (`battery` default / `dc42v` hot-switch):** Default `battery` mode restores real battery percentage and positive USB charging telemetry; battery-removed 24V→4.2V builds can switch with `sudo print3d-power-mode dc42v`.
- **UI, Performance & Security Hardening:** Restored `urfkill` Wi-Fi toggle, `sensorfwd` auto-rotation, and `lomiri-url-dispatcher` status-bar Wi-Fi settings; `GDK_RENDERING=image` + first-frame/first-rotation sync guard for smooth KlipperScreen scrolling (`f_max 656.5 → 35.6 ms`); ZRAM `[zstd]` `1.5 GiB`, `print3d-perf-tune`, on-demand USB storage (`sudo print3d-udisk on/off`), `ufw` firewall, and SSH restricted to `Print3D` (`phablet`/`root` SSH disabled).
- **Updated Unmodified Klipper Suite:** `klipper v0.14.0-18`, `moonraker v0.11.0-28`, `fluidd v1.39.0`, `KlipperScreen v0.4.8-63`, `crowsnest v5.0.12-3`, `kiauh v6.3.2` (`dirty=0`). Optimized for the `16G+2G` baseline (`2.2 GiB` `/userdata` on first boot).

#### 2. Release Assets & SHA256
- **Unified TWRP Package:** `UbuntuTouch-Redmi6A-Print3D-TWRP-v2.2.zip` (`1,670,451,736` bytes, standard 32-bit ZIP)
  - SHA256: `197b0d6fb2605435913ac344dc95f4572e0644de23ecd4064c03049291f6cb18`
- **Recommended Upgraded TWRP (`aio_compat=1` USB ADB fix):** `twrp-3.7.0_9-0-cactus-aio-fix-v1.img` (`28,817,408` bytes)
  - SHA256: `f54d1043f3a4017091326ceaada3f09e64d0b8a44fb85b6e617246151741af0e`
  - Flash via: `fastboot flash recovery twrp-3.7.0_9-0-cactus-aio-fix-v1.img`

#### 3. Quick Start
1. Verify SHA256 against `SHA256SUMS.txt`.
2. Flash `UbuntuTouch-Redmi6A-Print3D-TWRP-v2.2.zip` in TWRP until `INSTALLATION COMPLETED & VERIFIED PASSED`, then reboot. (**NEVER format `devinfo`/`seccfg`/`vbmeta`/calibration partitions.**)
3. Connect 2.4GHz Wi-Fi via status bar **Wi-Fi Settings...** (or USB RNDIS `10.15.19.82:8022`; Wi-Fi SSH port `22`; default account `Print3D`, password `123456` — **change immediately with `passwd`**).
4. Upload `printer.cfg` via Fluidd/SSH and run `FIRMWARE_RESTART`. Run `sudo print3d-power-mode dc42v` for battery-removed 4.2V DC setups.
