# Redmi 6A / Ubuntu Touch / Print3D — 仓库协作规则

1. **核心底线**：所有系统级适配直接落地于物理 `system` 或 `vendor` 分区；严禁修改 Klipper、Moonraker、Fluidd、KlipperScreen 等上游源代码，必须保证原版 KIAUH 标准生命周期兼容。
2. **账户架构**：`Print3D`（UID/GID `32012`）为默认前台与打印服务管理账号；`phablet`（UID/GID `32011`）保留为后台基础系统与救援账号。
3. **隐私与大文件底线**：严禁向 Git 仓库提交任何 `.zip`、`.img*`、`.tar.gz`、`.ko` 二进制包、个人 Wi-Fi/SSH 密钥、`printer.cfg`、本机绝对路径或私网 IP。
