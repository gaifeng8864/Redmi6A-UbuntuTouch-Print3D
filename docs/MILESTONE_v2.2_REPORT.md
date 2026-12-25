# Redmi 6A / Ubuntu Touch / Print3D Milestone v2.2 里程碑验收报告

> **发布日期**：2026-12-25  
> **发行包**：`UbuntuTouch-Redmi6A-Print3D-TWRP-v2.2.zip`（标准 32 位 ZIP）  
> **配套 TWRP**：`twrp-3.7.0_9-0-cactus-aio-fix-v1.img`（`aio_compat=1` 修复版）  
> **清单与校验**：`releases/v2.2/MANIFEST.json`、`releases/v2.2/SHA256SUMS.txt`、`releases/v2.2/README_ZH.md`

---

## 1. v2.2 核心升级汇总（相比 v2.1）

1. **内核与存储 I/O + KPOC V4（`boot_v4.img`）**：
   - 将 `/userdata` 挂载选项从 `data=journal,discard` 升级为 `noatime,data=ordered,commit=15`，显著降低 eMMC 写放大与随机写延迟；
   - 集成 KPOC V4（内核拦截 `lk boot_mode=8 → 0` + `lxc/android/mount.sh` 屏蔽 `"charger"` + `systempart=:ro`），实现关机插 USB 5V 自动开机且保持物理 `system` 块级只读。
2. **Python 3.11 路径 3B（原生未修改 KIAUH 兼容）**：
   - `/usr/bin/python3` 保持 `3.8.10`，`.KlipperScreen-env` 保持 `3.8.10`（规避 Ubuntu 20.04 `libmpv 0.32` API 冲突）；
   - 物理 `system` 新增 `/usr/local/bin/virtualenv` 智能路由，自动将 `klippy-env` 与 `moonraker-env` 定向至内置 CPython `3.11.18`（Klipper 自动启用 `msgspec`，Webhooks JSON 实测提速 `6.79×`、Jinja2 `+31.3%`、数学 `+25.1%`、Moonraker `+18.5%`）。
3. **双模供电策略（方案 A：`battery` / `dc42v`）**：
   - 新增 `/etc/print3d/power-mode`（默认 `battery`）与免重启热切换 CLI `print3d-power-mode`；
   - 解耦 `vbus_control=0`（防 5V OTG 对冲）与 `en_power_path`（`battery` 模式 `=1` 正常充放电并恢复 MTK 真实电量百分比；`dc42v` 无电池模式外接 5V 时 `=0` 防倒灌并锁定 `UI_SOC=100` 防误关机）。
4. **全面性能、UI 与安全加固**：
   - `print3d-perf-tune`：`schedplus` `1218 ↔ 2001 MHz`（1 µs 瞬时升频）、关闭 `/proc/bootprof`、`musb-hdrc` IRQ `242` 绑定至 CPU `1-3`、Moonraker `thermal_zone0` 真实 CPU 温度绑定自愈；
   - ZRAM `[zstd]` `1.5 GiB`（`PRIO=100`）；精简 6 项零依赖 LXC 服务；按需 OTG U 盘管理 `print3d-udisk`（默认屏蔽 `udisks2`）；
   - Wi-Fi 开关 `urfkill` 解禁、自动横竖屏 `sensorfwd` 恢复、状态栏 Wi-Fi 设置 `lomiri-url-dispatcher` 修复、KlipperScreen `GDK_RENDERING=image` + 首帧/首转同步重绘加固（滚动卡顿 `f_max 656.5 → 35.6 ms`，消除冷启顶部红条）；
   - 双端口 `sshd`（`22` & `8022`）仅允许 `Print3D` 登录（关闭 `phablet` 与 `root` SSH），默认启用内核 4.9 兼容 `ufw` 防火墙；
   - 5 个上游仓库全部同步且保持 `dirty=0`：`klipper v0.14.0-18-gf80637c29`、`moonraker v0.11.0-28-g37f11fc`、`fluidd v1.39.0`、`KlipperScreen v0.4.8-63-gf2cf4fc`、`crowsnest v5.0.12-3-g13d772b`、`kiauh v6.3.2`。

---

## 2. 产物规格与校验（开源脱敏终版）

| 负载组件 | 打包路径 | 原始大小 (B) | 压缩/存储大小 (B) | SHA256 |
| --- | --- | ---: | ---: | --- |
| `boot` (`mmcblk0p28`, `boot_v4.img` 64 MiB) | `images/boot.img` | `67,108,864` | `16,618,250` | raw `2d85ab40db2aea5b693ac2faef7c636d8458001bbd1d4e4b5068c06e6e172f4d`（有效载荷 `479bcb5a...`） |
| `vendor` (`mmcblk0p35`) | `images/vendor.img.gz` | `805,306,368` | `138,378,613` | gz `4d3ed93c5f308663c5374eeb1c6b5f3d08a9ee99efdeeb862a66e5e2a9393fe5` / raw `5489b3fb...` |
| `system` (`mmcblk0p36`) | `images/system.img.gz` | `2,684,354,560` | `925,150,067` | gz `460fd3c3e01b07c46675064ddc850e4754c585e0bc71e913f98437bcbeaa8965` / raw `a02a5335...` |
| `userdata`（深度脱敏静态打包） | `payload/userdata.tar.gz` | `40,286` 成员 | `588,960,727` | `14b19e0ac7a1432142c30f6aa44357fda46df198298711dd2a7fc9d37a834cd7` |
| **整包 ZIP（32 位标准 ZIP）** | `UbuntuTouch-Redmi6A-Print3D-TWRP-v2.2.zip` | — | `1,670,451,736` | `197b0d6fb2605435913ac344dc95f4572e0644de23ecd4064c03049291f6cb18` |
| 配套 TWRP (`aio_compat=1`) | `twrp-3.7.0_9-0-cactus-aio-fix-v1.img` | `28,817,408` | `28,817,408` | `f54d1043f3a4017091326ceaada3f09e64d0b8a44fb85b6e617246151741af0e` |

---

## 3. 实机全链路验收实证

1. **空白分区格式化实刷与首次冷开机审计**：
   - 在 TWRP 中按 `by-name` 格式化 `vendor`/`system`/`cache`/`userdata` 并清零 `boot` 前 `24 MiB` 后原封不动刷入 `v2.2.zip`，`boot` SHA256 精确匹配、`vendor`/`system`/`userdata` 三分区 `e2fsck -fn` 全零错误、`overlay-baseline.json` 动态绑定新分区 UUID 与 inode。
   - 首次冷开机：USB RNDIS `10.15.19.82:8022` 即刻就绪；`Print3D` 初始密码登录通过，`phablet`/`root` 均被拒绝；无个人 Wi-Fi/SSH 公钥/`printer.cfg`；SSH 主机密钥首启自动重生成；`ufw active`；`/userdata` 仅占 `2.2 GiB`（适配 16G+2G 基线）；13 项核心服务全 `active`、`SYS_FAILED=0`、`USER_FAILED=0`；`Mem` 仅占 `573 MiB`；`klipper`/`moonraker` 实进程运行于 `cpython-3.11.18`，`KlipperScreen` 运行于 `3.8.10`（`0` 弹窗、`0` 异常）；5 个 USB 串口驱动 `modprobe --dry-run` 全通过。
2. **真实 MCU（Monster8 V2.0 / `stm32f407xx @ 168MHz`）全功能实测**：
   - 联网升级至最新上游后连接真实 STM32F407 主板：USB OTG 自动生成 `/dev/ttyACM0` 与 `/dev/serial/by-id/...`，Klipper 进入 `ready`；
   - 4 路温度传感器（喷头/热床/MCU/手机 CPU）、5 路 TMC2209 UART（`X/Y/Z/Z1/E` 全部 `IOIN version=0x21` 且无告警）、4 路限位开关均正常；
   - 现场主动测试通过：风扇 PWM、Euclid 探针坞舵机伸缩、三轴归零（`G28`）、喷头/热床升温及温控风扇联动、冷挤出保护（`min_extrude_temp: 180`）及探针状态保护断言；
   - 约 1.5 小时带载运行零 `Timer too close`、零 `MCU shutdown`、`bytes_invalid=0`、主动测试期间新增重传 `0`、`srtt=1 ms`、`mcu_awake=0.3%`、`print_stall=0`。
3. **开源前全量流式脱敏复核**：
   - 经逐层取证审计后离线流式剔除 `userdata.tar.gz` 内 124 项非必需残留（`udhcpd.leases`、历史调试脚本、tombstones/apt/下载器日志、`.Xauthority`/`pulse/cookie`/`.moonraker.uuid`），底层 6 组件逐字节不变、`zipfile.testzip()` 0 错、`char(0,0)` whiteout 与 UID `32012`/`32011` 完整保留、复扫零个人隐私残留。

---

## 4. 验收边界声明

- 本发行包已在单一 Redmi 6A 实体机上完成空白格式化实刷、全栈体检及真实 STM32F407 MCU 全功能验证；尚无第二台不同物理主机交叉实刷记录。
- `cp210x` / `ftdi_sio` 因缺少实体芯片仅完成内核模块加载与 modalias 校验。
