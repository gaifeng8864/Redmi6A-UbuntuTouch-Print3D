# 系统架构说明

## 1. 分区与职责

| 分区 | 职责 |
| :--- | :--- |
| `boot` (`mmcblk0p28`) | 内核（`4.9.200-Checkmate♛+`）与 initramfs |
| `vendor` (`mmcblk0p35`) | Android/Halium 硬件抽象层（HAL）与厂商驱动 |
| `system` (`mmcblk0p36`) | Ubuntu Touch 宿主根文件系统、systemd 平台守卫、udev 规则、内核模块与 QML 适配 |
| `userdata` (`mmcblk0p39`) | `Print3D` 用户数据、Python venv、Klipper 全家桶仓库与打印配置 |

## 2. 跨机 Overlay 守卫

`/usr/libexec/print3d-overlay-root-rw` 在每次开机时校验：
- 物理 `mmcblk0p36` 保持只读（`ro=1`）且 `SYSTEM_UUID` 匹配；
- 当前设备 `/dev/mmcblk0p39` UUID 与 `/userdata/print3d-platform/state/overlay-baseline.json` 中由 TWRP 安装器动态写入的 `userdata_uuid` 及 `rootfs-overlay` / `rootfs-overlay-workdir` inode 一致。
