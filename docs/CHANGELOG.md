# 版本演进记录 (Changelog)

## v2.2 (2026-12-25)
- **内核与存储 I/O + KPOC V4（`boot_v4.img`）**：`/userdata` 挂载选项由 `data=journal,discard` 升级为 `noatime,data=ordered,commit=15`（顺序写提升 `+34.3%`）；集成 KPOC V4 补丁，解决 v2.1 关机插 USB 5V 无限重启问题，实现关机插电自动开机并保持物理 `system` 块级只读。
- **Python 3.11 路径 3B**：保持 `/usr/bin/python3` 与 `.KlipperScreen-env` 为 `3.8.10`，物理 `system` 新增 `/usr/local/bin/virtualenv` 路由将 `klippy-env`/`moonraker-env` 定向至内置 CPython `3.11.18`（启用 `msgspec`/`uvloop`，Klipper Webhooks 提速 `6.79×`，原生兼容未修改 KIAUH）。
- **双模供电策略（`battery` / `dc42v`）**：新增 `/etc/print3d/power-mode` 与免重启热切工具 `print3d-power-mode`，默认 `battery` 模式恢复真实电量与正向充电显示，无电池降压直供切 `dc42v` 防倒灌与电量归零误关机。
- **性能、交互与安全加固**：恢复 `urfkill` Wi-Fi 开关重连、`sensorfwd` 自动横竖屏与 `lomiri-url-dispatcher` 状态栏 Wi-Fi 设置直达；KlipperScreen 启用 `GDK_RENDERING=image` + 首帧/首转同步重绘加固（滚动最坏帧耗时 `656.5 → 35.6 ms`，消除冷启顶部红条）；启用 ZRAM `[zstd]` `1.5 GiB`、`print3d-perf-tune`（`schedplus 1218 ↔ 2001 MHz`、`musb-hdrc` IRQ 242 绑核）、Moonraker 真实 SoC 温度绑定、按需 OTG U 盘（`print3d-udisk`）、`ufw` 防火墙及 SSH 仅允 `Print3D` 登录（关闭 `phablet`/`root` SSH）。
- **配套修复版 TWRP（`aio_compat=1`）**：发布 `twrp-3.7.0_9-0-cactus-aio-fix-v1.img`，根治 MT6765 TWRP 下 USB ADB 大文件传输掉线问题。
- **实机全栈与真实 MCU 验收**：完成上游 Klipper 全家桶更新（`klipper v0.14.0-18`、`moonraker v0.11.0-28`、`fluidd v1.39.0`、`KlipperScreen v0.4.8-63`、`crowsnest v5.0.12-3`、`kiauh v6.3.2`，全部 `dirty=0`）、空白格式化实刷审计、开源前深度流式脱敏（剔除 124 项日志/租约/cookie 残留）以及真实 STM32F407（Monster8 V2.0）MCU 全功能实测（USB OTG 通信、5 路 TMC2209 UART、4 路温度、三轴归零、舵机、风扇、加热温控、冷挤出保护与探针安全断言）。

## v2.1 (2026-11-29)
- 新增 5 个主流 USB 转串口内核驱动模块（`usbserial.ko`、`ch341.ko`、`cp210x.ko`、`ftdi_sio.ko`、`pl2303.ko`）及 `modules.*` 索引，实现插上即自动按需加载。
- 更新 `/usr/lib/udev/rules.d/99-print3d-mcu-serial.rules`，将 `ttyACM[0-9]*` 与 `ttyUSB[0-9]*` 统一规范为 `root:dialout 0660`。
- 完成本机 TWRP 3.7.0_9-0 实刷、CH340/PL2303/STM32F407 三路并发识别与全栈体检。

## v2.0 (2026-11-28 ~ 2026-11-29)
- 构建四分区一体化标准 32 位通用 TWRP 刷机包，适配 TWRP 3.7.0_9-0（修复 BusyBox `unzip` 通配、`blkid` UUID 解析、`mksh` heredoc 及便携 GNU `tar 1.30` 管道）。
- 升级 `/usr/libexec/print3d-overlay-root-rw` 为跨机通用 UUID 校验版。
- 修复状态栏下拉 Wi-Fi 设置跳转失灵（清理 `lomiri-url-dispatcher` 历史屏蔽）。
- 完成全面隐私脱敏，保留 `Print3D`（`32012`）与原生 Klipper 全家桶。
