# Redmi 6A (cactus) Ubuntu Touch Print3D

面向 **Xiaomi Redmi 6A (`cactus` / MT6765 / ARM64)** 的 Ubuntu Touch + 原生 Klipper 全家桶专用 3D 打印控制终端开源项目（**Milestone v2.1**）。

## 核心特性

- **原生 Klipper 全家桶零源码修改**：完整运行 Klipper、Moonraker、Fluidd、KlipperScreen 与 Crowsnest，完全兼容未修改源码的原版 KIAUH 安装、升级、卸载与重装。
- **全系打印机主板即插即用**：
  - 原生 USB CDC-ACM（`/dev/ttyACM*`）：STM32、RP2040、LPC1768/1769、Duet 等；
  - USB 转串口（`/dev/ttyUSB*`，v2.1 新增）：`usbserial`、`ch341`（CH340/CH341）、`cp210x`（CP2102/CP2104）、`ftdi_sio`（FT232）、`pl2303`（PL2303），均由原生 udev 规则统一规范为 `root:dialout 0660`。
- **物理 `system` 级平台固化**：所有系统适配直接落地于物理 `system` 分区（`/usr/libexec/print3d-overlay-root-rw` 跨机 UUID 守卫、`99-reduce-swap.conf`、`99-print3d-usb-otg-pm.rules`、`UPower.conf`、`sitecustomize.py` 等），不依赖 `userdata` 外挂脚本。
- **开箱即用与隐私脱敏**：保留 `Print3D`（UID/GID `32012`）与 `phablet`（UID/GID `32011`）双账户及通用基础配置；已剔除个人 Wi-Fi/VPN、SSH 主机私钥与公钥、`printer.cfg` 等个人打印配置及历史日志。

## 快速开始（TWRP 3.7.0_9-0 单包刷入）

1. 前往本仓库 **Releases** 下载 `UbuntuTouch-Redmi6A-Print3D-TWRP-v2.1.zip` 与 `SHA256SUMS.txt` 并校验 SHA256。
2. 将 ZIP 拷入手机 `/sdcard` 或 MicroSD 卡，进入 **TWRP 3.7.0_9-0** 选择 **Install** 刷入。
3. 刷机完成后重启进入 Ubuntu Touch，下拉顶部状态栏点击 **Wi-Fi 设置** 连接 2.4GHz Wi-Fi。
4. 通过 Fluidd 网页或 SSH（Wi-Fi 端口 `22` / USB RNDIS 端口 `8022`，默认账户 `Print3D`）上传您的 `printer.cfg`，执行 `FIRMWARE_RESTART` 即可开始打印。

## 已知限制

- `/lib/systemd/system/charger.target` 保持原版默认配置，**关机状态下请勿插接电脑或 5V 充电器**（装机通过打印机电源经电池接口供电 + USB OTG Host 连接主板完全正常）。
- 从 OTG Host 切回 USB 直连电脑时，若首次 RNDIS 握手偶发超时，重新插拔一次 USB 线即可恢复。

## 仓库结构

- `docs/`：系统架构、版本演进与 Milestone v2.1 验收报告
- `system-overlay/`：物理 `system` 分区固化配置与守卫源码
- `installer/`：TWRP 3.7.0_9-0 `update-binary` 与刷机包构建脚本
- `kernel-modules/`：USB 转串口内核模块编译说明与 SHA256 清单
- `releases/v2.1/`：v2.1 发行元数据与校验清单

## 开源协议

本项目基于 **GNU General Public License v3.0 (GPL-3.0-or-later)** 开源。
