# Redmi 6A (cactus) Ubuntu Touch Print3D 一体化通用刷机包 v2.2 使用说明

> 面向 **Xiaomi Redmi 6A (`cactus` / MT6765 / ARM64)** 的 Ubuntu Touch 20.04 + 原生未修改 Klipper 全家桶专用 3D 打印控制终端**单包通用发行版（性能加固 + 双模供电 + Python 3.11 + KPOC V4 全家桶升级版）**。  
> 全部存储与内存优化严格按 **16G+2G** 基线约束（首次开机 `/userdata` 仅占 `2.2 GiB`、可用内存充裕、100% 兼容 16G+2G 与 32G+3G 版本）。

---

## 1. 发行产物

所有文件位于本目录，校验值见 `SHA256SUMS.txt` 与 `MANIFEST.json`：

- **一体化 TWRP 刷机包**：`UbuntuTouch-Redmi6A-Print3D-TWRP-v2.2.zip`（`1,670,451,736` 字节，标准 32 位 ZIP）
- **推荐配套 TWRP 镜像**：`twrp-3.7.0_9-0-cactus-aio-fix-v1.img`（`28,817,408` 字节，修复 MT6765 `aio_compat=1` USB ADB 大文件传输掉线问题）
- **单包集成内容**：
  - `boot`（`mmcblk0p28` / `64 MiB`）：`boot_v4.img`（`/userdata` 改为 `noatime,data=ordered,commit=15` 替代老旧 `data=journal`；集成内核 KPOC V4 拦截补丁，支持关机插 USB 5V 自动开机并保持物理 `system` 块级只读）
  - `vendor`（`mmcblk0p35` / `768 MiB`）
  - `system`（`mmcblk0p36` / `2.5 GiB`）：
    - **Wi-Fi / 传感器 / UI / 渲染全修复**：解禁 `urfkill`、恢复 `sensorfwd` 自动横竖屏、修复状态栏“Wi-Fi 设置...”直达（`lomiri-url-dispatcher`）、`GDK_RENDERING=image` 消除 KlipperScreen 菜单滚动卡顿与首帧顶部红条；
    - **性能与内存调优**：ZRAM `[zstd]` `1.5 GiB`、`print3d-perf-tune`（`schedplus` `1218 ↔ 2001 MHz` 1 µs 瞬时升频、关闭 `bootprof`、`musb-hdrc` IRQ 绑定至 CPU 1–3）、Moonraker 真实 SoC 温度绑定、精简 6 项零依赖 LXC 后台服务、按需 OTG U 盘管理（`print3d-udisk {on|off|status}`）；
    - **双模供电策略（默认 `battery`）**：`/etc/print3d/power-mode` + `print3d-power-mode {status|battery|dc42v}`（带锂电池正常充放电并显示真实电量百分比与正向电流；无电池 24V→4.2V 降压直供切 `dc42v` 防倒灌与电量归零误关机）；
    - **Python 3.11 路径 3B**：系统 `/usr/bin/python3` 保持 `3.8.10`，`/usr/local/bin/virtualenv` 自动将 `klippy-env` 与 `moonraker-env` 路由至内置 CPython `3.11.18`（原生兼容未修改 KIAUH 重装/升级），`.KlipperScreen-env` 保持 `3.8.10`；
    - **安全加固**：`sshd` 双通道（Wi-Fi `22` / USB RNDIS `8022`）仅允许 `Print3D` 登录（关闭 `phablet` 与 `root` SSH），内核 4.9 兼容 `ufw` 防火墙默认启用；
    - **USB 全系串口驱动**：保留 `v2.1` 的 `cdc_acm` + `usbserial`/`ch341`/`cp210x`/`ftdi_sio`/`pl2303` 按需自动加载及 `/dev/ttyACM*`/`ttyUSB*` `root:dialout 0660` 权限规则。
  - `userdata`（已彻底脱敏的纯净通用载荷，`40,286` 成员，刷机时自动保留 `/data/media`）：
    - 最新未修改上游 Klipper 全家桶（`klipper v0.14.0-18`、`moonraker v0.11.0-28`、`fluidd v1.39.0`、`KlipperScreen v0.4.8-63`、`crowsnest v5.0.12-3`、`kiauh v6.3.2`，全部 `dirty=0`）；
    - 内置 CPython `3.11.18` 运行时与预构建虚拟环境（`klippy-env` 启用 `msgspec`、`moonraker-env` 启用 `uvloop`/`msgspec`）。

---

## 2. 刷机与首次开机配置

1. **校验完整性**：核对 `UbuntuTouch-Redmi6A-Print3D-TWRP-v2.2.zip` 的 SHA256 与 `SHA256SUMS.txt` 一致。
2. **刷入推荐 TWRP（可选但强烈建议）**：在 `fastboot` 下刷入 `twrp-3.7.0_9-0-cactus-aio-fix-v1.img` 到 `recovery` 分区，避免大容量传输掉线。
3. **TWRP 刷机**：
   - 将 ZIP 拷入手机 `/sdcard`（`/data/media/0/`）或 MicroSD 卡；
   - 进入 TWRP **Install** 刷入（**注意**：刷机脚本会覆盖 `boot`、`vendor`、`system` 并重建 `/data` 运行目录，仅保留 `/data/media`；**严禁手动格式化或改动 `devinfo`/`seccfg`/`vbmeta`/基带校准分区**）；
   - 确认输出 `INSTALLATION COMPLETED & VERIFIED PASSED` 后点击 **Reboot System**。
4. **首次登录与安全配置**：
   - 未配置 Wi-Fi 时，插 USB 连电脑即可自动枚举 USB RNDIS，使用账户 `Print3D` 连接 `10.15.19.82:8022`（Wi-Fi 连上后可通过局域网 `22` 端口登录），使用初始登录密码接入；
   - **首次登录后请立即执行 `passwd` 修改为您自己的安全密码**；
   - `phablet`（UID `32011`）仅保留作 Halium 底层兼容，其 SSH 登录权限已在双端口关闭。
5. **连接网络与打印机**：
   - 下拉顶部状态栏点击 **Wi-Fi 设置...** 连接 2.4GHz Wi-Fi（支持静态 IP 设置）；
   - 打开 Fluidd 网页（`http://<手机IP>/`）或通过 SSH 上传您的 `printer.cfg` 至 `/home/Print3D/printer_data/config/`，执行 `FIRMWARE_RESTART`；
   - **无电池 24V→4.2V 直供用户**：请执行 `sudo print3d-power-mode dc42v` 切换至无电池供电策略；带原装锂电池用户保持默认 `battery` 即可；
   - **按需挂载 OTG U 盘**：平时默认屏蔽 `udisks2` 省内存，需要插 U 盘时执行 `sudo print3d-udisk on`，用完 `sudo print3d-udisk off`。
