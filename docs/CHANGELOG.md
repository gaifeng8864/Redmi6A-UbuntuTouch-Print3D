# 版本演进记录 (Changelog)

## v2.1 (2026-11-29)
- 新增 5 个主流 USB 转串口内核驱动模块（`usbserial.ko`、`ch341.ko`、`cp210x.ko`、`ftdi_sio.ko`、`pl2303.ko`）及 `modules.*` 索引，实现插上即自动按需加载。
- 更新 `/usr/lib/udev/rules.d/99-print3d-mcu-serial.rules`，将 `ttyACM[0-9]*` 与 `ttyUSB[0-9]*` 统一规范为 `root:dialout 0660`。
- 完成本机 TWRP 3.7.0_9-0 实刷、CH340/PL2303/STM32F407 三路并发识别与全栈体检。

## v2.0 (2026-11-28 ~ 2026-11-29)
- 构建四分区一体化标准 32 位通用 TWRP 刷机包，适配 TWRP 3.7.0_9-0（修复 BusyBox `unzip` 通配、`blkid` UUID 解析、`mksh` heredoc 及便携 GNU `tar 1.30` 管道）。
- 升级 `/usr/libexec/print3d-overlay-root-rw` 为跨机通用 UUID 校验版。
- 修复状态栏下拉 Wi-Fi 设置跳转失灵（清理 `lomiri-url-dispatcher` 历史屏蔽）。
- 完成全面隐私脱敏，保留 `Print3D`（`32012`）与原生 Klipper 全家桶。
